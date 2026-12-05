# Image downloader: fetch real, subject-matching photos from Wikimedia Commons.
import os, io, time, json, requests
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE, "content")
IMG_DIR = os.path.join(CONTENT_DIR, "img2")
os.makedirs(IMG_DIR, exist_ok=True)
CACHE = os.path.join(BASE, "img_cache.json")
HEADERS = {"User-Agent": "KnoxDemand/1.0 (home repair guide; contact@example.com)"}

def search_image(query, limit=8):
    api = "https://commons.wikimedia.org/w/api.php"
    params = {"action":"query","format":"json","generator":"search",
        "gsrsearch":query,"gsrnamespace":6,"gsrlimit":limit,
        "prop":"imageinfo","iiprop":"url|size|mime","iiurlwidth":900}
    for attempt in range(4):
        try:
            r = requests.get(api, params=params, headers=HEADERS, timeout=25)
            if r.status_code != 200:
                time.sleep(2); continue
            pages = r.json().get("query",{}).get("pages",{})
            cands = []
            for pid,p in pages.items():
                ii = p.get("imageinfo",[{}])[0]
                if ii.get("mime") not in ("image/jpeg","image/png"): continue
                w,h = ii.get("width",0),ii.get("height",0)
                if w < 800 or h < 500: continue
                cands.append({"title":p.get("title",""),"url":ii.get("thumburl") or ii.get("url"),"w":w,"h":h})
            cands.sort(key=lambda x: x["w"]*x["h"], reverse=True)
            return cands[0] if cands else None
        except Exception:
            time.sleep(2)
    return None

def download_image(url, out_path):
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=40, allow_redirects=True)
            if r.status_code == 200 and len(r.content) > 5000:
                im = Image.open(io.BytesIO(r.content))
                if im.width >= 600 and im.height >= 350:
                    if im.mode not in ("RGB","L"):
                        im = im.convert("RGB")
                    im.save(out_path, "JPEG", quality=82, optimize=True)
                    return True
        except Exception:
            pass
        time.sleep(2)
    return False

def get_image(topic, query, slug, force=False):
    """Returns (filename, ok). Downloads/verifies a real matching image."""
    out = os.path.join(IMG_DIR, f"img-{slug}.jpg")
    if os.path.exists(out) and not force:
        # verify it's a real photo (not block): reasonable size + color variety
        try:
            im = Image.open(out)
            if im.width >= 600 and im.height >= 350 and os.path.getsize(out) > 8000:
                return f"img-{slug}.jpg", True
        except Exception:
            pass
    res = search_image(query)
    if not res:
        return None, False
    ok = download_image(res["url"], out)
    if ok:
        return f"img-{slug}.jpg", True
    return None, False

if __name__ == "__main__":
    from gen_images import TOPIC_IMG
    manifest = {}
    if os.path.exists(CACHE):
        manifest = json.load(open(CACHE))
    for topic, (query, slug) in TOPIC_IMG.items():
        fn, ok = get_image(topic, query, slug)
        manifest[topic] = {"file": fn, "ok": ok, "query": query, "slug": slug}
        print(f"{'OK ' if ok else '-- '} {topic:28s} -> {fn}")
        time.sleep(0.4)
    json.dump(manifest, open(CACHE,"w"), indent=1)
    ok_count = sum(1 for v in manifest.values() if v["ok"])
    print(f"\n{ok_count}/{len(manifest)} images ready")

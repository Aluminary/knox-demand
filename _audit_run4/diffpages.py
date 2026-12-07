import urllib.request, re, os, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    last = None
    for i in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read()
        except Exception as e:
            last = e
            import time; time.sleep(2 + i)
    raise last

def stats(raw):
    txt = raw.decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    md = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', txt, re.I | re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", txt, re.S | re.I)
    h1 = [re.sub(r"<[^>]+>", "", x).strip() for x in h1]
    return {
        "bytes": len(raw),
        "title": " ".join(t.group(1).split()) if t else "",
        "meta_len": len(md.group(1)) if md else 0,
        "h1": h1,
        "h1_count": len(h1),
        "text_len": len(re.sub(r"<[^>]+>", " ", txt)),
    }

for f in ["page01-afford.html", "page02-preapproval.html", "page04-hvac-filter.html", "page10-roof-gut.html", "page98_stairs-stairs-repair-tips.html"]:
    local = open(os.path.join("content", f), "rb").read()
    live = get(f)
    print("===", f)
    print(" local:", stats(local))
    print(" live :", stats(live))
    print(" same body hash:", hashlib.md5(local).hexdigest() == hashlib.md5(live).hexdigest())
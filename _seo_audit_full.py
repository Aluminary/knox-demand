import json, os, re, time
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.error

root = r"C:\Users\Nathans first comput\knox"
base = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
slugs = [p["slug"] for p in d["pages"]]
extra = ["about.html", "browse.html", "glossary.html", "privacy.html", "search.html", "page08-electrical.html",
         "page500-story-home-journey.html", "page501-story-home-fixes-planting.html"]
all_slugs = slugs + extra

def fetch(slug):
    url = f"{base}/{slug}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return slug, r.status, r.read().decode("utf-8", "ignore"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return slug, e.code, "", dict(e.headers or {})
    except Exception as e:
        return slug, 0, "", {}

def parse(html):
    if not html:
        return None
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    meta = ""
    if m:
        cm = re.search(r'content=["\'](.*?)["\']', m.group(0), re.S | re.I)
        meta = re.sub(r"\s+", " ", cm.group(1)).strip() if cm else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    h1 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h1s[0])).strip() if h1s else ""
    canon = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)
    canon = canon.group(1).strip() if canon else ""
    blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I)
    ok = bad = 0
    hosts = set()
    for b in blocks:
        try:
            data = json.loads(b)
            ok += 1
            s = json.dumps(data)
            for u in re.findall(r'https?://[^\s"\\]+', s):
                hosts.add(u.split("/")[2])
            if "https://https://" in s:
                bad += 1
        except Exception:
            bad += 1
    return dict(title=title, meta=meta, h1=h1, h1n=len(h1s), canon=canon, blocks=len(blocks),
                ok=ok, bad=bad, hosts=hosts)

def one(slug):
    slug, status, html, headers = fetch(slug)
    p = parse(html) if html else None
    body_soft = bool(html) and "Every Homeowner Question, Answered" in html[:4000] and (not p or not p["title"] or p["title"].startswith("Knox Demand | Every Homeowner"))
    return dict(slug=slug, status=status, p=p, soft=bool(body_soft),
                xrobots=headers.get("x-robots-tag", ""), ctype=headers.get("content-type", ""))

t0 = time.time()
res = {}
with ThreadPoolExecutor(max_workers=24) as ex:
    for i, r in enumerate(ex.map(one, all_slugs), 1):
        res[r["slug"]] = r
        if i % 200 == 0:
            print(" ", i, "/", len(all_slugs), "%.1fs" % (time.time() - t0))

json.dump({s: {k: v for k, v in r.items() if k != "p"} | {"p": {**r["p"], "hosts": sorted(r["p"]["hosts"])}} for s, r in res.items()},
          open(os.path.join(root, "_audit_dec06_full.json"), "w"), indent=1)

indexed = [s for s in slugs]
print("\nindexed pages:", len(indexed), "extra:", len(extra))
print("non-200:", [(s, res[s]["status"]) for s in all_slugs if res[s]["status"] != 200])
print("soft 404 (homepage body):", [s for s in all_slugs if res[s]["soft"]])
print("no title:", [s for s in all_slugs if not res[s]["p"] or not res[s]["p"]["title"]])
print("no h1:", [s for s in all_slugs if not res[s]["p"] or not res[s]["p"]["h1"]])
print("multiple h1:", [(s, res[s]["p"]["h1n"]) for s in all_slugs if res[s]["p"] and res[s]["p"]["h1n"] != 1])
print("meta missing/0:", [s for s in all_slugs if not res[s]["p"] or not res[s]["p"]["meta"]])
print("meta <150:", sum(1 for s in all_slugs if res[s]["p"] and len(res[s]["p"]["meta"]) < 150), "/", len(all_slugs))
print("meta 150-160:", sum(1 for s in all_slugs if res[s]["p"] and 150 <= len(res[s]["p"]["meta"]) <= 160))
print("title >60:", [(s, len(res[s]["p"]["title"])) for s in all_slugs if res[s]["p"] and len(res[s]["p"]["title"]) > 60])
print("no schema:", [s for s in all_slugs if not res[s]["p"] or res[s]["p"]["blocks"] == 0])
print("bad jsonld:", [s for s in all_slugs if res[s]["p"] and res[s]["p"]["bad"]])
print("no canonical:", [s for s in all_slugs if not res[s]["p"] or not res[s]["p"]["canon"]])
print("canonical not self:", [(s, res[s]["p"]["canon"]) for s in all_slugs if res[s]["p"] and res[s]["p"]["canon"] and s.replace(".html", "") not in res[s]["p"]["canon"]])
print("x-robots values:", set(res[s]["xrobots"] for s in all_slugs))
print("css/asset content-type:", end=" ")
for a in ["style.css", "search.js", "favicon.ico", "sitemap.xml", "robots.txt"]:
    slug, status, html, headers = fetch(a)
    print(f"{a}={status}/{headers.get('content-type','?')[:20]}", end="  ")
print()

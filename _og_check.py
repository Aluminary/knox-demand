import csv, json, re, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r["path"] for r in rows if r["fallback"] != "True"]

def get(path):
    req = urllib.request.Request(BASE + "/" + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return path, r.read().decode("utf-8", "ignore")
    except Exception:
        return path, ""

def one(path):
    _, html = get(path)
    def g(pat, flags=re.S | re.I):
        m = re.search(pat, html, flags)
        return m.group(1).strip() if m else ""
    return {
        "path": path,
        "robots": g(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'](.*?)["\']'),
        "og_title": bool(re.search(r'<meta[^>]+property=["\']og:title["\'][^>]*content=["\']', html, re.I)),
        "og_desc": bool(re.search(r'<meta[^>]+property=["\']og:description["\'][^>]*content=["\']', html, re.I)),
        "og_image": bool(re.search(r'<meta[^>]+property=["\']og:image["\'][^>]*content=["\'](.*?)["\']', html, re.I)),
        "twitter_card": bool(re.search(r'<meta[^>]+name=["\']twitter:card["\'][^>]*content=["\'](.*?)["\']', html, re.I)),
        "canonical": bool(re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)),
    }

out = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(one, real):
        out.append(r)

json.dump(out, open("_audit_og.json", "w"), indent=1)
print("robots values:", Counter(r["robots"] for r in out).most_common(10))
print("og:title:", sum(r["og_title"] for r in out), "/", len(out))
print("og:description:", sum(r["og_desc"] for r in out), "/", len(out))
print("og:image:", sum(r["og_image"] for r in out), "/", len(out))
print("twitter:card:", sum(r["twitter_card"] for r in out), "/", len(out))
print("canonical:", sum(r["canonical"] for r in out), "/", len(out))
print("\n4 og:url pages:")
import urllib.request as u
for p in ["page19-bed-bug-bites.html", "page19-garden-bed.html", "page20-toddler-bed.html"]:
    _, html = get(p)
    m = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', html, re.I)
    print(p, "=>", m.group(1) if m else None)
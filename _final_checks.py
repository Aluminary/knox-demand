import csv, json, re, urllib.request
from collections import Counter

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]

titles = Counter(r["title"].strip().lower() for r in real)
descs = Counter(r["desc"].strip().lower() for r in real if len(r["desc"]) > 40)
print("duplicate titles:", sum(1 for v in titles.values() if v > 1))
print("duplicate descriptions (>40 chars):", sum(1 for v in descs.values() if v > 1))
print("example dup title:", [t for t, v in titles.items() if v > 1][:3])
print("example dup desc:", [t for t, v in descs.items() if v > 1][:3])

dl = sorted(int(r["desc_len"]) for r in real if int(r["desc_len"]) > 0)
print("desc len n=", len(dl), "min", dl[0], "p10", dl[len(dl)//10], "median", dl[len(dl)//2], "p90", dl[9*len(dl)//10], "max", dl[-1])
print("desc < 80:", sum(1 for x in dl if x < 80), "< 100:", sum(1 for x in dl if x < 100), "< 120:", sum(1 for x in dl if x < 120))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.read().decode("utf-8", "ignore")
    except Exception:
        return ""

print("\n== canonical / og on samples ==")
for p in ["index.html", "page01-afford.html", "page20-toddler-bed.html", "page500-story-home-journey.html.html"]:
    html = get("https://5cd66aa1.knox-demand.pages.dev/" + p)
    canon = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html, re.I)
    ogurl = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', html, re.I)
    print(p, "| canon:", canon.group(1) if canon else None, "| og:url:", ogurl.group(1) if ogurl else None)

print("\n== sitemap variants ==")
for path in ["sitemap.xml.gz", "sitemap-index.xml", "sitemap.txt", "sitemap-0.xml"]:
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/" + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=15)
        body = r.read(300)
        print(path, r.status, r.headers.get("Content-Type"), body[:80])
    except Exception as e:
        print(path, getattr(e, "code", "ERR"))
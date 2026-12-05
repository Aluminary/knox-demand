import csv, json, os, re

OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
print("rows:", len(rows))

no_meta = [r for r in rows if not r["meta"]]
print("\nNO META:", len(no_meta))
for r in no_meta:
    print(" ", r["slug"], "| status", r["status"], "| title len", len(r["title"]), "| h1", r["h1"][:60], "| types", r["types"])

print("\nTYPES dist:")
from collections import Counter
c = Counter()
for r in rows:
    c[r["types"] or "NONE"] += 1
for k, v in c.most_common(20):
    print(" ", v, "|", k[:200])

print("\nLD blocks >1:")
for r in rows:
    if int(r["ld_blocks"]) != 1:
        print(" ", r["slug"], r["ld_blocks"], r["types"])

# scan html for malformed urls inside JSON-LD
import urllib.request
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
bad_url_pages = []
for r in rows:
    url = "https://5cd66aa1.knox-demand.pages.dev/" + r["slug"]
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
    except Exception as e:
        print("fetch fail", r["slug"], e)
        continue
    for m in re.finditer(r'https://https://', html):
        bad_url_pages.append((r["slug"], html[max(0, m.start()-80):m.start()+120].replace("\n", " ")))
        break
print("\npages containing 'https://https://':", len(bad_url_pages))
for s, ctx in bad_url_pages[:10]:
    print(" ", s, "::", ctx[:220])
import json, collections, os, re

os.chdir(r"C:\Users\Nathans first comput\knox")
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
titles = collections.Counter(x["title"] for x in r)
print("unique titles:", len(titles))
print("\ntop 25 titles:")
for t, n in titles.most_common(25):
    print(f"{n:4d}  {t[:120]}")

print("\nfirst 10 rows:")
for x in r[:10]:
    print(x["slug"], "|", x["status"], "|", x["title"][:90], "|", (x["h1"] or "")[:70], "| meta:", (x["meta_desc"] or "")[:60])

print("\nH1 sample / distribution:")
h1s = collections.Counter((x["h1"] or "")[:60] for x in r)
print("unique h1:", len(h1s))
for h, n in h1s.most_common(10):
    print(n, h)

# check index.html raw html for doubled urls
import urllib.request
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
print("\nhomepage doubled https:// occurrences:", html.count("https://https://"))
print("homepage bytes:", len(html))
import csv, json, os, re
from collections import Counter
from urllib.request import Request, urlopen

ROOT = r"C:/Users/Nathans first comput/knox"
BASE = "https://5cd66aa1.knox-demand.pages.dev"

rows = list(csv.DictReader(open(os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.csv"), encoding="utf-8")))
print("rows", len(rows))
print("status counts", Counter(r["status"].split(":")[0] for r in rows))

print("\nFAIL rows:")
for r in rows:
    if r["status"].startswith("FAIL"):
        print(f'{r["page"]:<55} {r["http"]} soft={r["soft404"]} meta={r["meta_len"]:>3} h1={r["h1_count"]} schema={r["schema"]:<28} {r["status"][:80]}')

print("\nsoft404 list:")
for r in rows:
    if r["soft404"] == "True":
        print(" ", r["page"], r["bytes"])

print("\nno meta:")
for r in rows:
    if r["meta_len"] == "0":
        print(" ", r["page"], r["http"], "title_len", len(r["title"]), "h1", r["h1_count"])

print("\nno h1:")
for r in rows:
    if r["h1_count"] == "0":
        print(" ", r["page"], r["title"][:80])

print("\ntitle>60:")
for r in rows:
    if len(r["title"]) > 60:
        print(" ", r["page"], len(r["title"]), r["title"][:100])

print("\nlength dist:")
print(" title<50", sum(1 for r in rows if len(r["title"]) < 50))
print(" title 50-60", sum(1 for r in rows if 50 <= len(r["title"]) <= 60))
print(" title>60", sum(1 for r in rows if len(r["title"]) > 60))
print(" meta<120", sum(1 for r in rows if 0 < len(r["meta"]) < 120))
print(" meta 120-149", sum(1 for r in rows if 120 <= len(r["meta"]) < 150))
print(" meta 150-160", sum(1 for r in rows if 150 <= len(r["meta"]) <= 160))
print(" meta 0", sum(1 for r in rows if len(r["meta"]) == 0))

# search index live
try:
    req = Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=30) as resp:
        si = json.load(resp)
    pages = si.get("pages", si) if isinstance(si, dict) else si
    slugs = [p.get("slug") for p in pages]
    print("\nsearch-index count", len(slugs), "unique", len(set(slugs)))
    print("sample", slugs[:3], slugs[-3:])
except Exception as e:
    print("search-index ERR", e)

# content files not in index
files = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "content")) if f.endswith(".html"))
missing_files = [f for f in files if f not in slugs and f + ".html" not in slugs]
print("\ncontent files not in index:", len(missing_files))
print(missing_files)

import csv, json, os, re

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
fb_pages = {r["path"] for r in rows if r["fallback"] == "True" and r["path"].startswith("page")}
idx = {p["slug"] for p in json.load(open("search-index.json"))["pages"]}
files = {f for f in os.listdir(".") if f.endswith(".html") and f.startswith("page")}
not_indexed = files - idx
print("fallback page files:", len(fb_pages))
print("page files not indexed:", len(not_indexed))
print("same set:", fb_pages == not_indexed)
print("in fb not not_indexed:", list(fb_pages - not_indexed)[:10])
print("in not_indexed not fb:", list(not_indexed - fb_pages)[:10])
import csv, json, os
from collections import Counter

OUT = "C:/Users/Nathans first comput/knox/_audit_run2"
rows = list(csv.DictReader(open(OUT + "/audit.csv", encoding="utf-8")))
print("rows:", len(rows))
print("status:", Counter(r["status"] for r in rows))
print("missing title:", sum(1 for r in rows if not r["title"]))
print("h1 != 1:", [(r["slug"], r["h1_count"]) for r in rows if r["h1_count"] != "1"][:30])
print("meta missing:", [r["slug"] for r in rows if not r["meta"]][:30])
print("ld bad/urlbug:", [(r["slug"], r["ld_blocks"], r["ld_valid"], r["ld_bad"], r["urlbug"]) for r in rows if r["ld_bad"] != "0" or r["urlbug"] == "True"][:30])
print("no ld:", [r["slug"] for r in rows if r["ld_blocks"] == "0"][:30])
print("unique titles:", len({r["title"] for r in rows}))

# SI coverage
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
page_slugs = {r["slug"] for r in rows}
print("\nSI pages:", len(si_slugs), "crawled:", len(page_slugs))
print("SI not crawled:", len(si_slugs - page_slugs), sorted(si_slugs - page_slugs)[:20])
print("crawled not in SI:", len(page_slugs - si_slugs), sorted(page_slugs - si_slugs)[:30])

# meta length distribution
lens = [int(r["meta_len"]) for r in rows if r["meta_len"]]
print("\nmeta len: min", min(lens), "max", max(lens), "150-160:", sum(1 for x in lens if 150 <= x <= 160))
print("title len: min", min(len(r["title"]) for r in rows), "max", max(len(r["title"]) for r in rows))

# type counts
print("\njsonld types:", Counter(t for r in rows for t in r["types"].split("|") if t).most_common(12))
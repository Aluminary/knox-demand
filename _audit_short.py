import os, csv, json, re, urllib.request, urllib.error
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
base = "https://5cd66aa1.knox-demand.pages.dev"

rows = list(csv.DictReader(open(os.path.join(root, "_audit_5cd_dec06.tsv"), encoding="utf-8"), delimiter="\t"))
print("rows:", len(rows))
print("\n-- title length dist --")
print(sorted(Counter(int(r["title_len"]) // 10 * 10 for r in rows).items()))
print("\n-- title >65 or <30 --")
for r in rows:
    n = int(r["title_len"])
    if n < 30 or n > 65:
        print(n, r["slug"], "|", r["title"][:120])

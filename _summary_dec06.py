import csv, os, re, json
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
rows = list(csv.DictReader(open(os.path.join(root, "_audit_5cd_dec06.tsv"), encoding="utf-8"), delimiter="\t"))

print("total rows:", len(rows))
ml = [int(r["meta_len"]) for r in rows]
tl = [int(r["title_len"]) for r in rows]
print("meta length: min %d max %d avg %.0f" % (min(ml), max(ml), sum(ml)/len(ml)))
print("meta 0-149:", sum(1 for n in ml if n < 150), "150-160:", sum(1 for n in ml if 150 <= n <= 160), "161+:", sum(1 for n in ml if n > 160))
print("title 50-60:", sum(1 for n in tl if 50 <= n <= 60), "under 50:", sum(1 for n in tl if n < 50))
print("statuses:", Counter(r["status"] for r in rows))
print("schema blocks:", Counter(r["schema"] for r in rows))
print("h1 presence:", Counter(r["h1"] for r in rows))
print("og:", Counter(r["og"] for r in rows))

print("\n-- pages with meta < 150 --")
for r in rows:
    if int(r["meta_len"]) < 150:
        print(f'{r["meta_len"]:>4}  {r["slug"]}  |  {r["meta"][:110]}')

print("\n-- pages with title < 50 --")
for r in rows:
    if int(r["title_len"]) < 50:
        print(f'{r["title_len"]:>4}  {r["slug"]}  |  {r["title"]}')

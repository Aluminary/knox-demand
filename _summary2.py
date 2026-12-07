import csv, os, json
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
rows = list(csv.DictReader(open(os.path.join(root, "_audit_5cd_dec06.tsv"), encoding="utf-8"), delimiter="\t"))

ml = [int(r["meta_len"]) for r in rows]
tl = [int(r["title_len"]) for r in rows]
print("total rows:", len(rows))
print("meta: min %d max %d avg %.0f | <150: %d | 150-160: %d" % (min(ml), max(ml), sum(ml)/len(ml), sum(1 for n in ml if n < 150), sum(1 for n in ml if 150 <= n <= 160)))
print("title: min %d max %d avg %.0f | <50: %d | 50-60: %d" % (min(tl), max(tl), sum(tl)/len(tl), sum(1 for n in tl if n < 50), sum(1 for n in tl if 50 <= n <= 60)))
print("statuses:", Counter(r["status"] for r in rows))
print("schema blocks:", Counter(r["schema"] for r in rows))
print("has h1:", sum(1 for r in rows if r["hr1"] == "1"), "/", len(rows))

titles = Counter(r["title"] for r in rows)
print("\ndistinct titles:", len(titles), "of", len(rows))
dups = [(n, t) for t, n in titles.items() if n > 1]
print("duplicate title groups:", len(dups), "pages involved:", sum(n for n, _ in dups))
dups.sort(reverse=True)
for n, t in dups[:8]:
    print(f"  {n:>3}x  {t[:90]}")

print("\n-- meta < 150 (first 40) --")
n = 0
for r in rows:
    if int(r["meta_len"]) < 150:
        n += 1
        if n <= 40:
            print(f'{r["meta_len"]:>4}  {r["slug"]}  |  {r["title"][:60]}')
print("... total", n)

print("\n-- title < 35 --")
for r in rows:
    if int(r["title_len"]) < 35:
        print(f'{r["title_len"]:>4}  {r["slug"]}  |  {r["title"]}')

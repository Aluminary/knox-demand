import csv, json, os
from collections import Counter

os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))
print("rows", len(rows))
print("http", Counter(r["http"] for r in rows))

titles = [r["title"] for r in rows if r["title"]]
print("titles", len(titles), "unique", len(set(titles)))
print("title len min/max", min(map(len, titles)), max(map(len, titles)))
print("title <50", sum(1 for t in titles if len(t) < 50))
print("title >60", sum(1 for t in titles if len(t) > 60))
print("title 50-60", sum(1 for t in titles if 50 <= len(t) <= 60))

metas = [int(r["meta_len"]) for r in rows if r["meta_len"]]
print("\nmetas present", len(metas), "missing", sum(1 for r in rows if not r["meta"]))
print("meta len min/max", min(metas), max(metas))
print("meta <120", sum(1 for n in metas if n < 120))
print("meta 120-149", sum(1 for n in metas if 120 <= n < 150))
print("meta 150-160", sum(1 for n in metas if 150 <= n <= 160))
print("meta >160", sum(1 for n in metas if n > 160))

ldv = Counter(r["ld_valid"] for r in rows)
ldbad = Counter(r["ld_bad"] for r in rows)
print("\nld_valid", ldv)
print("ld_bad", ldbad)
print("schema types", Counter(r["schema"].split(";")[-1].strip() for r in rows if ";" in r["schema"]).most_common(10))

print("\nh1 counts", Counter(r["h1_count"] for r in rows))
print("duplicate titles", len(titles) - len(set(titles)))
print("duplicate h1", len([r["h1"] for r in rows if r["h1"]]) - len({r["h1"] for r in rows if r["h1"]}))

print("\nnon-OK rows:")
for r in rows:
    if r["status"] != "OK":
        print(f"{r['path']} | {r['http']} | H1:{r['h1_count']} | meta:{r['meta_len']} | {r['status']}")

print("\nrows with multiple schema blocks:")
for r in rows:
    if r["schema"].count("/") >= 1 and r["ld_valid"] != "1":
        print(r["path"], r["schema"])

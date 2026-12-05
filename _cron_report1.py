import csv, json, re
from collections import Counter
rows = list(csv.DictReader(open("_cron_audit.csv", encoding="utf-8")))
print("rows:", len(rows))
print("\n-- missing meta --")
for r in rows:
    if not r["meta"]:
        print(r["slug"], "|", r["title"][:90], "|", r["h1"][:70])
print("\n-- meta len buckets --")
buckets = Counter()
for r in rows:
    n = int(r["meta_len"] or 0)
    buckets[min(n//25*25, 175)] += 1
print(sorted(buckets.items()))
print("meta <150:", sum(1 for r in rows if int(r["meta_len"] or 0) < 150))
print("meta 150-160:", sum(1 for r in rows if 150 <= int(r["meta_len"] or 0) <= 160))
print("meta >160:", sum(1 for r in rows if int(r["meta_len"] or 0) > 160))
print("\n-- title len buckets --")
tb = Counter()
for r in rows:
    n = len(r["title"])
    tb[min(n//10*10, 80)] += 1
print(sorted(tb.items()))
print("title <50:", sum(1 for r in rows if len(r["title"]) < 50))
print("title 50-60:", sum(1 for r in rows if 50 <= len(r["title"]) <= 60))
print("title >60:", sum(1 for r in rows if len(r["title"]) > 60))
print("\n-- schema types --")
tc = Counter()
for r in rows:
    for t in json.loads(r["types"].replace("'", '"')) if r["types"].startswith("[") else []:
        tc[str(t)] += 1
print(tc.most_common(20))
print("\n-- ld block counts --", Counter(r["ld"] for r in rows))
print("\n-- sample rows --")
for r in rows[:3]:
    print(r["slug"], r["status"], len(r["title"]), r["meta_len"], r["ld"], r["types"], r["final"])
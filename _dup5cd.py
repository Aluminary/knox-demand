import csv, os, re
from collections import Counter, defaultdict
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))

by_title = defaultdict(list)
for r in rows:
    by_title[r["title"]].append(r["path"])

print("unique titles:", len(by_title), "pages:", len(rows))
print("\ntop duplicate groups:")
for t, ps in sorted(by_title.items(), key=lambda x: -len(x[1]))[:15]:
    print(f"{len(ps):3d}  {t[:100]}")
    for p in ps[:3]:
        print("      ", p)

print("\nsample page titles (first 20):")
for r in rows[:20]:
    print(f"{r['path'][:60]:<62} | {r['title'][:80]}")

# schema per page sample
print("\nschema examples:")
for r in rows[:3] + rows[100:102] + [x for x in rows if x['path']=='/search.html']:
    print(r['path'], "|", r['schema'], "| ld_valid", r['ld_valid'], "ld_bad", r['ld_bad'])

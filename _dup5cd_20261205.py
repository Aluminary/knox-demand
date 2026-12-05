import csv, os
from collections import Counter, defaultdict
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))

def dup_count(key):
    bt = defaultdict(list)
    for r in rows:
        bt[r[key]].append(r["path"])
    dups = {t: ps for t, ps in bt.items() if len(ps) > 1}
    return len(bt), len(dups), sum(len(ps) for ps in dups.values())

for k in ["title", "h1", "meta"]:
    u, g, p = dup_count(k)
    print(f"{k}: unique={u} dup_groups={g} pages_in_dups={p}")

gen = [r for r in rows if r["title"].startswith("Home ") and r["title"].endswith("— Knox Demand Guide")]
print("\ngeneric 'Home ... Guide' titles:", len(gen))
print("unique generic titles:", len({r["title"] for r in gen}))

bt = defaultdict(list)
for r in rows:
    bt[r["title"]].append(r["path"])
print("\nlargest groups:")
for t, ps in sorted(bt.items(), key=lambda x: -len(x[1]))[:8]:
    print(len(ps), "|", t[:90], "|", ps[0], "...", ps[-1])

import csv, os, re
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))

def short(s, n=95):
    s = (s or "").replace("|", "/").strip()
    return s if len(s) <= n else s[: n - 1] + "…"

probs = [r for r in rows if r["status"] != "OK"]
print("PROBLEM ROWS:", len(probs))
for r in probs:
    meta = "MISSING (og:description only)" if not r["meta"] else short(r["meta"], 120)
    h1 = "none" if r["h1_count"] == "0" else short(r["h1"], 80)
    print(f"| {r['path']} | {r['http']} | {short(r['title'], 90)} | {h1} | {meta} | {r['schema']} | {r['status']} |")

print("\nOK:", sum(1 for r in rows if r["status"] == "OK"))
print("TOTAL:", len(rows))

# meta length stats
ml = [len(r["meta"]) for r in rows if r["meta"]]
print("meta present", len(ml), "<120", sum(1 for x in ml if x < 120), "120-159", sum(1 for x in ml if 120 <= x < 160), ">=160", sum(1 for x in ml if x >= 160))

# title duplicates
from collections import Counter, defaultdict
bt = defaultdict(list)
for r in rows:
    bt[r["title"]].append(r["path"])
dups = {t: ps for t, ps in bt.items() if len(ps) > 1}
print("unique titles", len(bt), "dup groups", len(dups), "pages in dups", sum(len(ps) for ps in dups.values()))

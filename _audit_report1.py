import csv, json
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
ok = [r for r in rows if r["Status"] == "OK"]
print("OK pages:", len(ok))
print("InIndex among OK:", Counter(r["InIndex"] for r in ok))

print("\n=== OK pages with issues ===")
for r in ok:
    if r["Issues"]:
        print(r["Page"], "|", r["Issues"], "| H1:", repr(r["H1"][:60]), "| schema:", r["Schema"])

print("\n=== schema distribution (OK pages) ===")
print(Counter(r["Schema"] for r in ok).most_common(20))

print("\n=== title/meta length stats (OK pages) ===")
import statistics
tl = [int(r["TitleLen"]) for r in ok if r["TitleLen"]]
ml = [int(r["MetaLen"]) for r in ok if r["MetaLen"]]
print("title len min/avg/max:", min(tl), round(statistics.mean(tl),1), max(tl))
print("meta len min/avg/max:", min(ml), round(statistics.mean(ml),1), max(ml))

print("\n=== duplicate titles among OK ===")
tc = Counter(r["Title"] for r in ok)
for t, c in tc.most_common(10):
    if c > 1:
        print(c, repr(t[:100]))

print("\n=== pages with no meta ===")
for r in ok:
    if not r["Meta"]:
        print(r["Page"], "|", r["Title"][:80], "| schema:", r["Schema"])

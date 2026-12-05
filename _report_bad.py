import csv, json, os
from collections import Counter

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
print("rows:", len(rows))
bad = [r for r in rows if r["Status"] != "OK"]
print("bad:", len(bad))
for r in bad:
    print("\n===", r["Page"], "| HTTP", r["HTTP"], "|", r["Status"])
    print("  Issues:", r["Issues"])
    print("  Title:", r["Title"][:150])
    print("  Meta len:", r["MetaLen"], "H1:", r["H1"][:120], "Schema:", r["Schema"][:120], "bad:", r["SchemaBad"])

print("\nIssue detail counts:")
ic = Counter()
for r in bad:
    for i in filter(None, r["Issues"].split(";")):
        ic[i] += 1
for k, v in ic.most_common():
    print(f"  {k}: {v}")

print("\nSchema distribution:")
print(Counter(r["Schema"] for r in rows).most_common())

print("\nNo meta:", sum(1 for r in rows if r["MetaLen"] == "0" or r["MetaLen"] == 0))
print("No title:", sum(1 for r in rows if not r["Title"]))
print("No h1:", sum(1 for r in rows if not r["H1"]))
print("Multi h1:", sum(1 for r in rows if r["H1Count"] not in ("0", "1", "")))
print("Title len >70:", sum(1 for r in rows if int(r["TitleLen"] or 0) > 70))
print("Meta len >160:", sum(1 for r in rows if int(r["MetaLen"] or 0) > 160))
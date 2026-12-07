import csv

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final.csv", encoding="utf-8-sig")))
bad = [r for r in rows if r["status"] != "OK"]
print("non-OK rows:", len(bad))
for r in bad:
    print("=" * 100)
    print("PAGE:", r["path"], "| HTTP:", r["http"], "| in SI:", r["in_si"])
    print("TITLE:", r["title"], f"({r['title_len']})")
    print("H1:", r["h1"], f"(count {r['h1_count']})")
    print("META:", r["meta"][:300], f"(len {r['meta_len']})")
    print("SCHEMA:", r["schema"], "| x-robots:", r["x_robots"], "| canonical:", r["canonical"][:80])
    print("STATUS:", r["status"])

print("\nTop 10 pages by issue count:")
from collections import Counter
print(Counter(r["status"] for r in rows).most_common(10))
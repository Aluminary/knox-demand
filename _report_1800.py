import csv, collections

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261206_final.csv", encoding="utf-8-sig")))
print("TOTAL", len(rows))
bad = [r for r in rows if r["status"] != "OK"]
print("PROBLEMS", len(bad))
for r in bad:
    print(f"{r['path']:<50} {r['http']} | H1:{r['h1_count']} | {r['status']}")

print("\n--- reason counts ---")
c = collections.Counter()
for r in bad:
    for part in r["status"].split("; "):
        c[part.split(" ")[0]] += 1
print(c)

print("\n--- HTTP status counts ---")
print(collections.Counter(r["http"] for r in rows))

print("\n--- schema types for OK pages ---")
print(collections.Counter(r["ld_types"] for r in rows).most_common(10))
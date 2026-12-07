import csv, collections
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
print("rows",len(rows))
ok=[r for r in rows if r["status"]=="OK"]
bad=[r for r in rows if r["status"]!="OK"]
print("OK",len(ok),"BAD",len(bad))
print("\nschema types (all):")
print(collections.Counter(r["schema"] for r in rows).most_common(12))
print("\nMeta status:")
print(collections.Counter(r["meta_status"] for r in rows))
print("\nBAD ROWS")
for r in bad:
    print("-"*100)
    print(r["path"], "|", r["http"], "| H1:", r["h1_count"], "| meta:", r["meta_status"], "| schema:", r["schema"], "| badhost:", r["bad_host"])
    print("TITLE:", r["title"])
    print("META:", (r["meta"] or "")[:300])
    print("STATUS:", r["status"])

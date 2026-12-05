import csv, collections

rows = list(csv.DictReader(open("_audit_work/SEO_audit_fresh.csv", encoding="utf-8")))
print("rows:", len(rows))
print("status:", collections.Counter("OK" if r["Status"].startswith("OK") else "SOFT404" for r in rows))
print("inindex:", collections.Counter(r["InIndex"] for r in rows))
print("no_meta:", sum(1 for r in rows if r["Status"].startswith("OK") and not r["Meta"].strip()))
print("no_h1:", sum(1 for r in rows if r["Status"].startswith("OK") and not r["H1"].strip()))
print("malformed_ld:", sum(1 for r in rows if "MALFORMED_LD" in r["Issues"]))
print("thin:", sum(1 for r in rows if "THIN" in r["Issues"]))
print("dup_title:", sum(1 for r in rows if "DUPLICATE_TITLE" in r["Issues"]))
print("\nnot in index (first 20):")
for r in rows:
    if r["InIndex"] == "NO":
        print(" ", r["Page"], "|", r["Status"][:30])
print("\nfailing live rows:")
for r in rows:
    if r["Status"].startswith("OK") and ("NO_META" in r["Issues"] or "NO_H1" in r["Issues"]):
        print(f"| {r['Page']} | {r['HTTP']} | {r['Title']} | {r['H1'] or 'MISSING'} | {r['Meta'] or 'MISSING'} | {r['Schema']} | {r['Status']} / {r['Issues']} |")

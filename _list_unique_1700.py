import csv, json
from collections import defaultdict

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
indexed = [r for r in rows if "not in search-index" not in (r["issues"] or "")]
extra = [r for r in rows if "not in search-index" in (r["issues"] or "")]

by_title = defaultdict(list)
for r in indexed:
    by_title[r["title"]].append(r["path"])

print("INDEXED UNIQUE TITLES:", len(by_title))
for t, ps in sorted(by_title.items(), key=lambda kv: (len(kv[1]), kv[0])):
    if len(ps) == 1:
        r = next(x for x in indexed if x["path"] == ps[0])
        print(f"  {r['path']:<30} | meta={r['meta_len']:>3} | ld={r['ld_valid']:>2} {r['ld_types']:<30} | {r['status']}")
print("\nEXTRA:")
for r in extra:
    print(f"  {r['path']:<30} | meta={r['meta_len']:>3} | ld={r['ld_valid']:>2} {r['ld_types']:<30} | {r['status']}")

# meta status for unique pages
print("\nUNIQUE PAGE DETAIL")
for t, ps in sorted(by_title.items(), key=lambda kv: kv[0]):
    if len(ps) == 1:
        r = next(x for x in indexed if x["path"] == ps[0])
        print("|", r["path"], "|", r["http"], "|", r["title"], "|", r["h1_count"] + ": " + r["h1"], "|", (str(r["meta_len"]) + " chars" if r["meta"] else "MISSING"), "|", r["ld_valid"] + " valid, " + r["ld_types"], "|", r["status"])
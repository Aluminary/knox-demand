import csv, json, os
ROOT = "C:/Users/Nathans first comput/knox"
rows = list(csv.DictReader(open(os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1634.csv"), encoding="utf-8")))
bugs = [r for r in rows if r["url_bug"] == "True"]
print("url_bug pages:", len(bugs))
for r in bugs:
    print(f"  {r['page']:<45} schema={r['schema'][:50]} status={r['status'][:40]}")
print("\nno-meta pages:")
for r in rows:
    if r["meta_len"] == "0":
        print(f"  {r['page']:<45} title={r['title'][:60]!r} ld={r['ld_valid']} types={r['ld_types']}")
print("\nstatus counts:")
from collections import Counter
print(Counter(r["status"].split(":")[0] for r in rows))
print("\nschema type counts:")
print(Counter(r["ld_types"] for r in rows))
print("\nbytes distribution for fallbacks:")
print(Counter(r["bytes"] for r in rows if r["soft404"] == "True"))

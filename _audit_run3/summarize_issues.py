import json
from collections import Counter

sc = json.load(open("_audit_run3/schema_scan.json"))
bad = [r for r in sc if r.get("malformed_urls")]
print("pages with malformed schema URLs:", len(bad))
for r in bad:
    print(r["slug"], "| blocks", r["blocks"], "|", r["malformed_urls"][0][:160])

ex = json.load(open("_audit_run3/results_extra.json"))
print("\nextra pages:", len(ex))
print("size dist:", Counter(r["size"] for r in ex).most_common(5))
print("all 7159:", all(r["size"] == 7159 for r in ex))
print("titles:", Counter(r["title"] for r in ex).most_common(3))
print("ld blocks:", Counter(r["ld_blocks"] for r in ex))

si = json.load(open("_audit_run3/results.json"))
print("\nSI pages:", len(si))
print("SI sizes:", Counter(r["size"] for r in si).most_common(5))
print("SI all 200:", all(r["status"] == 200 for r in si))
print("SI missing meta:", [r["slug"] for r in si if not r["meta"]])
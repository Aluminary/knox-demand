import csv, re
from collections import Counter

for label, path in [("5cd66aa1", "audit_tmp/audit_live.csv"), ("production", "audit_tmp/audit_prod.csv")]:
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    print("=" * 70)
    print(label, "pages:", len(rows))
    print("status:", Counter(r["status"] for r in rows))
    print("x-robots:", Counter(r["x_robots"] for r in rows))
    print("meta robots:", Counter(r["meta_robots"] for r in rows))
    print("missing meta:", sum(1 for r in rows if not r["meta"]))
    print("missing h1:", sum(1 for r in rows if not r["h1"]))
    print("missing title:", sum(1 for r in rows if not r["title"]))
    print("no ld:", sum(1 for r in rows if r["ld_blocks"] == "0"))
    print("ld invalid:", sum(1 for r in rows if int(r["ld_blocks"]) > 0 and int(r["ld_valid"]) == 0))
    print("no canonical:", sum(1 for r in rows if not r["canonical"]))
    print("title>60:", sum(1 for r in rows if len(r["title"]) > 60))
    print("meta<50:", sum(1 for r in rows if len(r["meta"]) < 50))
    num = [r for r in rows if re.match(r"^\d{1,2}\s", r["title"])]
    print("numeric stub titles:", len(num))
    if num:
        print("  sample:", [(r["slug"], r["title"]) for r in num[:8]])
    tc = Counter(r["title"] for r in rows if r["title"])
    dups = [(t, c) for t, c in tc.items() if c > 1]
    print("duplicate title groups:", len(dups), "pages in groups:", sum(c for _, c in dups))
    if dups:
        print("  top:", dups[:5])
    print("ld types:", Counter(r["ld_types"] for r in rows).most_common(6))
    print("\nmissing meta:")
    for r in rows:
        if not r["meta"]:
            print("  ", r["slug"], "|", r["title"][:90])
    print("\nmissing meta robots:")
    for r in rows:
        if not r["meta_robots"]:
            print("  ", r["slug"], "|", r["title"][:90])
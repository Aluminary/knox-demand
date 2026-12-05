import csv, os
os.chdir(r"C:\Users\Nathans first comput\knox")
for fn in ["_audit_5cd66aa1.csv", "_audit_5cd66aa1_problems.csv"]:
    print("=" * 70)
    print(fn)
    rows = list(csv.DictReader(open(fn, encoding="utf-8-sig")))
    print("rows:", len(rows))
    if "status" in rows[0]:
        for r in rows:
            if r.get("status", "OK") != "OK":
                print(r.get("path"), "|", r.get("http"), "|", r.get("status"), "|", r.get("title", "")[:80])
    else:
        for r in rows:
            print(r.get("Page"), "|", r.get("HTTP"), "|", r.get("Status"))

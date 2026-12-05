import csv, os, re
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1.csv", encoding="utf-8-sig")))
print("rows", len(rows))
for r in rows[:5]:
    print(repr(r["path"]), "|", r["http"], "|", r["status"])
non = [r["path"] for r in rows if not re.search(r"page\d+_", r["path"])]
print("\nnon pageNN_ count:", len(non))
for p in non[:80]:
    print(repr(p))

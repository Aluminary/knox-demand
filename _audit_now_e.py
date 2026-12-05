import csv, json, os
from urllib.parse import urlparse
os.chdir(r"C:\Users\Nathans first comput\knox")

d = json.load(open("search-index.json", encoding="utf-8"))
si_slugs = {p["slug"] for p in d["pages"]}
print("SI pages:", len(si_slugs))

rows = list(csv.DictReader(open("_audit_5cd66aa1.csv", encoding="utf-8-sig")))
def norm(p):
    p = p.strip()
    if "://" in p:
        p = urlparse(p).path
    if p in ("/", ""):
        return "index.html"
    return p.lstrip("/")

audit_slugs = {norm(r["path"]) for r in rows}
print("audit rows:", len(rows), "unique slugs:", len(audit_slugs))
print("in audit not SI:", len(audit_slugs - si_slugs), sorted(audit_slugs - si_slugs)[:40])
print("in SI not audit:", len(si_slugs - audit_slugs), sorted(si_slugs - audit_slugs)[:40])

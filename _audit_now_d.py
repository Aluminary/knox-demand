import csv, json, os, re
os.chdir(r"C:\Users\Nathans first comput\knox")

d = json.load(open("search-index.json", encoding="utf-8"))
si_slugs = {p["slug"] for p in d["pages"]}
print("SI pages:", len(si_slugs))

rows = list(csv.DictReader(open("_audit_5cd66aa1.csv", encoding="utf-8-sig")))
paths = [r["path"] for r in rows]
print("audit rows:", len(paths), "unique:", len(set(paths)))

def norm(p):
    p = p.strip()
    if p == "https://5cd66aa1.knox-demand.pages.dev/" or p == "https://5cd66aa1.knox-demand.pages.dev":
        return "index.html"
    if p.startswith("https://5cd66aa1.knox-demand.pages.dev/"):
        return p.split("/")[-1] if p.rstrip("/").endswith("/") else p.rstrip("/").split("/")[-1]
    return p

audit_slugs = {norm(p) for p in paths}
print("audit slugs:", len(audit_slugs))
missing_in_si = sorted(audit_slugs - si_slugs)
missing_in_audit = sorted(si_slugs - audit_slugs)
print("in audit not SI:", len(missing_in_si), missing_in_si[:30])
print("in SI not audit:", len(missing_in_audit), missing_in_audit[:30])

# status values
from collections import Counter
print("\nstatus:", Counter(r["status"] for r in rows))
print("http:", Counter(r["http"] for r in rows))
print("fallback:", Counter(r["fallback"] for r in rows))

# try import bs4
try:
    import bs4
    print("\nbs4 OK", bs4.__version__)
except Exception as e:
    print("\nbs4 missing", e)

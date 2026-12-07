import csv, re
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
bad=[r for r in rows if r["status"]!="OK"]

def trunc(s,n=70):
    s=re.sub(r"\s+"," ",s or "").strip()
    return s if len(s)<=n else s[:n-1]+"…"

def meta_cell(r):
    if r["meta_status"]=="valid":
        return f"valid ({len(r['meta'])})"
    return "MISSING (malformed <meta>)"

def schema_cell(r):
    base=r["schema"].replace(" valid;",";")
    if r["bad_host"]:
        base += f" + BADHOST×{r['bad_host']}"
    return base

print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in bad:
    h1 = f"{r['h1_count']}: {trunc(r['h1'],45)}" if r["h1"] else "0"
    print(f"| {r['path']} | {r['http']} | {trunc(r['title'],60)} | {h1} | {meta_cell(r)} | {trunc(schema_cell(r),55)} | {trunc(r['status'],90)} |")

print("\nCOUNTS", len(rows), len(bad), len(rows)-len(bad))

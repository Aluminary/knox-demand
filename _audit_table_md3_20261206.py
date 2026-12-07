import csv, re
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
bad=[r for r in rows if r["status"]!="OK"]

def esc(s):
    return re.sub(r"\s+"," ",s or "").strip().replace("|","\\|")

def trunc(s,n=90):
    s=esc(s)
    return s if len(s)<=n else s[:n-1]+"…"

def meta_cell(r):
    if r["meta_status"]=="valid":
        return f"valid ({len(r['meta'])})"
    return "MISSING (malformed <meta>)"

def schema_cell(r):
    base=r["schema"].replace(" valid;",";")
    if int(r["bad_host"] or 0)>0:
        base += f" + BADHOST×{r['bad_host']}"
    return trunc(base,70)

lines=[]
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in bad:
    h1 = f"{r['h1_count']}: {trunc(r['h1'],55)}" if r["h1"] else "0"
    lines.append(f"| {r['path']} | {r['http']} | {trunc(r['title'],80)} | {h1} | {meta_cell(r)} | {schema_cell(r)} | {trunc(r['status'],110)} |")
open("_audit_5cd66aa1_20261206_table.md","w",encoding="utf-8").write("\n".join(lines)+"\n")
print("\n".join(lines))

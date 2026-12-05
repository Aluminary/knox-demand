import csv, re
from collections import Counter

def export(inp, outp, label):
    rows = list(csv.DictReader(open(inp, encoding="utf-8")))
    tc = Counter(r["title"] for r in rows if r["title"])
    dups = {t for t, c in tc.items() if c > 1}
    with open(outp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"])
        for r in rows:
            notes = []
            if r["status"] != "200":
                notes.append("HTTP " + r["status"])
            if not r["title"]:
                notes.append("no title")
            if not r["meta"]:
                notes.append("no meta")
            if not r["h1"]:
                notes.append("no H1")
            if int(r["ld_blocks"]) == 0:
                notes.append("no schema")
            elif int(r["ld_valid"]) == 0:
                notes.append("invalid JSON-LD")
            if r["title"] in dups:
                notes.append("duplicate title")
            if r["canonical"] and "3cae537a" in r["canonical"]:
                notes.append("canonical old host")
            status = "FAIL" if any(n in ("no title", "no meta", "no H1", "no schema", "invalid JSON-LD", "HTTP 404", "HTTP 500") for n in notes) else ("WARN: " + "; ".join(notes) if notes else "OK")
            meta = "MISSING" if not r["meta"] else f"Yes ({len(r['meta'])})"
            schema = r["ld_types"] if r["ld_types"] else "MISSING"
            w.writerow([r["slug"], r["status"], r["title"], r["h1"], meta, schema, status])
    print(label, "->", outp, len(rows), "rows")

export("audit_tmp/audit_live.csv", "audit_tmp/audit_5cd66aa1.csv", "5cd66aa1")
export("audit_tmp/audit_prod.csv", "audit_tmp/audit_production.csv", "production")
import csv, os

ROOT = r"C:/Users/Nathans first comput/knox"
rows = list(csv.DictReader(open(os.path.join(ROOT, "_audit_5cd66aa1_20261206.csv"), encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]
soft = [r for r in probs if "soft 404" in r["status"]]
other = [r for r in probs if "soft 404" not in r["status"]]

def page(p):
    if p == "/":
        return "/"
    return p if p.endswith(".html") else p + ".html"

def trunc(s, n):
    s = (s or "").replace("\n", " ").strip()
    return s if len(s) <= n else s[:n-1] + "…"

def meta_cell(r):
    if r["meta"]:
        return trunc(r["meta"], 70)
    return "MISSING (malformed `<meta>` tag; text present)"

def schema_cell(r):
    s = r["schema"] or "—"
    if "malformed JSON-LD URL" in r["status"]:
        s += " (bad host URL)"
    return trunc(s, 90)

def status_cell(r):
    return trunc(r["status"], 140)

print(f"<!-- total {len(rows)} probs {len(probs)} other {len(other)} soft {len(soft)} -->")
print("\n### Non-soft-404 issue pages\n")
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(other, key=lambda x: x["path"]):
    h1 = r["h1"] if r["h1_count"] == 1 else f"{r['h1_count']} H1s"
    print(f"| {page(r['path'])} | {r['http']} | {trunc(r['title'], 75)} | {h1} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |")

print("\n### Soft 404s (serve homepage with 200)\n")
print("| Page | HTTP | Served title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(soft, key=lambda x: x["path"]):
    print(f"| {page(r['path'])} | {r['http']} | {trunc(r['title'], 60)} | {r['h1_count']} | {trunc(r['meta'], 60)} | {trunc(r['schema'], 70)} | soft 404 (homepage body); malformed JSON-LD URL |")
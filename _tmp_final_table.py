import csv, json

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]


def trunc(s, n=80):
    s = (s or "").replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def schema(r):
    n = int(r["ld_valid"])
    bad = int(r["ld_bad"]) if r["ld_bad"] else 0
    types = r["ld_types"].replace("; ", ", ")
    s = f"{n} valid"
    if bad:
        s += f", {bad} invalid"
    if types:
        s += f" ({types})"
    if "malformed JSON-LD host" in r["status"]:
        s += " [bad host]"
    return s


print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in probs:
    h1 = f"{r['h1_count']}: {trunc(r['h1'], 55)}" if r["h1"] else str(r["h1_count"])
    meta = f"{r['meta_len']} chars" if r["meta"] else "**MISSING**"
    title = trunc(r["title"], 85)
    status = r["status"].replace("|", "/")
    print(f"| {r['path']} | {r['http']} | {title} | {h1} | {meta} | {schema(r)} | {status} |")

print("\nSummary:")
print(f"pages={len(rows)} ok={len(rows)-len(probs)} issues={len(probs)} http200={sum(1 for r in rows if r['http']=='200')}")
print(f"soft404={sum(1 for r in rows if 'soft 404' in r['status'])} nometa={sum(1 for r in rows if 'no meta description' in r['status'])} badhost={sum(1 for r in rows if 'malformed JSON-LD host' in r['status'])} notsi={sum(1 for r in rows if 'not in search-index' in r['status'])}")
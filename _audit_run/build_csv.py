import json, csv, collections

d = json.load(open("_audit_run/full.json", encoding="utf-8"))
ok = [r for r in d if r["status"] == 200]
s2 = json.load(open("_audit_run/schema2.json"))
sch = {r["slug"]: r for r in s2}

def issues(r):
    out = []
    if not (50 <= r["tlen"] <= 60): out.append("title_len")
    if not (150 <= r["mlen"] <= 160): out.append("meta_len")
    if not r["h1"]: out.append("no_h1")
    if r["cancount"] != 1: out.append("no_canonical")
    if r["mdcount"] > 1: out.append("dup_meta")
    if r["ogtype"] > 1: out.append("dup_ogtype")
    s = sch.get(r["slug"], {})
    if s.get("article") and not s.get("article_img"): out.append("article_no_image")
    if s.get("faq_bad"): out.append("faq_no_mainEntity")
    if r["invalid"]: out.append("invalid_jsonld")
    if r["ld"] == 0: out.append("no_schema")
    return out

rows = []
for r in sorted(ok, key=lambda x: x["slug"]):
    iss = issues(r)
    rows.append({
        "Page": r["slug"],
        "HTTP": r["status"],
        "Title": r["title"][:80],
        "H1": (r["h1"][:70].replace("\n", " ")),
        "Meta": f"Y({r['mlen']})" if 150 <= r["mlen"] <= 160 else (f"NONE" if r["mlen"] == 0 else f"N({r['mlen']})"),
        "Schema": ",".join(r["types"]) or "NONE",
        "Status": "PASS" if not iss else "FAIL",
        "Issues": ";".join(iss),
    })

with open("_audit_run/audit_full.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

cnt = collections.Counter()
for r in rows:
    for i in r["Issues"].split(";"):
        if i: cnt[i] += 1

print("total:", len(rows))
print("PASS:", sum(1 for r in rows if r["Status"] == "PASS"))
print("FAIL:", sum(1 for r in rows if r["Status"] == "FAIL"))
print("\nissue counts:")
for k, v in cnt.most_common():
    print(f"  {k:24s} {v}")

print("\n=== pages with most issues ===")
multi = sorted(rows, key=lambda r: -len(r["Issues"].split(";")))[:8]
for r in multi:
    print(f"  {r['Page']:42s} | {r['Issues']}")

print("\n=== sample PASS rows (if any) ===")
for r in [x for x in rows if x["Status"] == "PASS"][:5]:
    print("  ", r["Page"], r["Title"][:50])
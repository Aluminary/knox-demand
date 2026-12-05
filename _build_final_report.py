import json, os, csv, collections

ROOT = r"C:\Users\Nathans first comput\knox"
OUTDIR = os.path.join(ROOT, "_audit_work")
os.makedirs(OUTDIR, exist_ok=True)

base = [json.loads(l) for l in open(os.path.join(ROOT, "_audit_results.jsonl"), encoding="utf-8") if l.strip()]
deep = {}
for l in open(os.path.join(ROOT, "_deep_results.jsonl"), encoding="utf-8"):
    if l.strip():
        r = json.loads(l)
        deep[r["file"]] = r
si = set(p["slug"] for p in json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["pages"])

rows = []
for r in base:
    f = r["file"]
    d = deep.get(f, {})
    note = ""
    if f == "index.html":
        status = "OK"
        note = "HOMEPAGE"
    elif r.get("status") == "OK":
        status = "OK"
    else:
        status = "SOFT404"
        note = "HOMEPAGE_200"

    title = (d.get("title") or r.get("title") or "").strip()
    meta = (d.get("meta") or r.get("meta") or "").strip()
    h1 = (d.get("h1") or r.get("h1") or "").strip()
    if d.get("ld_types"):
        types = []
        for t in d["ld_types"]:
            if t not in types:
                types.append(t)
        schema = ",".join(types)
    else:
        schema = "Organization,Article (homepage fallback)"
    words = d.get("words", "")
    issues = []
    if status == "SOFT404":
        issues.append("SOFT404")
    else:
        if not meta: issues.append("NO_META")
        if not h1: issues.append("NO_H1")
        if d.get("malformed_url"): issues.append("MALFORMED_LD")
        if words != "" and int(words) < 300: issues.append("THIN")
    rows.append({
        "Page": f,
        "HTTP": r.get("http"),
        "Title": title,
        "H1": h1,
        "Meta": meta,
        "Schema": schema,
        "Status": status + ((" / " + note) if note else ""),
        "InIndex": "YES" if f in si else "NO",
        "Words": words,
        "Issues": ";".join(issues),
    })

# duplicate titles among OK rows
titles = collections.Counter(r["Title"] for r in rows if r["Status"] == "OK")
for r in rows:
    if r["Status"] == "OK" and titles[r["Title"]] > 1:
        r["Issues"] = (r["Issues"] + ";DUPLICATE_TITLE").lstrip(";")

# write CSV
csv_path = os.path.join(OUTDIR, "SEO_audit_fresh.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# write Markdown full table
md_path = os.path.join(OUTDIR, "SEO_audit_fresh.md")
with open(md_path, "w", encoding="utf-8") as fh:
    fh.write("# Knox Demand — Fresh Live SEO Audit\n\n")
    fh.write(f"URL: https://5cd66aa1.knox-demand.pages.dev  \n")
    fh.write(f"Rows: {len(rows)} (root HTML pages; 4 debug/stale files excluded)\n\n")
    fh.write("| Page | HTTP | Title | H1 | Meta | Schema | Status | InIndex | Words | Issues |\n")
    fh.write("|---|---|---|---|---|---|---|---|---|---|\n")
    for r in rows:
        def esc(x):
            return str(x).replace("|", "\\|").replace("\n", " ")
        fh.write(f"| {esc(r['Page'])} | {esc(r['HTTP'])} | {esc(r['Title'])} | {esc(r['H1'])} | {esc(r['Meta'])} | {esc(r['Schema'])} | {esc(r['Status'])} | {esc(r['InIndex'])} | {esc(r['Words'])} | {esc(r['Issues'])} |\n")

# failing live rows
fail = [r for r in rows if r["Status"] == "OK" and r["Issues"] and "DUPLICATE_TITLE" in r["Issues"] and (r["Issues"].count("NO_META") or r["Issues"].count("NO_H1"))]
# simpler: rows with NO_META or NO_H1
fail = [r for r in rows if r["Status"] == "OK" and ("NO_META" in r["Issues"] or "NO_H1" in r["Issues"])]
print("rows:", len(rows))
print("OK:", sum(1 for r in rows if r["Status"].startswith("OK")))
print("SOFT404:", sum(1 for r in rows if r["Status"].startswith("SOFT404")))
print("NO_META:", sum(1 for r in rows if "NO_META" in r["Issues"]))
print("NO_H1:", sum(1 for r in rows if "NO_H1" in r["Issues"]))
print("MALFORMED_LD:", sum(1 for r in rows if "MALFORMED_LD" in r["Issues"]))
print("THIN:", sum(1 for r in rows if "THIN" in r["Issues"]))
print("not in index:", sum(1 for r in rows if r["InIndex"] == "NO"))
print("\nFAIL ROWS:", len(fail))
for r in fail:
    print(r["Page"], "|", r["HTTP"], "|", r["Title"][:70], "|", r["H1"][:60], "|", r["Meta"][:40] or "MISSING", "|", r["Schema"][:60], "|", r["Status"], "|", r["Issues"])

# soft404 breakdown
soft = [r for r in rows if r["Status"] == "SOFT404"]
print("\nSOFT404:", len(soft))
print("page files:", sum(1 for r in soft if r["Page"].startswith("page")))
print("other:", [(r["Page"], r["Title"][:50]) for r in soft if not r["Page"].startswith("page")])
print("soft in index:", sum(1 for r in soft if r["InIndex"] == "YES"))

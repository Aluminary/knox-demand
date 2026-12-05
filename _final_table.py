import json, collections, csv

res = json.load(open("_audit_seo2_full.json"))
print("total:", len(res))
print("status:", collections.Counter(str(r.get("status")) for r in res))
redir = [r for r in res if r.get("final") != "/" + r["slug"].replace(".html", "") and r.get("final") != "/" + r["slug"]]
print("final_url differs from requested:", len(redir))
for r in redir[:5]:
    print("  ", r["slug"], "->", r["final"])

rows = []
for r in res:
    s = r["slug"]
    flags = []
    if r.get("broken_meta"):
        flags.append("meta tag malformed")
    if not r.get("meta"):
        flags.append("no meta")
    if r.get("doubled_domain"):
        flags.append("schema URL doubled")
    t = r.get("title") or ""
    if 0 < len(t) < 30:
        flags.append(f"title {len(t)} chars")
    if len(t) > 60:
        flags.append(f"title {len(t)} chars")
    m = r.get("meta") or ""
    if 0 < len(m) < 100:
        flags.append(f"meta {len(m)} chars")
    if r.get("h1_count") != 1:
        flags.append(f"H1 x{r.get('h1_count')}")
    if not r.get("title"):
        flags.append("no title")
    rows.append((s, r, flags))

flagged = [(s, r, f) for s, r, f in rows if f]
print("\nflagged pages:", len(flagged))
print("pages with only breadcrumb/org gap:", len(rows) - len(flagged))

with open("_audit_seo2_table.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["slug", "http", "title", "h1", "meta", "schema", "flags"])
    for s, r, f in sorted(flagged):
        types = ",".join(str(x) for x in (r.get("ld_types") or []))
        w.writerow([s, r.get("status"), r.get("title"), r.get("h1"), r.get("meta"), types, "; ".join(f)])

print("\n--- flagged table ---")
for s, r, f in sorted(flagged):
    print(f"{s} | {r.get('status')} | {r.get('title')[:50]} | {r.get('h1')[:40]} | meta={'Y' if r.get('meta') else 'N'} | {'/'.join(str(x) for x in (r.get('ld_types') or []))} | {'; '.join(f)}")
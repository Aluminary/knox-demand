import csv
import json
import re

rows = list(csv.DictReader(open("tmp/audit_5cd_20261206_2020.csv", encoding="utf-8-sig")))
issues = [r for r in rows if r["status"] != "OK"]
print("issue rows:", len(issues))
print()
for r in issues:
    schema = f"OK {r['ld_valid']}"
    if r["ld_types"]:
        schema += f" ({r['ld_types']})"
    if r["ld_bad_hosts"]:
        schema += f"; BAD HOST x{r['ld_bad_hosts']}"
    meta = r["meta"] if r["meta"] else "MISSING"
    meta_disp = f"{r['meta_len']}c" if r["meta"] else "MISSING"
    title = (r["title"] or "NO TITLE")
    if len(title) > 70:
        title = title[:67] + "..."
    h1 = r["h1_count"]
    print(f"{r['path']:<46} | {r['http']} | {title} ({r['title_len']}) | H1:{h1} | {meta_disp} | {schema} | {r['status']}")

print("\n--- si stats ---")
d = json.load(open("tmp/live_si.json", encoding="utf-8")) if __import__("os").path.exists("tmp/live_si.json") else None
if d is None:
    import requests
    d = requests.get("https://5cd66aa1.knox-demand.pages.dev/search-index.json", timeout=30).json()
pages = d["pages"]
print("entries:", len(pages), "unique slugs:", len({p["slug"] for p in pages}))
print("empty title:", sum(1 for p in pages if not p.get("title")))
print("empty description:", sum(1 for p in pages if not p.get("description")))
print("empty keywords:", sum(1 for p in pages if not p.get("keywords")))
print("sample:", json.dumps(pages[1], ensure_ascii=False)[:500])
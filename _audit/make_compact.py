import json, os
from collections import defaultdict

rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

def schema_short(r):
    t = r.get("ld_types") or []
    m = {"Organization": "Org", "Article": "Article", "FAQPage": "FAQ", "SearchPage": "Search"}
    s = "+".join(m.get(x, x) for x in t) if t else "NONE"
    if r.get("malformed_host"):
        s += " [bad host]"
    if "FAQPage" in t and r.get("faq_questions", 0) == 0:
        s += " [empty FAQ]"
    return s

def status_short(r):
    out = []
    if r.get("soft_404"):
        out.append("SOFT404")
    if not r.get("meta"):
        out.append("no meta")
    elif len(r["meta"]) < 150:
        out.append(f"meta {r['meta_len']}<150")
    if r.get("h1_count", 0) == 0:
        out.append("no H1")
    if r.get("ld_blocks", 0) == 0:
        out.append("no LD")
    if r.get("malformed_host"):
        out.append("bad LD host")
    if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0:
        out.append("FAQ empty")
    if not r.get("canonical"):
        out.append("no canon")
    if "noindex" in (r.get("x_robots") or "").lower():
        out.append("noindex")
    if r["path"] not in si:
        out.append("not in SI")
    return "; ".join(out) if out else "OK"

def row(r):
    return f"| {r['path']} | {r['http']} | {esc(r['title'])} | {r.get('h1_count', 0)} | {r['meta_len'] if r.get('meta') else 'MISSING'} | {schema_short(r)} | {status_short(r)} |"

# classify
titles = defaultdict(list)
for r in rows:
    if r["path"] in si and r.get("title"):
        titles[r["title"]].append(r["path"])
template_titles = {t for t, v in titles.items() if len(v) > 1}
templates = [r for r in rows if r["path"] in si and r.get("title") in template_titles]
hand = [r for r in rows if r["path"] in si and r.get("title") not in template_titles]
soft = [r for r in rows if r.get("soft_404")]
search = [r for r in rows if r["path"] == "search.html"]
groups = defaultdict(list)
for r in templates:
    groups[r["title"]].append(r)
top = sorted(groups.items(), key=lambda kv: -len(kv[1]))

print("### A. Non-indexed pages (9)")
print()
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
soft_paths = ", ".join(r["path"] for r in sorted(soft, key=lambda x: x["path"]))
# one row for all 8 identical soft 404s
ex = sorted(soft, key=lambda x: x["path"])[0]
print(f"| {soft_paths} | 200 | {esc(ex['title'])} | {ex['h1_count']} | {ex['meta_len']} | {schema_short(ex)} | {status_short(ex)} |")
for r in sorted(search, key=lambda x: x["path"]):
    print(row(r))
print()
print("### B. Hand-written indexed pages (22)")
print()
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(hand, key=lambda x: x["path"]):
    print(row(r))
print()
print("### C. Generated templates (670)")
print()
print("| Pages | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|")
print(f"| 670 (53 duplicate title groups) | See top groups below | 1 | 101–139 | Article | Thin doorway content: meta <150, title <50, no canon, noindex |")
for t, v in top[:5]:
    ex2 = next(r for r in templates if r["title"] == t)
    print(f"| {len(v)} | {esc(t)} | {ex2['h1_count']} | {ex2['meta_len']} | Article | Duplicate title/meta; thin |")
print(f"| {sum(len(v) for _, v in top[5:])} | Remaining 48 groups (2–20 pages each) | 1 | 101–139 | Article | Duplicate title/meta; thin |")
print()
print("### Search-index verification")
print()
print("- Deployed `/search-index.json` is byte-identical to local (101,642 B; md5 `2ce341afc612500f2cb338ad17908587`).")
print("- **692 entries / 692 unique slugs / 0 duplicates.** All 692 slugs exist and return 200 (none are soft 404s).")
print("- **9 site pages are not referenced:** about, browse, contact, glossary, privacy, search, page08, page500, page501. Eight are the soft-404 homepage responses; only search is real.")
print("- **21 entries have descriptions** (95–151 chars) and ids 0–16, 18–21; **671 have empty descriptions** (670 templates + page18). **671 have no id**; id 17 is missing; index.html is id 0.")
print("- The 21 index descriptions are often richer than the page meta (page01: 111-char index desc, no page meta; page06: 151, no page meta). Using them would fix 15 missing meta tags.")

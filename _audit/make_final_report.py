import json, os
from collections import defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

def meta_cell(r):
    if not r.get("meta"):
        return "MISSING"
    return f"{r['meta_len']}"

def schema_cell(r):
    t = r.get("ld_types") or []
    s = "+".join(t) if t else "NONE"
    if r.get("ld_invalid"):
        s += " [INVALID JSON]"
    if r.get("malformed_host"):
        s += " [BAD HOST]"
    if "FAQPage" in t and r.get("faq_questions", 0) == 0:
        s += " [EMPTY FAQ]"
    if "Article" in t and not any(r.get("article_fields") or []):
        s += " [ARTICLE NO FIELDS]"
    return s

def status_cell(r):
    out = []
    if r.get("soft_404"):
        out.append("SOFT 404 (homepage body)")
    if not r.get("meta"):
        out.append("no meta")
    elif len(r["meta"]) < 150:
        out.append(f"meta {r['meta_len']}<150")
    if r.get("h1_count", 0) == 0:
        out.append("no H1")
    if r.get("h1_count", 0) > 1:
        out.append("multi H1")
    if r.get("ld_blocks", 0) == 0:
        out.append("no JSON-LD")
    if r.get("ld_invalid", 0) > 0:
        out.append("invalid JSON-LD")
    if r.get("malformed_host"):
        out.append("malformed JSON-LD host")
    if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0:
        out.append("FAQPage empty")
    if not r.get("canonical"):
        out.append("no canonical")
    if "noindex" in (r.get("x_robots") or "").lower():
        out.append("noindex")
    if r["path"] not in si:
        out.append("not in search-index")
    if r["path"] in si and r.get("title_differs"):
        out.append("title != index")
    return "; ".join(out) if out else "OK"

def row(r):
    return f"| {r['path']} | {r['http']} | {esc(r['title'])} | {r.get('h1_count', 0)}: {esc(r.get('h1'))[:90]} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |"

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

# top template groups
groups = defaultdict(list)
for r in templates:
    groups[r["title"]].append(r)
top = sorted(groups.items(), key=lambda kv: -len(kv[1]))

lines = []
lines.append(f"# Knox Demand SEO audit — 5cd66aa1")
lines.append("")
lines.append(f"**URL:** {BASE}  ")
lines.append("**Run:** 2026-12-06 19:45 ET  ")
lines.append("**Scope:** 701 URLs = 692 search-index slugs + 9 core pages not in the index (about, browse, contact, glossary, privacy, search, page08, page500, page501).")
lines.append("**Method:** live HTTP fetch with a browser UA; parsed title, meta description, H1 count/text, every JSON-LD block (types, validity, malformed host, FAQ questions, Article fields), canonical, X-Robots-Tag, body size/md5, and soft-404 detection by body hash vs the homepage.")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append(f"| URLs audited | 701 |")
lines.append(f"| HTTP 200 | 701 / 701 |")
lines.append(f"| Soft 404 (200 + homepage body) | **8** |")
lines.append(f"| `X-Robots-Tag: noindex` | **701 / 701** |")
lines.append(f"| Canonical present | **0 / 701** |")
lines.append(f"| Meta description present | **686 / 701** (15 missing) |")
lines.append(f"| Meta 150–160 chars | **3** (683 are <150) |")
lines.append(f"| Title 50–60 chars | **3** (697 are <50; 1 is 61) |")
lines.append(f"| Exactly one H1 | **700 / 701** (search has none) |")
lines.append(f"| Multiple H1s | 0 |")
lines.append(f"| JSON-LD blocks present | **701 / 701** |")
lines.append(f"| Invalid JSON-LD | 0 |")
lines.append(f"| Malformed JSON-LD host (`https://https://...`) | **26** |")
lines.append(f"| FAQPage pages | 17 |")
lines.append(f"| FAQPage with zero questions | **12** |")
lines.append(f"| Article pages | 683 |")
lines.append(f"| BreadcrumbList pages | 0 |")
lines.append(f"| Pages under 4,000 bytes | **670 / 701** (the templates; median 3,224) |")
lines.append(f"| Duplicate title groups | **54 groups / 679 pages** (53 template groups + the 9 pages sharing the homepage title: index.html + 8 soft-404s) |")
lines.append(f"| Indexed pages | 692 entries / 692 unique slugs |")
lines.append(f"| Site pages not in search index | **9** (8 soft-404s + search) |")
lines.append(f"| Search-index entries with empty description | **671 / 692** |")
lines.append(f"| Search-index entries without id | **671 / 692** (id 17 missing; index.html is id 0) |")
lines.append("")
lines.append("## Pages with page-level issues")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(soft, key=lambda x: x["path"]):
    lines.append(row(r))
for r in sorted(hand, key=lambda x: x["path"]):
    lines.append(row(r))
for r in search:
    lines.append(row(r))
lines.append(f"| **670 generated template pages** (53 duplicate title groups) | 200 | See group table below | 1 | 101–139 (all <150) | Article | Thin doorway content: meta <150, title <50, H1 = title, no canonical, noindex; 0 internal links |")
lines.append("")
lines.append("### Template groups (top 10; remaining groups cover the rest)")
lines.append("")
lines.append("| Pages | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|")
for t, v in top[:10]:
    ex = next(r for r in templates if r["title"] == t)
    lines.append(f"| {len(v)} | {esc(t)} | {ex['h1_count']} | {ex['meta_len']} | Article | Duplicate title/meta; thin |")
remaining_pages = sum(len(v) for _, v in top[10:])
lines.append(f"| {remaining_pages} | Remaining {len(groups) - 10} groups (titles vary 2–20 pages each) | 1 | 101–139 | Article | Duplicate title/meta; thin |")
lines.append("")
lines.append("## Search-index verification")
lines.append("")
lines.append("- Deployed `/search-index.json` is **byte-identical** to the local file (101,642 bytes; md5 `2ce341afc612500f2cb338ad17908587`).")
lines.append("- **692 entries, 692 unique slugs, 0 duplicates.** All 692 slugs exist on the site and return 200 (none are soft 404s).")
lines.append("- **9 site pages are not referenced:** `about.html`, `browse.html`, `contact.html`, `glossary.html`, `privacy.html`, `search.html`, `page08-electrical.html`, `page500-story-home-journey.html`, `page501-story-home-fixes-planting.html`. Of these, 8 are soft-404 homepage responses; only `search.html` is a real page.")
lines.append("- **21 entries have descriptions** (95–151 chars) and ids 0–16, 18–21; **671 have empty descriptions** (the 670 templates + page18).")
lines.append("- **671 entries have no `id`**; id 17 is missing; `index.html` is id 0 (so 21 ids total, not 22).")
lines.append("- The 21 indexed descriptions are often richer than the page meta: page01 has an 111-char index description but **no page meta**; page06 has 151 but no page meta. Adding those to the pages would fix 15 missing meta tags.")
lines.append("")
lines.append("## Deployment / crawlability blockers")
lines.append("")
lines.append("1. **`5cd66aa1` is a stale preview, not the live site.** It serves the old 7,188-byte homepage and 6,142-byte page01; the working tree has 14,091/11,899 bytes, and the production apex `knox-demand.pages.dev` serves 14,088/9,718. The deployed search-index was updated (101,642 B) but the HTML was not.")
lines.append("2. **Catch-all returns the homepage for every missing path.** `/robots.txt`, `/sitemap.xml`, `/style.css`, and `/nonexistent-page-xyz.html` all return the 7,188-byte homepage as `text/html` with 200. There is no sitemap, no robots.txt, and no real 404. The 8 “soft 404s” are core pages that exist locally (6.3–13.2 KB) but are absent from this deployment.")
lines.append("3. **Every response is `X-Robots-Tag: noindex`** and none has a canonical. The mass pages also hardcode an old deploy host (`5c8052c7`) in CSS/link URLs, so those assets are dead too.")
lines.append("4. **0 pages have BreadcrumbList**, and 26 have malformed JSON-LD hosts (`https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/`).")
lines.append("5. **670 pages are thin duplicates** (~3.2 KB median, 101–139-char meta, <50-char titles, 53 shared titles). They add crawl budget and index bloat without unique value.")
lines.append("")
lines.append("## Files")
lines.append("")
lines.append("- `_audit/final_20261206_1945.json` — all 701 rows with parsed fields.")
lines.append("- `_audit/final_analysis.txt`, `_audit/report_data.txt` — analysis output.")
lines.append("")
open("_audit/SEO_AUDIT_2026-12-06_1945_5cd66aa1.md", "w", encoding="utf-8").write("\n".join(lines))
print("written", len("\n".join(lines)), "chars")
print("rows", len(rows), "templates", len(templates), "hand", len(hand), "soft", len(soft), "search", len(search))
print("groups", len(groups), "top10 cover", sum(len(v) for _, v in top[:10]), "remaining", sum(len(v) for _, v in top[10:]))

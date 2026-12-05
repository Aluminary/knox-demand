import csv, json, re
from collections import Counter

PREVIEW = "https://5cd66aa1.knox-demand.pages.dev"
PROD = "https://knox-demand.pages.dev"

def load(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

def row(r, dup_titles):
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
    if r["title"] in dup_titles:
        notes.append("dup title")
    if r["canonical"] and "3cae537a" in r["canonical"]:
        notes.append("canonical old host")
    status = "FAIL" if any(n in ("no meta", "no title", "no H1", "no schema", "invalid JSON-LD", "HTTP 404", "HTTP 500") for n in notes) else ("WARN" if notes else "OK")
    meta = "MISSING" if not r["meta"] else f"Yes ({len(r['meta'])})"
    schema = r["ld_types"] if r["ld_types"] else "MISSING"
    return f"| {esc(r['slug'])} | {r['status'] or 'ERR'} | {esc(r['title'])} | {esc(r['h1'])} | {meta} | {esc(schema)} | {status} |"

def write_table(rows, path, dup_titles):
    with open(path, "w", encoding="utf-8") as f:
        f.write("| Page | HTTP | Title | H1 | Meta | Schema | Status |\n")
        f.write("|---|---|---|---|---|---|---|\n")
        for r in rows:
            f.write(row(r, dup_titles) + "\n")

prev = load("audit_tmp/audit_live.csv")
prod = load("audit_tmp/audit_prod.csv")

prev_titles = Counter(r["title"] for r in prev if r["title"])
prod_titles = Counter(r["title"] for r in prod if r["title"])
prev_dups = {t for t, c in prev_titles.items() if c > 1}
prod_dups = {t for t, c in prod_titles.items() if c > 1}

out = []
out.append("# Knox Demand — SEO Audit\n")
out.append(f"Date: 2026-12-05  \nAudited URL: {PREVIEW}  \nProduction: {PROD}\n")
out.append("## Verdict\n")
out.append("**5cd66aa1 is a stale/preview deployment, not the indexable production site.** All 692 indexed pages return 200, but every response carries `X-Robots-Tag: noindex`. `/sitemap.xml`, `/robots.txt` and every unknown URL return the homepage HTML with 200 — soft 404s. Production has no noindex header, but it serves 167 bare placeholder pages, canonicals to an old deploy (3cae537a), and has one page with no schema.\n")
out.append("## 5cd66aa1 — summary\n")
out.append("| Check | Result |")
out.append("|---|---|")
out.append(f"| Pages crawled | {len(prev)} |")
out.append(f"| HTTP 200 | {sum(1 for r in prev if r['status'] == '200')}/692 |")
out.append(f"| `X-Robots-Tag: noindex` | {sum(1 for r in prev if r['x_robots'] == 'noindex')}/692 |")
out.append(f"| Meta robots `index, follow` | {sum(1 for r in prev if r['meta_robots'] == 'index, follow')}/692 |")
out.append(f"| Missing meta robots | {sum(1 for r in prev if not r['meta_robots'])}/692 |")
out.append(f"| Missing title | {sum(1 for r in prev if not r['title'])}/692 |")
out.append(f"| Missing meta description | {sum(1 for r in prev if not r['meta'])}/692 |")
out.append(f"| Missing H1 | {sum(1 for r in prev if not r['h1'])}/692 |")
out.append(f"| Missing/invalid JSON-LD | {sum(1 for r in prev if int(r['ld_blocks']) == 0 or int(r['ld_valid']) == 0)}/692 |")
out.append(f"| Missing canonical | {sum(1 for r in prev if not r['canonical'])}/692 |")
out.append(f"| Titles >60 chars | {sum(1 for r in prev if len(r['title']) > 60)}/692 |")
out.append(f"| Duplicate title groups / pages | {sum(1 for c in prev_titles.values() if c > 1)} groups / {sum(c for c in prev_titles.values() if c > 1)} pages |")
out.append(f"| JSON-LD types | Article {sum(1 for r in prev if 'Article' in r['ld_types'])}, FAQPage {sum(1 for r in prev if 'FAQPage' in r['ld_types'])}, Organization {sum(1 for r in prev if 'Organization' in r['ld_types'])} |")
out.append("")
out.append("### Full page table (5cd66aa1)\n")
write_table(prev, "audit_tmp/table_preview.md", prev_dups)
out.append("Full table written to `audit_tmp/table_preview.md`.\n")

out.append("## Exceptions — 5cd66aa1\n")
out.append("### Missing meta description (15)\n")
for r in prev:
    if not r["meta"]:
        out.append(f"- `{r['slug']}` — {r['title']}")
out.append("\n### Missing meta robots (18)\n")
for r in prev:
    if not r["meta_robots"]:
        out.append(f"- `{r['slug']}` — {r['title']}")
out.append("\n### Duplicate title groups (53 groups, 670 pages)\n")
for t, c in prev_titles.most_common():
    if c > 1:
        out.append(f"- {c}x — {t}")
out.append("\n### Infrastructure\n")
out.append("- `/sitemap.xml` → HTTP 200, `text/html`, 7,188 bytes (homepage HTML, not XML).")
out.append("- `/robots.txt` → HTTP 200, `text/html`, 7,188 bytes (homepage HTML, not robots.txt).")
out.append("- Unknown path (e.g. `/this-page-does-not-exist-123`) → HTTP 200, homepage HTML (soft 404).")
out.append("- `.html` URLs 308 redirect to extensionless URLs (final 200).")
out.append("- No page has a canonical tag.\n")

out.append("## Production — knox-demand.pages.dev\n")
out.append("| Check | Result |")
out.append("|---|---|")
out.append(f"| Pages crawled | {len(prod)} |")
out.append(f"| HTTP 200 | {sum(1 for r in prod if r['status'] == '200')}/692 |")
out.append(f"| `X-Robots-Tag: noindex` | {sum(1 for r in prod if r['x_robots'] == 'noindex')}/692 |")
out.append(f"| Missing meta description | {sum(1 for r in prod if not r['meta'])}/692 |")
out.append(f"| Missing H1 | {sum(1 for r in prod if not r['h1'])}/692 |")
out.append(f"| Missing schema | {sum(1 for r in prod if int(r['ld_blocks']) == 0)}/692 |")
out.append(f"| Canonical old host (3cae537a) | {sum(1 for r in prod if '3cae537a' in r['canonical'])}/692 |")
out.append(f"| Placeholder titles (`NN topic`) | {sum(1 for r in prod if re.match(r'^\d{1,2}\s', r['title']))}/692 |")
out.append(f"| Titles >60 chars | {sum(1 for r in prod if len(r['title']) > 60)}/692 |")
out.append(f"| Duplicate title groups / pages | {sum(1 for c in prod_titles.values() if c > 1)} groups / {sum(c for c in prod_titles.values() if c > 1)} pages |")
out.append("")
out.append("### Production exceptions\n")
out.append("- 167 pages have placeholder titles such as `07 toilet | Knox Demand`, `11 lawn | Knox Demand`, `16 pipe | Knox Demand`.")
out.append("- 690/692 canonicals point to `https://3cae537a.knox-demand.pages.dev/...` (old deploy); 1 points to production; 1 has none.")
out.append("- `page12-pests.html` has no JSON-LD.")
out.append("- 30 titles exceed 60 characters; 12 pages omit `<meta name=\"robots\">`.")
out.append("- Sitemap: 695 URLs, all on `3cae537a.knox-demand.pages.dev`; includes `page500-...html.html` and `page501-...html.html` plus `search.html`.")
out.append("- `robots.txt` is valid text but its Sitemap/Image lines point to the old `3cae537a` host.\n")

out.append("## Search index vs sitemap\n")
out.append("- `search-index.json`: 692 entries, 692 unique slugs.")
out.append("- Production sitemap: 695 URLs; all 692 search-index paths are present, plus `search`, `page500-story-home-journey.html`, `page501-story-home-fixes-planting.html`.")
out.append("- Content folder: 705 HTML files; 13 are not in the search index (about, browse, glossary, search, test/live copies, and two double-`.html` files).")
out.append("- No search-index slug is missing from the live 692-page set; all 692 return 200.\n")

open("audit_tmp/seo_audit_2026-12-05.md", "w", encoding="utf-8").write("\n".join(out))
print("wrote audit_tmp/seo_audit_2026-12-05.md")
print("preview rows:", len(prev), "prod rows:", len(prod))
print("preview dups:", len(prev_dups), "prod dups:", len(prod_dups))
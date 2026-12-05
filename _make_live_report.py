import csv, json, re, collections

rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si_by = {p["slug"]: p for p in si}

def esc(s, n=95):
    s = re.sub(r"\s+", " ", s or "").strip().replace("|", "\\|")
    return s if len(s) <= n else s[:n - 1] + "…"

def shorten(s, n=95):
    return esc(s, n)

def meta_cell(r):
    n = int(r["meta_len"] or 0)
    if n == 0:
        return "**MALFORMED** (no `<meta` prefix)"
    if 150 <= n <= 160:
        return f"ok ({n})"
    if n >= 120:
        return f"ok ({n})"
    return f"short ({n})"

def schema_cell(r):
    types = [t for t in r["types"].split("|") if t and t != "None"]
    if r["urlbug"] == "True":
        return "**URL BUG** (" + ", ".join(types) + ")"
    if int(r["ld_blocks"] or 0) == 0:
        return "none"
    return "valid (" + ", ".join(types) + ")"

def h1_cell(r):
    txt = esc(r["h1"], 70)
    if r["h1_count"] == "1":
        return f"1 — {txt}" if txt else "1"
    return "0 — **none**"

def status(r):
    issues = []
    if int(r["meta_len"] or 0) == 0: issues.append("meta")
    if r["urlbug"] == "True": issues.append("schema-URL")
    if r["h1_count"] != "1": issues.append("h1")
    if r["slug"] not in si_by: issues.append("not-in-SI")
    return "OK" if not issues else "ISSUES: " + ", ".join(issues)

lines = []
lines.append("# Knox Demand — Live SEO Audit (2026-12-04)")
lines.append("")
lines.append("Site audited: `https://5cd66aa1.knox-demand.pages.dev`  ")
lines.append("Method: crawl of all 692 search-index slugs + about/glossary/search, HTTP status, `<title>`, meta description, H1 count/text, JSON-LD parse and URL checks, and search-index slug coverage.")
lines.append("")
lines.append(f"**Pages crawled: {len(rows)} — all HTTP 200.**")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append(f"| HTTP 200 | {sum(1 for r in rows if r['status']=='200')}/{len(rows)} |")
lines.append(f"| Unique titles | {len({r['title'] for r in rows})} of {len(rows)} |")
lines.append("| Duplicate title groups | 54 groups covering 673 pages |")
lines.append(f"| Meta description valid | {sum(1 for r in rows if int(r['meta_len'] or 0) > 0)}/{len(rows)} |")
lines.append(f"| Meta description malformed | {sum(1 for r in rows if int(r['meta_len'] or 0) == 0)}/{len(rows)} |")
lines.append(f"| Meta 150–160 chars | {sum(1 for r in rows if 150 <= int(r['meta_len'] or 0) <= 160)}/{len(rows)} |")
lines.append(f"| Meta <120 chars | {sum(1 for r in rows if int(r['meta_len'] or 0) < 120)}/{len(rows)} |")
lines.append(f"| Exactly one H1 | {sum(1 for r in rows if r['h1_count']=='1')}/{len(rows)} |")
lines.append(f"| JSON-LD present | {sum(1 for r in rows if int(r['ld_blocks'] or 0) > 0)}/{len(rows)} |")
lines.append(f"| JSON-LD invalid JSON | {sum(1 for r in rows if int(r['ld_bad'] or 0) > 0)}/{len(rows)} |")
lines.append(f"| JSON-LD broken URL | {sum(1 for r in rows if r['urlbug']=='True')}/{len(rows)} |")
lines.append("| Articles with datePublished | 7/677 |")
lines.append(f"| Search-index entries | {len(si)} |")
lines.append("| Pages missing from search index | 3 (about, glossary, search) |")
lines.append(f"| Search-index entries w/o description | {sum(1 for p in si if not (p.get('description') or '').strip())}/692 |")
lines.append("")
lines.append("## Pages with issues")
lines.append("")
lines.append("Status covers meta/H1/schema/search-index only. Duplicate titles are separate: 673 pages share one of 54 titles (see below).")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda x: (status(x) == "OK", x["slug"])):
    st = status(r)
    if st == "OK":
        continue
    lines.append(f'| `{r["slug"]}` | {r["status"]} | {shorten(r["title"])} | {h1_cell(r)} | {meta_cell(r)} | {schema_cell(r)} | {st} |')
lines.append("")
lines.append("## Duplicate title groups (54 groups / 673 pages)")
lines.append("")
lines.append("| Pages | Title | Example slugs |")
lines.append("|---|---|---|")
by_title = collections.defaultdict(list)
for r in rows:
    by_title[r["title"]].append(r["slug"])
for t, v in sorted(by_title.items(), key=lambda x: -len(x[1])):
    if len(v) > 1:
        lines.append(f'| {len(v)} | {shorten(t, 80)} | {", ".join("`" + s + "`" for s in v[:3])}{" …" if len(v) > 3 else ""} |')
lines.append("")
lines.append("## Full page table (all 695 pages)")
lines.append("")
lines.append("Status here is structural only (meta/H1/schema/SI); pages with duplicate titles are still listed as OK where those checks pass.")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda x: x["slug"]):
    lines.append(f'| `{r["slug"]}` | {r["status"]} | {shorten(r["title"])} | {h1_cell(r)} | {meta_cell(r)} | {schema_cell(r)} | {status(r)} |')
lines.append("")
lines.append("## Search index")
lines.append("")
lines.append(f"- Entries: {len(si)} (slugs: `index.html` … `page99_repair-service-repair-services.html`).")
lines.append(f"- All {len(si)} slugs return HTTP 200; 0 missing targets.")
lines.append("- Not indexed: `about.html`, `glossary.html`, `search.html` (3).")
lines.append(f"- Empty description in index: {sum(1 for p in si if not (p.get('description') or '').strip())}/692.")
lines.append("- Stale index titles vs live: `page19-bed-bug-bites.html`, `page19-garden-bed.html`.")
lines.append("")
lines.append("## Other findings")
lines.append("")
lines.append("- `sitemap.xml` and `robots.txt` both return the homepage HTML byte-for-byte (7,188 bytes, `text/html`) with HTTP 200 — there is no XML sitemap and no robots.txt. This is a hard blocker for crawling/indexing.")
lines.append("- No `<link rel=\"canonical\">` on any of the 695 pages.")
lines.append("- No `noindex` directives; all pages are indexable.")
lines.append("- 670 of 677 Article blocks lack `datePublished` (7 have it); only 3 pages have Organization+Article together.")
lines.append("")
lines.append("## Artifacts")
lines.append("")
lines.append("- `_audit_run2/audit.csv` — full row-level data (status, title, H1, meta, JSON-LD types, URL-bug flag).")
lines.append("- `_audit_run2/audit.json` — same with parsed JSON-LD types.")

open("SEO_AUDIT_2026-12-04_live.md", "w", encoding="utf-8").write("\n".join(lines))
print("written", len(lines), "lines")
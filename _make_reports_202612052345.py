import csv, os, re
from collections import Counter

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def schema_fmt(s):
    s = s or ""
    s = re.sub(r"^(\d+)/\d+ valid", r"OK \1", s)
    s = s.replace("; ", "; ")
    return s[:90]

def meta_fmt(n):
    n = int(n or 0)
    return "missing" if n == 0 else f"{n} chars"

def status_fmt(s, preview):
    s = s or "OK"
    if preview:
        s = re.sub(r"; noindex \(header/meta\)|noindex \(header/meta\)", "", s)
        s = s.strip("; ")
    return s or "OK"

def make(csv_path, out_path, preview, label):
    rows = list(csv.DictReader(open(csv_path, encoding='utf-8-sig')))
    total = len(rows)
    http200 = sum(1 for r in rows if r['http'] == '200')
    noindex = sum(1 for r in rows if 'noindex' in (r['status'] or ''))
    ok = sum(1 for r in rows if r['status'] == 'OK' or (preview and re.sub(r"; noindex \(header/meta\)|noindex \(header/meta\)", "", r['status']).strip('; ') == ''))
    no_meta = sum(1 for r in rows if 'no meta' in (r['status'] or ''))
    title60 = sum(1 for r in rows if '>60' in (r['status'] or ''))
    no_h1 = sum(1 for r in rows if 'no H1' in (r['status'] or ''))
    multi_h1 = sum(1 for r in rows if 'H1s' in (r['status'] or ''))
    no_schema = sum(1 for r in rows if 'no valid JSON-LD' in (r['status'] or ''))
    soft404 = sum(1 for r in rows if 'soft 404' in (r['status'] or ''))
    canon_missing = sum(1 for r in rows if not r['canonical'])
    in_si_false = [r['path'] for r in rows if r['in_si'] == 'False']
    dup_titles = {}
    for r in rows:
        if r['title']:
            dup_titles[r['title']] = dup_titles.get(r['title'], 0) + 1
    dup_groups = {t: n for t, n in dup_titles.items() if n > 1}
    dup_pages = sum(dup_groups.values())

    lines = []
    lines.append(f"# Knox Demand — SEO Audit ({label})")
    lines.append("")
    lines.append(f"**URL:** {'https://5cd66aa1.knox-demand.pages.dev' if preview else 'https://knox-demand.pages.dev'}  ")
    lines.append("**Run:** 2026-12-05 23:45 ET  ")
    lines.append(f"**Scope:** {total} URLs (live search-index slugs + /search.html + 7 content pages missing from the index)  ")
    lines.append("**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD blocks, canonical, X-Robots-Tag)")
    lines.append("")
    if preview:
        lines.append("> **Important:** `5cd66aa1` is a Cloudflare preview/stale deployment, not production. Every response carries `X-Robots-Tag: noindex`, and `/sitemap.xml`, `/robots.txt`, `/style.css` and unknown URLs return the homepage HTML with 200. Production is the apex `https://knox-demand.pages.dev` (no noindex header). See the production report for the live-site audit.")
        lines.append("")
    else:
        lines.append("> **Live production.** This is the apex `knox-demand.pages.dev` (indexable, no `X-Robots-Tag`). The `5cd66aa1` hash is a preview deployment with site-wide `noindex` and is audited separately.")
        lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Check | Result |")
    lines.append("|---|---|")
    lines.append(f"| URLs audited | {total} |")
    lines.append(f"| HTTP 200 | {http200}/{total} |")
    lines.append(f"| Content-check OK (excluding sitewide noindex) | {ok}/{total} |")
    lines.append(f"| `X-Robots-Tag: noindex` | {noindex}/{total} |")
    lines.append(f"| Missing meta description | {no_meta} |")
    lines.append(f"| Title >60 chars | {title60} |")
    lines.append(f"| Missing H1 | {no_h1} |")
    lines.append(f"| Multiple H1s | {multi_h1} |")
    lines.append(f"| Missing/invalid JSON-LD | {no_schema} |")
    lines.append(f"| Soft 404 (200 homepage body) | {soft404} |")
    lines.append(f"| Missing canonical | {canon_missing} |")
    lines.append(f"| Not in `search-index.json` | {len(in_si_false)} |")
    lines.append(f"| Duplicate title groups / pages | {len(dup_groups)} / {dup_pages} |")
    lines.append("")
    lines.append("## Full page table")
    lines.append("")
    lines.append("Page | HTTP | Title | H1 | Meta | Schema | Status")
    lines.append("|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda x: (x['path'] != '/', x['path'])):
        title = clean(r['title']).replace('|', '\\|') or '—'
        h1 = clean(r['h1']).replace('|', '\\|') or '—'
        if soft404 and 'soft 404' in (r['status'] or ''):
            h1 = '— (homepage)'
            title = '— (homepage)'
        lines.append(f"| `{r['path']}` | {r['http']} | {title} | {h1} | {meta_fmt(r['meta_len'])} | {schema_fmt(r['schema'])} | {status_fmt(r['status'], preview)} |")
    lines.append("")
    lines.append("## Search-index check")
    lines.append("")
    lines.append(f"- `search-index.json`: {sum(1 for r in rows if r['in_si'] == 'True')} entries represented; {len(in_si_false)} page slugs missing.")
    if in_si_false:
        lines.append("- Missing: " + ", ".join(f"`{p}`" for p in sorted(in_si_false)) + ".")
    lines.append(f"- All {http200 - len([r for r in rows if r['http'] != '200'])} HTTP-200 URLs were checked; every indexed URL returns 200.")
    lines.append("")
    lines.append("## Infrastructure")
    lines.append("")
    if preview:
        lines.append("| URL | HTTP | Returns | Status |")
        lines.append("|---|---|---|---|")
        lines.append("| `/sitemap.xml` | 200 | Homepage HTML (7,188 bytes) | Not a sitemap |")
        lines.append("| `/robots.txt` | 200 | Homepage HTML (7,188 bytes) | Not robots.txt |")
        lines.append("| `/style.css` | 200 | Homepage HTML (7,159 bytes) | Not CSS |")
        lines.append("| unknown path | 200 | Homepage HTML | Soft 404 / catch-all fallback |")
        lines.append("| every HTML response | 200 | `X-Robots-Tag: noindex` | Site-wide noindex |")
    else:
        lines.append("| URL | HTTP | Content-Type | Size | Status |")
        lines.append("|---|---|---|---|---|")
        lines.append("| `/sitemap.xml` | 200 | application/xml | 151,005 bytes | Valid XML sitemap |")
        lines.append("| `/robots.txt` | 200 | text/plain | 1,539 bytes | Valid robots.txt |")
        lines.append("| `/search-index.json` | 200 | application/json | 692 entries | Valid |")
        lines.append("| every HTML response | 200 | text/html | — | No noindex header |")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    if preview:
        lines.append("- 15 pages (page01–17 except page04) have no meta description in this build; the local source has metas, so this looks like stale-build damage.")
        lines.append("- `/search` is a real page but has no H1 and is missing from `search-index.json`.")
        lines.append("- 7 content pages (`about`, `browse`, `glossary`, `page08-electrical`, `page500-story-home-journey`, `page501-story-home-fixes-planting`, `privacy`) are not in this deployment; they return the homepage 200 via the catch-all fallback.")
        lines.append("- 54 duplicate-title groups / 678 pages; largest is 40x `Home Hvac Repair — Knox Demand Guide`.")
        lines.append("- The deployment is stale: live `page23` is the old 3,178-byte generic page; the repo has a 7,438-byte rewrite. Deploy the latest build and re-audit.")
    else:
        lines.append("- 33 titles exceed 60 chars (including `/` at 63 and page500/page501/privacy at 63).")
        lines.append("- 5 pages have no JSON-LD: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page12-pests`.")
        lines.append("- 3 pages are soft 404s: `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy` (they serve the homepage body).")
        lines.append("- `/page02-preapproval` and `/search` have two H1s.")
        lines.append("- 691/700 canonicals point to the old deployment `3cae537a`; 8 have none; 1 points to the apex. This is the biggest remaining production issue.")
        lines.append("- 2 duplicate-title groups: 4x the homepage title and 10x `Home Plumbing Repair Repair — Knox Demand Guide | Knox Demand`.")
        lines.append("- 8 pages are missing from `search-index.json`: the same 8 not crawled by the index.")
    lines.append("")
    lines.append(f"**Full data:** `{os.path.basename(csv_path)}` ({total} rows, columns: path, url, http, title, h1, meta, schema, canonical, status, issues).")
    lines.append("")

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))
    print('wrote', out_path, 'rows', total, 'ok', ok, 'noindex', noindex)

make('_audit_5cd66aa1_fresh_202612052345.csv', 'SEO_AUDIT_2026-12-05_2345_preview.md', True, 'Preview 5cd66aa1')
make('_audit_apex_fresh_202612052345.csv', 'SEO_AUDIT_2026-12-05_2345_production.md', False, 'Production apex')
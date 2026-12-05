import json
from collections import Counter

rows=json.load(open("_cron_final.json", encoding="utf-8"))

def schema_label(r):
    t=r["types"]
    if t==["Organization","Article"]: return "Organization + Article"
    if t==["Article"]:
        return "Article (4 fields)" if r["af"]>=4 else "Article (2 fields)"
    if t==["FAQPage"]:
        return "FAQPage (2 Q&A)" if r["qa"]==2 else "FAQPage (empty)"
    if t==["SearchPage"]: return "SearchPage"
    return " + ".join(map(str,t))

def meta_label(r):
    if not r["meta"]: return "MISSING (broken <meta tag)"
    return f"OK ({r['meta_len']})"

def status(r):
    issues=[]
    if r["slug"]=="search.html": issues.append("NO_H1")
    if not r["meta"]: issues.append("NO_META")
    if r["urlbug"]: issues.append("JSON_URL_BUG")
    if r["slug"]=="search.html": issues.append("NOT_IN_INDEX")
    return "OK" if not issues else "; ".join(issues)

def clean(s, n):
    s=s.replace("|","\\|").replace("\n"," ")
    return s if len(s)<=n else s[:n-1]+"…"

out=[]
for r in rows:
    out.append(dict(slug=r["slug"], status=r["status"], title=r["title"], h1=r["h1"],
        h1text=r["h1text"], meta=r["meta"], meta_len=r["meta_len"], types=r["types"],
        qa=r["qa"], af=r["article_fields"], urlbug=r["urlbug"], can=r["can"]))

def table_line(r):
    return (f'| `{r["slug"]}` | {r["status"]} | {clean(r["title"],90)} | '
            f'{r["h1"]} — {clean(r["h1text"],60) if r["h1text"] else "—"} | '
            f'{meta_label(r)} | {schema_label(r)} | {status(r)} |')

lines=[]
lines.append("# Knox Demand — Live SEO Audit")
lines.append("")
lines.append("**URL:** https://5cd66aa1.knox-demand.pages.dev  ")
lines.append("**Date:** 2026-12-04  ")
lines.append("**Scope:** 693 live HTML pages (692 indexed + `search.html`), plus catch-all behavior and search-index coverage.")
lines.append("")
lines.append("## Verdict")
lines.append("")
lines.append("All 693 pages return HTTP 200 and every page has a title and (except `search.html`) exactly one H1. However, **the site is not indexable**: every response, including HTML, CSS, JSON, `sitemap.xml`, `robots.txt` and nonexistent URLs, returns `x-robots-tag: noindex`. There is also no valid XML sitemap or robots.txt (both return the homepage HTML), 15 pages have a broken meta-description tag, 18 pages have malformed double-host URLs inside JSON-LD, and none of the 693 has a canonical tag. The live build is also out of sync with the repo: 691/692 pages differ from the committed files, and the homepage is 7,188 bytes live vs 13,443 bytes in the repo.")
lines.append("")
lines.append("## Check summary")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append("| Pages audited | 693 (692 indexed + `search.html`) |")
lines.append("| HTTP 200 | 693/693 (100%) |")
lines.append("| Indexable (no `x-robots-tag: noindex`) | 0/693 |")
lines.append("| Title present | 693/693 |")
lines.append("| Exactly one H1 | 692/693 (`search.html` has 0) |")
lines.append("| Valid meta description | 678/693 (15 broken/missing) |")
lines.append("| Meta 150–160 chars | 3/693 (`page19`, `page20`, `page21`) |")
lines.append("| Meta <150 chars (including 15 missing) | 690/693 |")
lines.append("| Valid JSON-LD JSON | 693/693 (0 invalid blocks) |")
lines.append("| Root schema type | 674 Article, 17 FAQPage, 1 Organization+Article, 1 SearchPage |")
lines.append("| FAQPage with real Q&A | 5/17 (12 are empty) |")
lines.append("| Article with 4 key fields | 5/675 (670 have only 2) |")
lines.append("| Canonical tag | 0/693 |")
lines.append("| JSON-LD double-host URL bug | 18/693 |")
lines.append("| In `search-index.json` | 692/693 (`search.html` missing) |")
lines.append("")
lines.append("## Pages failing an on-page check (22 unique)")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in out:
    if status(r)!="OK":
        lines.append(table_line(r))
lines.append("")
lines.append("The other 671 pages pass the structural checks (200, title, one H1, valid meta, valid JSON-LD, no URL bug). They still carry the systemic issues above: 675 have meta descriptions of only 118–128 characters, 670 Article blocks have only two fields, and none has a canonical tag or indexable robots directive.")
lines.append("")
lines.append("## Search-index coverage")
lines.append("")
lines.append("| Scope | Pages | In index | Missing |")
lines.append("|---|---|---|---|")
lines.append("| Live indexed HTML | 692 | 692 | 0 |")
lines.append("| Live HTML total | 693 | 692 | 1 (`search.html`) |")
lines.append("| Root HTML files in repo | 1,171 | 692 | 479 (478 homepage fallbacks + `search.html`) |")
lines.append("| `content/` HTML (not deployed) | 704 | 0 | 704 |")
lines.append("")
lines.append("The 692 indexed slugs all return 200 and match the live deployment. `search.html` is a real page (200, SearchPage schema, no H1) but is absent from `search-index.json`. The other 478 root HTML paths (about/glossary/home, page08, page100+ stubs) are not real deployed pages: they return the 7,188-byte homepage with HTTP 200, so they are soft 404s and are not indexed. `sitemap.xml` and `robots.txt` are also the same 7,188-byte homepage HTML.")
lines.append("")
lines.append("## Critical platform issues")
lines.append("")
lines.append("1. **Site-wide `x-robots-tag: noindex`** — present on `/`, every article, `search.html`, `sitemap.xml`, `robots.txt`, `style.css`, and nonexistent URLs. This alone prevents indexing.")
lines.append("2. **No XML sitemap or robots.txt** — `/sitemap.xml` and `/robots.txt` return 7,188-byte `text/html` homepage content. Search engines cannot read either file.")
lines.append("3. **Catch-all returns homepage with 200** — `/nonexistent-page-xyz.html`, `/about.html`, `/style.css` and similar all return the homepage 200. There is no 404, so soft 404s and broken assets are invisible to status checks.")
lines.append("4. **Stale deployment** — live homepage 7,188 B vs repo 13,443 B; live page01 6,142 B vs repo 9,582 B; 691/692 pages differ from the repo. HEAD is `452da8a9` (2026-12-02), but the live build is older. The repo's `sitemap.xml` and `robots.txt` are also 7,188-byte homepage HTML, so a plain redeploy will not fix those.")
lines.append("5. **`.html` URLs 308-redirect to extensionless** — 692/692 indexed `.html` slugs redirect, while the search index and internal links use `.html`. Use one canonical form (ideally extensionless) and update the index/internal links.")
lines.append("")
lines.append("## Recommended fixes (priority order)")
lines.append("")
lines.append("1. Remove the edge `x-robots-tag: noindex` header (Cloudflare Pages dashboard/Transform Rules/Worker). Verify with `curl -I` that it is gone. Nothing else will rank while this is present.")
lines.append("2. Generate a real `sitemap.xml` (692–698 absolute URLs, one canonical form) and a real `robots.txt` pointing to it; deploy them as static files, not through the catch-all.")
lines.append("3. Fix the 10 remaining broken `<meta` tags locally (`page02, 05, 06, 07, 10, 11, 12, 14, 15, 16`); the other 5 (`page01, 03, 09, 13, 17`) are fixed in the repo but not deployed. Add canonical + `<meta name=\"robots\" content=\"index, follow\">` to every page.")
lines.append("4. Fix the 18 malformed double-host JSON-LD URLs by replacing the broken base-URL variable with the canonical origin (covers `index.html`, page06–21, and `search.html`).")
lines.append("5. Add `BreadcrumbList` sitewide; complete Article schema (670 pages have only 2 fields — add `datePublished`, `dateModified`, `author`, `image`); populate the 12 empty `FAQPage` blocks or remove the type.")
lines.append("6. Fix `search.html` (add an H1) and add it to the search index or noindex it deliberately. Return 404 (or 301) for the 478 orphan HTML paths instead of serving the homepage 200.")
lines.append("7. Redeploy HEAD, regenerate `search-index.json` from the current pages, re-run the noindex/sitemap checks, and re-audit.")
lines.append("")
lines.append("## Full 693-page table")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in out:
    lines.append(table_line(r))
lines.append("")

open("SEO_AUDIT_2026-12-04.md","w",encoding="utf-8").write("\n".join(lines))
print("wrote SEO_AUDIT_2026-12-04.md", len(lines), "lines")
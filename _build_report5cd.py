import csv, os
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))

def clean(s, n=None):
    s = (s or "").replace("|", "/").replace("\r", " ").replace("\n", " ").strip()
    while "  " in s:
        s = s.replace("  ", " ")
    if n and len(s) > n:
        s = s[: n - 1] + "…"
    return s

out = []
out.append("# SEO Audit — 5cd66aa1.knox-demand.pages.dev")
out.append("")
out.append("Generated 2026-12-05 12:18 EST. 694 URLs checked (692 indexed pages + /search.html + a / vs /index.html duplicate).")
out.append("")
out.append("## Summary")
out.append("")
out.append("| Check | Result |")
out.append("|---|---|")
out.append("| HTTP 200 (final URL) | 694 / 694 |")
out.append("| Direct HTTP 200 on .html URLs | 0 / 693 (all 308 → extensionless slug, which returns 200) |")
out.append("| Title present | 694 / 694 |")
out.append("| Unique titles | 76 / 694 (672 pages in 54 duplicate groups) |")
out.append("| Generic `Home <Category> Repair — Knox Demand Guide` titles | 670 / 694 |")
out.append("| Meta description present | 679 / 694 (15 missing) |")
out.append("| Exactly one H1 | 693 / 694 (search.html has none) |")
out.append("| JSON-LD blocks valid | 696 / 696 |")
out.append("| Pages with ≥1 valid JSON-LD block | 694 / 694 |")
out.append("| search-index.json slugs | 692 (all resolve 200) |")
out.append("| Pages missing from search-index.json | 1 (/search.html) |")
out.append("")
out.append("## Pages with issues (16)")
out.append("")
out.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
out.append("|---|---|---|---|---|---|---|")
for r in rows:
    if r["status"] == "OK":
        continue
    meta = "MISSING (og:description only)" if not r["meta"] else clean(r["meta"], 110)
    h1 = "none" if r["h1_count"] == "0" else clean(r["h1"], 70)
    out.append(f"| {r['path']} | {r['http']} | {clean(r['title'], 85)} | {h1} | {meta} | {clean(r['schema'], 60)} | {r['status']} |")
out.append("")
out.append("## Other findings")
out.append("")
out.append("- **Duplicate titles/H1s:** 670 pages use generic `Home <Category> Repair — Knox Demand Guide` titles/H1s. Only 76 unique titles across 694 pages; 54 duplicate groups cover 672 pages. Largest: 40 HVAC pages share `Home Hvac Repair — Knox Demand Guide`.")
out.append("- **Meta length:** 251 pages have descriptions <120 chars; 428 are 120–159; none >160. (Short metas are a CTR risk, not an error.)")
out.append("- **Soft 404s:** every unknown path returns the 7,188-byte homepage with HTTP 200. `/about.html`, `/browse.html`, `/glossary.html`, `/privacy.html`, `/terms.html`, `/sitemap.xml`, `/robots.txt` all return the homepage body — no real pages and no XML sitemap/robots.txt.")
out.append("- **Homepage:** 7,188-byte stub with only 5 working internal links (16 of 21 hrefs are `#`). Its JSON-LD URLs are malformed (`https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/`) and point to an older deploy (49ac77ed).")
out.append("- **Noindex:** all responses carry `X-Robots-Tag: noindex` (Cloudflare Pages preview default); confirm this is not set on production.")
out.append("- **Redirects:** 693/694 URLs 308 from `.html` to the extensionless slug. Final URLs are 200; the `.html` forms are not canonical.")
out.append("")
out.append("## Full page table")
out.append("")
out.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
out.append("|---|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda x: (x["status"] == "OK", x["path"])):
    meta = clean(r["meta"], 100) if r["meta"] else "MISSING"
    h1 = clean(r["h1"], 70) if r["h1_count"] != "0" else "none"
    out.append(f"| {r['path']} | {r['http']} | {clean(r['title'], 80)} | {h1} | {meta} | {clean(r['schema'], 55)} | {r['status']} |")
out.append("")
open("_seo_audit_5cd66aa1_20261205.md", "w", encoding="utf-8").write("\n".join(out))
print("wrote", len(out), "lines")
print("full table rows:", len(rows))

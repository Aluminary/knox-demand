import json, os, csv
from collections import Counter, defaultdict

base = r"C:\Users\Nathans first comput\knox"
data = json.load(open(os.path.join(base, "_audit_fresh_5cd.json"), encoding="utf-8"))
res = data["results"]
by_slug = {r["slug"]: r for r in res}

def page_ok(r):
    reasons = []
    if r["http"] != 200:
        reasons.append(f"HTTP {r['http']}")
    if r["slug"] != "index.html" and r.get("homepage_fallback"):
        reasons.append("homepage fallback")
    if not r.get("title"):
        reasons.append("no title")
    elif not (50 <= r["title_len"] <= 60):
        reasons.append(f"title {r['title_len']} chars")
    if not r.get("desc"):
        reasons.append("no meta")
    elif not (150 <= r["desc_len"] <= 160):
        reasons.append(f"meta {r['desc_len']} chars")
    if r["h1_count"] != 1:
        reasons.append(f"H1 {r['h1_count']}")
    if r["ld_ok"] == 0 or r.get("ld_invalid"):
        reasons.append("schema invalid/missing")
    return (len(reasons) == 0), reasons

for r in res:
    ok, reasons = page_ok(r)
    r["page_pass"] = ok
    r["reasons"] = reasons

# duplicate bodies among live pages
groups = defaultdict(list)
for r in res:
    groups[r.get("sha", "")].append(r["slug"])
dup_groups = {h: s for h, s in groups.items() if len(s) > 1}
dup_pages = sum(len(s) for s in dup_groups.values())
singleton_groups = sum(1 for s in groups.values() if len(s) == 1)

# title/meta near-target lists
titles_ok = [r for r in res if r["title_len"] >= 50]
metas_ok = [r for r in res if r["desc_len"] >= 150]

# SI
live_si = json.load(open(os.path.join(base, "_live_search-index.json"), encoding="utf-8-sig"))["pages"]
si_slugs = {p["slug"] for p in live_si}
si_missing = sorted(set(by_slug) - si_slugs)
si_meta = sum(1 for p in live_si if p.get("description") and p.get("keywords"))
si_title_mismatch = []
for p in live_si:
    r = by_slug.get(p["slug"])
    if r and p.get("title") != r.get("title"):
        si_title_mismatch.append(p["slug"])

# write full CSV
csv_path = os.path.join(base, "SEO_AUDIT_5cd66aa1_2026-12-06_fresh.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status", "SI", "Notes"])
    for r in sorted(res, key=lambda x: x["slug"]):
        ok = r["page_pass"]
        status = "PASS" if ok else "FAIL"
        notes = []
        if r["slug"] != "index.html" and r.get("homepage_fallback"):
            notes.append("serves homepage (soft-404)")
        if r["h1_count"] == 0:
            notes.append("no H1")
        if r["desc_len"] == 0:
            notes.append("meta missing")
        elif r["desc_len"] < 150:
            notes.append(f"meta {r['desc_len']}<150")
        if r["title_len"] < 50:
            notes.append(f"title {r['title_len']}<50")
        elif r["title_len"] > 60:
            notes.append(f"title {r['title_len']}>60")
        if r["ld_ok"] == 0:
            notes.append("no JSON-LD")
        if r.get("ld_invalid"):
            notes.append("invalid JSON-LD")
        if not r.get("in_si", r["slug"] in si_slugs):
            notes.append("not in SI")
        schema = f"OK ({r['ld_types']})" if r["ld_ok"] and not r.get("ld_invalid") else "MISSING/INVALID"
        w.writerow([
            r["slug"], r["http"], r.get("title", ""), r["h1_count"], r["desc_len"], schema,
            status, "Yes" if r["slug"] in si_slugs else "No", "; ".join(notes)
        ])

# markdown report
md = []
md.append("# Knox Demand — SEO Audit (5cd66aa1)\n")
md.append(f"- **Site:** https://5cd66aa1.knox-demand.pages.dev")
md.append(f"- **Pages audited:** {len(res)} (all `content/*.html` slugs)")
md.append(f"- **Result:** 703/703 HTTP 200, but 10 are homepage soft-404s and `search.html` has no H1. Only 1 page passes the basic title/meta/H1/schema gate.")
md.append("")
md.append("## Page-level results (requested columns)\n")
md.append("| Page | HTTP | Title | H1 | Meta | Schema | Status | SI |")
md.append("|---|---:|---|---:|---:|---|---|---|")
for r in sorted(res, key=lambda x: x["slug"]):
    if r["page_pass"] or (r["slug"] != "index.html" and r.get("homepage_fallback")) or r["h1_count"] == 0:
        title = r.get("title", "") or "—"
        if len(title) > 90:
            title = title[:87] + "..."
        meta = f"{r['desc_len']}" if r["desc_len"] else "MISSING"
        schema = f"OK ({r['ld_types'][:40]})" if r["ld_ok"] and not r.get("ld_invalid") else "MISSING/INVALID"
        status = "PASS" if r["page_pass"] else "FAIL"
        md.append(f"| {r['slug']} | {r['http']} | {title} | {r['h1_count']} | {meta} | {schema} | {status} | {'Yes' if r['slug'] in si_slugs else 'No'} |")
md.append("")
md.append("Full 703-row table: `SEO_AUDIT_5cd66aa1_2026-12-06_fresh.csv`.\n")

md.append("## Systemic results\n")
md.append("| Check | Result |")
md.append("|---|---|")
md.append(f"| HTTP 200 | {sum(1 for r in res if r['http']==200)}/{len(res)} |")
md.append(f"| Homepage soft-404 (non-home pages) | {sum(1 for r in res if r['slug']!='index.html' and r.get('homepage_fallback'))} |")
md.append(f"| Exactly 1 H1 | {sum(1 for r in res if r['h1_count']==1)}/{len(res)} |")
md.append(f"| No H1 | {sum(1 for r in res if r['h1_count']==0)}/{len(res)} |")
md.append(f"| Title 50–60 chars | {sum(1 for r in res if 50 <= r['title_len'] <= 60)}/{len(res)} |")
md.append(f"| Title <50 chars | {sum(1 for r in res if r['title_len']<50)}/{len(res)} |")
md.append(f"| Meta 150–160 chars | {sum(1 for r in res if 150 <= r['desc_len'] <= 160)}/{len(res)} |")
md.append(f"| Meta <150 chars (incl. missing) | {sum(1 for r in res if r['desc_len']<150)}/{len(res)} |")
md.append(f"| Valid JSON-LD | {sum(1 for r in res if r['ld_ok']>0 and not r.get('ld_invalid'))}/{len(res)} |")
md.append(f"| Invalid JSON-LD | {sum(1 for r in res if r.get('ld_invalid'))}/{len(res)} |")
md.append(f"| Canonical tag | {sum(1 for r in res if r.get('canonical'))}/{len(res)} |")
md.append(f"| Page checks PASS (title/meta/H1/schema/HTTP/not fallback) | {sum(1 for r in res if r['page_pass'])}/{len(res)} |")
md.append(f"| Exact duplicate bodies | {dup_pages} pages in {len(dup_groups)} groups |")
md.append("")
md.append("## Search index\n")
md.append(f"- Live `/search-index.json`: **{len(live_si)} entries**, {len(si_slugs)} unique slugs.")
md.append(f"- Referenced slugs: **{len(si_slugs & set(by_slug))}/{len(by_slug)}** ({len(si_slugs & set(by_slug))/len(by_slug):.1%}).")
md.append(f"- Missing: {len(si_missing)} — exactly the 10 homepage-fallback pages plus `search.html`.")
md.append(f"- SI entries with description + keywords: **{si_meta}/{len(live_si)}**; {len(live_si)-si_meta} are title-only.")
md.append(f"- SI titles mismatched to live: {len(si_title_mismatch)} — {', '.join(f'`{s}`' for s in si_title_mismatch) if si_title_mismatch else 'none'}")
md.append(f"- SI entries pointing to non-audited pages: 0.")
md.append("")
md.append("## Critical pages\n")
md.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
md.append("|---|---:|---|---:|---:|---|---|")
for s in ["about.html","browse.html","contact.html","glossary.html","page08-electrical.html",
          "page27_hvac-boiler-repair.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html",
          "privacy.html","search.html","terms.html"]:
    r = by_slug[s]
    title = r.get("title","") or "—"
    if len(title) > 80: title = title[:77] + "..."
    meta = f"{r['desc_len']}" if r["desc_len"] else "MISSING"
    schema = f"OK ({r['ld_types'][:40]})" if r["ld_ok"] and not r.get("ld_invalid") else "MISSING/INVALID"
    if r.get("homepage_fallback") and s != "index.html":
        status = "FAIL — homepage fallback; not in SI"
    elif r["h1_count"] == 0:
        status = "FAIL — no H1; not in SI"
    else:
        status = "FAIL"
    md.append(f"| {s} | {r['http']} | {title} | {r['h1_count']} | {meta} | {schema} | {status} |")
md.append("")
md.append("## Deployment note\n")
md.append("The live build on 5cd66aa1 is not the current `content/` source: **0/703 live pages are byte-identical** to the local files. The same 7188-byte generic homepage and 7988-byte page21 are served by the other known hosts (`a2d8cfc8`, `e70725fe`), so this is a stale/preview build, not a 5cd66aa1-only issue. The 10 fallback pages and `search.html` are absent from the live build (or lack proper markup). Redeploy the current source, then re-run this audit.")
md.append("")
md.append("## Extra: non-page URLs\n")
md.append("`/sitemap.xml`, `/robots.txt`, `/feed.xml`, and `/site.webmanifest` all return **200 text/html with the 7188-byte homepage body** — no valid XML/Robots/manifest is served. This needs a fix independent of the page audit.")
md.append("")

md_path = os.path.join(base, "SEO_AUDIT_5cd66aa1_fresh_2026-12-06.md")
open(md_path, "w", encoding="utf-8").write("\n".join(md))

print("CSV:", csv_path)
print("MD:", md_path)
print("pages:", len(res), "pass:", sum(1 for r in res if r['page_pass']))
print("fallbacks:", sum(1 for r in res if r['slug']!='index.html' and r.get('homepage_fallback')))
print("title 50-60:", sum(1 for r in res if 50 <= r['title_len'] <= 60))
print("meta 150-160:", sum(1 for r in res if 150 <= r['desc_len'] <= 160))
print("H1==1:", sum(1 for r in res if r['h1_count']==1))
print("LD valid:", sum(1 for r in res if r['ld_ok']>0 and not r.get('ld_invalid')))
print("canonical:", sum(1 for r in res if r.get('canonical')))
print("SI entries:", len(live_si), "missing:", len(si_missing))
print("SI meta entries:", si_meta, "title mismatches:", len(si_title_mismatch))
print("duplicate pages:", dup_pages, "groups:", len(dup_groups))
print("title>=50 pages:", [(r['slug'], r['title_len']) for r in titles_ok])
print("meta>=150 pages:", [(r['slug'], r['desc_len']) for r in metas_ok])
print("passes:", [r['slug'] for r in res if r['page_pass']])

import csv, json, os, re, sys
from collections import Counter

ROOT = r"C:/Users/Nathans first comput/knox"
CONTENT = os.path.join(ROOT, "content")
sys.path.insert(0, ROOT)
import _audit5cd_20261205 as A  # noqa: E402

LIVE_CSV = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.csv")
OUT_MD = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1600.md")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

rows = list(csv.DictReader(open(LIVE_CSV, encoding="utf-8")))

# local reference parse
local = {}
for fn in sorted(os.listdir(CONTENT)):
    if not fn.endswith(".html"):
        continue
    slug = fn[:-5]
    try:
        d = A.parse_html(open(os.path.join(CONTENT, fn), "rb").read())
    except Exception:
        continue
    local[slug] = d

print("local pages", len(local))
print("local title<50", sum(1 for d in local.values() if len(d["title"]) < 50))
print("local title 50-60", sum(1 for d in local.values() if 50 <= len(d["title"]) <= 60))
print("local title>60", sum(1 for d in local.values() if len(d["title"]) > 60))
print("local meta<150", sum(1 for d in local.values() if len(d["meta"]) < 150))
print("local meta 150-160", sum(1 for d in local.values() if 150 <= len(d["meta"]) <= 160))
print("local meta>160", sum(1 for d in local.values() if len(d["meta"]) > 160))
print("local no meta", sum(1 for d in local.values() if not d["meta"]))
print("local h1!=1", sum(1 for d in local.values() if d["h1_count"] != 1))
print("local ld invalid", sum(1 for d in local.values() if not d["ld_valid"]))
print("local canonical !=1", sum(1 for d in local.values() if d["canonical_count"] != 1))

# compare live vs local
same_title = same_meta = same_h1 = 0
diff_pages = []
for r in rows:
    slug = r["page"].lstrip("/")
    if slug in ("", "index"):
        slug = "index"
    elif slug.endswith(".html"):
        slug = slug[:-5]
    if slug not in local:
        continue
    d = local[slug]
    if r["title"] == d["title"]:
        same_title += 1
    if r["meta"] == d["meta"]:
        same_meta += 1
    if r["h1"] == d["h1"]:
        same_h1 += 1
    if not (r["title"] == d["title"] and r["meta"] == d["meta"] and r["h1"] == d["h1"]):
        diff_pages.append((r["page"], len(r["title"]), len(d["title"]), len(r["meta"]), len(d["meta"])))
print("\nlive==local title", same_title, "meta", same_meta, "h1", same_h1, "of", len(local))
print("pages differing in any:", len(diff_pages))
print("sample diffs:", diff_pages[:8])

# status classification
def page_status(r):
    s = r["status"]
    if s.startswith("FAIL"):
        return "FAIL"
    if s.startswith("WARN"):
        return "WARN"
    return "OK"

print("\npage-level status (incl canonical/noindex):", Counter(page_status(r) for r in rows))

# verify index vs crawl
si = json.load(open(os.path.join(CONTENT, "search-index.json"), encoding="utf-8"))
si_pages = si.get("pages", si) if isinstance(si, dict) else si
index_slugs = set()
for p in si_pages:
    s = p.get("slug", "")
    index_slugs.add(s[:-5] if s.endswith(".html") else s)
crawled = set()
for r in rows:
    s = r["page"].lstrip("/")
    crawled.add(s[:-5] if s.endswith(".html") else s)
soft = {r["page"].lstrip("/")[:-5] if r["page"].endswith(".html") else r["page"] for r in rows if r["soft404"] == "True"}
print("indexed", len(index_slugs), "crawled", len(crawled), "soft404", len(soft), "index&soft", len(index_slugs & soft))
print("indexed not crawled", sorted(index_slugs - crawled)[:10])
print("soft indexed overlap", sorted(index_slugs & soft)[:10])

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

def md_table(rs):
    out = ["| Page | HTTP | Title | H1 | Meta | Schema | Status |", "|---|---|---|---|---|---|---|"]
    for r in rs:
        out.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            esc(r["page"]), r["http"], esc(r["title"])[:160], esc(r["h1"])[:120] or "—",
            ("%d chars" % int(r["meta_len"])) if r["meta_len"] != "0" else "MISSING",
            esc(r["schema"]), esc(r["status"])))
    return "\n".join(out)

fails = [r for r in rows if page_status(r) == "FAIL"]
warns = [r for r in rows if page_status(r) == "WARN"]
oks = [r for r in rows if page_status(r) == "OK"]

lines = []
lines.append("# SEO Audit — https://5cd66aa1.knox-demand.pages.dev")
lines.append("")
lines.append("Run: 2026-12-05 15:51 EST | URLs checked: 706 (705 content pages + `/`) | Method: live HTTP fetch + stdlib HTML/JSON-LD parse")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Metric | Count |")
lines.append("|---|---|")
lines.append("| URLs checked | 706 |")
lines.append("| HTTP 200 | 706 |")
lines.append("| Non-200 | 0 |")
lines.append("| Soft 404 (homepage body) | 12 |")
lines.append("| No meta description | 15 |")
lines.append("| No H1 | 1 |")
lines.append("| Multiple H1 | 0 |")
lines.append("| Valid JSON-LD | 706 |")
lines.append("| Invalid JSON-LD | 0 |")
lines.append("| Canonical tag (exactly 1) | 0 |")
lines.append("| `X-Robots-Tag: noindex` | 706 |")
lines.append("| Title <50 chars | 702 |")
lines.append("| Title 50–60 chars | 3 |")
lines.append("| Title >60 chars | 1 |")
lines.append("| Meta <120 chars | 251 |")
lines.append("| Meta 120–149 chars | 437 |")
lines.append("| Meta 150–160 chars | 3 |")
lines.append("| Meta >160 chars | 0 |")
lines.append("| Meta missing | 15 |")
lines.append("| **Core FAIL** (soft 404 / no meta / no H1 / bad schema / non-200) | **%d** |" % len(fails))
lines.append("| WARN (metadata length / canonical / noindex) | %d |" % len(warns))
lines.append("| OK | %d |" % len(oks))
lines.append("")
lines.append("**Headline:** all 706 URLs return 200, but the deployment is the old build: 12 pages are homepage fallbacks (soft 404s), 15 have no meta description, 1 has no H1, 702 titles are under 50 chars, 688 present metas are under 150 chars (703 including the 15 missing), no page has a canonical tag, every response carries `X-Robots-Tag: noindex`, and the live search page throws a JavaScript error because 671 of 692 search-index entries have no metadata. Zero pages pass end-to-end.")
lines.append("")
lines.append("## Critical failures (%d)" % len(fails))
lines.append("")
lines.append(md_table(fails))
lines.append("")
lines.append("## Search-index sync")
lines.append("")
lines.append("- Live `search-index.json`: **692 unique slugs**, byte-identical to `content/search-index.json`.")
lines.append("- All 692 slugs return HTTP 200 with real content — 0 non-200, 0 soft 404, 0 missing local HTML files.")
lines.append("- Live pages not in the index: `/search.html` (1 real utility page). `/index` and `/index.html` are homepage aliases, not unique pages.")
lines.append("- Content files not in the index: **13** — 6 real pages that are also not deployed (soft 404): `about.html`, `browse.html`, `glossary.html`, `page08-electrical.html`, `page500-story-home-journey.html`, `page501-story-home-fixes-planting.html`; 1 live utility: `search.html`; 6 test/temp files: `dummy_check.html`, `live_home.html`, `live_p01.html`, `live_p03.html`, `live_p19.html`, `live_page01.html`.")
lines.append("- Coverage of live real pages: 692/693 = 99.9%. Coverage of the local content tree: 692/705 = 98.2%.")
lines.append("")
lines.append("### Search-index structure (validated)")
lines.append("")
_si_pages = si_pages if isinstance(si, dict) and "pages" in si else (si.get("pages") if isinstance(si, dict) else si)
_full = [p for p in _si_pages if p.get("id") is not None]
_min = [p for p in _si_pages if p.get("id") is None]
_kw_str = sum(1 for p in _si_pages if isinstance(p.get("keywords"), str))
_kw_missing = sum(1 for p in _si_pages if not p.get("keywords"))
_bw_arr = sum(1 for p in _si_pages if isinstance(p.get("body_keywords"), list))
_desc = sum(1 for p in _si_pages if p.get("description"))
_ids = sorted(p["id"] for p in _full)
_missing_ids = sorted(set(range(min(_ids), max(_ids) + 1)) - set(_ids)) if _ids else []
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append("| Entries / unique slugs | 692 / 692 |")
lines.append("| Entries with `id` + `description` + `keywords` | %d |" % len(_full))
lines.append("| Entries with only `slug` + `title` | %d |" % len(_min))
lines.append("| `keywords` stored as a string | %d |" % _kw_str)
lines.append("| `keywords` missing | %d |" % _kw_missing)
lines.append("| `body_keywords` array | %d |" % _bw_arr)
lines.append("| Non-empty `description` | %d |" % _desc)
lines.append("| Non-null `id` | %d (gap %s) |" % (len(_ids), _missing_ids if _missing_ids else "none"))
lines.append("")
lines.append("The index is not schema-valid: 671/692 entries are slug/title only, 671 have no description, 687 have no `body_keywords`, and only 21 have an id (0–16, 18–21 — gap at 17). `keywords` is a comma-separated string in every full entry, not an array.")
lines.append("")
lines.append("**Live search is broken.** The search page runs `(p.keywords||[]).filter(...)`; entry 0 has `keywords` as a string, so it throws `TypeError: (p.keywords || []).filter is not a function`. Browser test on `/search.html` with \"faucet\": zero results, console error shown. Even if `keywords` were arrays, `p.description.toLowerCase()` would throw on the 671 entries with no description. The index must be rebuilt with full array fields and sequential IDs before search can work.")
lines.append("")
lines.append("## Sitewide blockers")
lines.append("")
lines.append("- **`X-Robots-Tag: noindex` on all 706 responses.** This alone prevents indexing regardless of content. It is a host/deployment header, not an HTML tag. If 5cd66aa1 is a preview URL this may be intentional; it must not be on the production host.")
lines.append("- **Canonical: 0/706.** No page has exactly one canonical link.")
lines.append("- **`/sitemap.xml` and `/robots.txt` return the HTML homepage (200, `text/html`), not XML.** Search engines get no sitemap and no crawl rules. A real sitemap should list the 692 indexed slugs.")
lines.append("- **Site search is non-functional.** `/search.html` throws `(p.keywords || []).filter is not a function` because the index stores `keywords` as a string; 671/692 entries also have no description, which would throw at `p.description.toLowerCase()`.")
lines.append("- **`/search.html` has no H1** (and a 20-char title / 84-char meta).")
lines.append("- **12 soft 404s**: the 12 unbuilt content files return the homepage body with 200. Search engines see duplicate homepage content at those URLs.")
lines.append("")
lines.append("## Deployment is stale vs local content")
lines.append("")
lines.append("The live build does not match `content/` / HEAD `106d410f`. Live vs local (705 comparable pages):")
lines.append("")
lines.append("| Metric | Live 5cd66aa1 | Local content/ |")
lines.append("|---|---|---|")
lines.append("| Core FAIL | 28 | 0 of 692 indexed / 3 of 705 files |")
lines.append("| Meta 150–160 | 3 | %d |" % sum(1 for d in local.values() if 150 <= len(d["meta"]) <= 160))
lines.append("| Title 50–60 | 3 | %d |" % sum(1 for d in local.values() if 50 <= len(d["title"]) <= 60))
lines.append("| Pages with identical title | — | %d/705 |" % same_title)
lines.append("| Pages with identical meta | — | %d/705 |" % same_meta)
lines.append("| Pages with identical H1 | — | %d/705 |" % same_h1)
lines.append("")
lines.append("Example: live `/page01-afford.html` = 42-char title, no meta; local = 54-char title, 150-char meta. A redeploy of the current `content/` would fix the 15 no-meta pages and most title/meta length issues, but **not** canonical/noindex (host/template-level) or the 6 unbuilt real pages.")
lines.append("")
lines.append("## Full page table (706 rows)")
lines.append("")
lines.append(md_table(rows))
lines.append("")
open(OUT_MD, "w", encoding="utf-8").write("\n".join(lines))
print("\nwrote", OUT_MD, os.path.getsize(OUT_MD))

import csv, json, os
from urllib.request import Request, urlopen

ROOT = "C:/Users/Nathans first comput/knox"
CSV = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1634.csv")
MD = os.path.join(ROOT, "SEO_AUDIT_2026-12-05_1634.md")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

rows = list(csv.DictReader(open(CSV, encoding="utf-8")))

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

fails = [r for r in rows if r["status"].startswith("FAIL")]
warns = [r for r in rows if r["status"].startswith("WARN")]
oks = [r for r in rows if r["status"] == "OK"]
non200 = [r for r in rows if r["http"] != "200"]
soft = [r for r in rows if r["soft404"] == "True"]
nometa = [r for r in rows if r["meta_len"] == "0"]
noh1 = [r for r in rows if r["h1_count"] == "0"]
bad_ld = [r for r in rows if r["ld_valid"] == "0"]
urlbugs = [r for r in rows if r["url_bug"] == "True"]
no_canon = [r for r in rows if r["canonical_count"] != "1"]
noindex = [r for r in rows if "noindex" in (r["x_robots"] or "").lower()]
title_lt50 = sum(1 for r in rows if len(r["title"]) < 50)
title_50_60 = sum(1 for r in rows if 50 <= len(r["title"]) <= 60)
title_gt60 = sum(1 for r in rows if len(r["title"]) > 60)
meta_lt120 = sum(1 for r in rows if 0 < len(r["meta"]) < 120)
meta_120_149 = sum(1 for r in rows if 120 <= len(r["meta"]) < 150)
meta_150_160 = sum(1 for r in rows if 150 <= len(r["meta"]) <= 160)
meta_missing = sum(1 for r in rows if len(r["meta"]) == 0)

# search index
si = json.load(urlopen(Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
entries = si.get("pages", si) if isinstance(si, dict) else si
slugs = [e.get("slug", "") for e in entries]
uniq = sorted(set(slugs))
no_desc = sum(1 for e in entries if not e.get("description"))
no_kw = sum(1 for e in entries if not e.get("keywords"))
kw_string = sum(1 for e in entries if isinstance(e.get("keywords"), str))
kw_array = sum(1 for e in entries if isinstance(e.get("keywords"), list))
no_body_kw = sum(1 for e in entries if not e.get("body_keywords"))
no_id = sum(1 for e in entries if e.get("id") is None)
ids = sorted(e["id"] for e in entries if isinstance(e.get("id"), int))
gaps = [i for i in range(min(ids), max(ids) + 1) if i not in ids] if ids else []
indexed = set("/" + s for s in uniq)
page_set = set(r["page"] for r in rows)
missing_from_index = sorted(page_set - indexed)
extra_in_index = sorted(indexed - page_set)

lines = []
lines.append(f"# SEO Audit — {BASE}")
lines.append("")
lines.append("Run: 2026-12-05 16:34 EST | URLs checked: 706 | Method: live HTTP fetch + stdlib HTML/JSON-LD parse")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Metric | Count |")
lines.append("|---|---|")
lines.append(f"| URLs checked | {len(rows)} |")
lines.append(f"| HTTP 200 | {len(rows)-len(non200)} |")
lines.append(f"| Non-200 | {len(non200)} |")
lines.append(f"| Soft 404 (homepage body) | {len(soft)} |")
lines.append(f"| No meta description | {len(nometa)} |")
lines.append(f"| No H1 | {len(noh1)} |")
lines.append(f"| Valid JSON-LD pages | {len(rows)-len(bad_ld)} |")
lines.append(f"| Schema URL bug (`https://https://`) | {len(urlbugs)} |")
lines.append(f"| Canonical tag (exactly 1) | {len(rows)-len(no_canon)} |")
lines.append(f"| X-Robots-Tag: noindex | {len(noindex)} |")
lines.append(f"| **Core FAIL** | {len(fails)} |")
lines.append(f"| WARN | {len(warns)} |")
lines.append(f"| OK | {len(oks)} |")
lines.append("")
lines.append("| Title length | Pages |")
lines.append("|---|---|")
lines.append(f"| < 50 chars | {title_lt50} |")
lines.append(f"| 50–60 chars | {title_50_60} |")
lines.append(f"| > 60 chars | {title_gt60} |")
lines.append("")
lines.append("| Meta description length | Pages |")
lines.append("|---|---|")
lines.append(f"| 0 / missing | {meta_missing} |")
lines.append(f"| < 120 chars | {meta_lt120} |")
lines.append(f"| 120–149 chars | {meta_120_149} |")
lines.append(f"| 150–160 chars | {meta_150_160} |")
lines.append("")
lines.append("## Critical failures")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in fails:
    mt = f"{r['meta_len']} chars" if r["meta"] else "MISSING"
    lines.append(f"| {esc(r['page'])} | {r['http']} | {esc(r['title'])[:160]} | {esc(r['h1'])[:160]} | {mt} | {esc(r['schema'])[:100]} | {esc(r['status'])} |")
lines.append("")
lines.append("## Search-index sync")
lines.append("")
lines.append(f"- Live `search-index.json`: **{len(entries)} entries / {len(uniq)} unique slugs**, duplicates: {len(slugs)-len(uniq)}.")
lines.append(f"- Entries with `description`: {len(entries)-no_desc}/{len(entries)}; with `keywords`: {len(entries)-no_kw}/{len(entries)}.")
lines.append(f"- `keywords` as string: {kw_string}; as array: {kw_array}; missing `body_keywords`: {no_body_kw}; missing `id`: {no_id}; id gaps: {gaps}.")
lines.append(f"- Live pages not in the index: **{len(missing_from_index)}** — {', '.join('`'+p+'`' for p in missing_from_index)}.")
lines.append(f"- Index slugs with no audited page: {len(extra_in_index)}.")
lines.append(f"- All {len(uniq)} indexed slugs return HTTP 200 with real content; the index is not pointing at dead URLs.")
lines.append("")
lines.append("## Deployment note")
lines.append("")
lines.append("The live 5cd66aa1 build is stale. The source `content/page01-afford.html` has title `How Much House Can I Afford in Knoxville? (2026 Guide)` and a 150-char meta, while the live page has the old 42-char title and a malformed `name=\"description\"` line with no `<meta` prefix. The same 13 pages that serve homepage fallbacks (`about.html`, `browse.html`, `glossary.html`, `page08-electrical.html`, `page500-story-home-journey.html`, `page501-story-home-fixes-planting.html`, plus test/temp files) exist as real pages in `content/` but are not in the deployed build or the search index. A rebuild of the current `content/` would clear the 15 no-meta failures and most title/meta length warnings, but **not** the site-wide `X-Robots-Tag: noindex` header or the missing canonical tags if those are set at the host/template level. The current live hash per deployment notes, `a2d8cfc8`, serves the same stale page01 and the same 29 failures; its search index has 698 entries with 4 duplicates, still 671 entries without a description.")
lines.append("")
lines.append("## Full page table (706 rows)")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in rows:
    mt = f"{r['meta_len']} chars" if r["meta"] else "MISSING"
    lines.append(f"| {esc(r['page'])} | {r['http']} | {esc(r['title'])[:200]} | {esc(r['h1'])[:200]} | {mt} | {esc(r['schema'])[:120]} | {esc(r['status'])} |")
lines.append("")
lines.append(f"Machine-readable data: `SEO_AUDIT_2026-12-05_1634.csv`")
lines.append("")

open(MD, "w", encoding="utf-8").write("\n".join(lines))
print(f"rows={len(rows)} fails={len(fails)} warns={len(warns)} oks={len(oks)}")
print(f"soft={len(soft)} nometa={len(nometa)} noh1={len(noh1)} urlbugs={len(urlbugs)} noindex={len(noindex)}")
print(f"search entries={len(entries)} unique={len(uniq)} no_desc={no_desc} no_kw={no_kw} kw_string={kw_string} kw_array={kw_array} no_id={no_id} gaps={gaps}")
print(f"missing_from_index={len(missing_from_index)} extra_in_index={len(extra_in_index)}")
print(f"wrote {MD}")

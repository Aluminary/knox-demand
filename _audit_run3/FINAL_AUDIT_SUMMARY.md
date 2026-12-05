# Knox Demand — SEO audit (2026-12-04 02:31 EST)

Live site: https://5cd66aa1.knox-demand.pages.dev
Audited: all 1,171 local HTML paths (692 search-index slugs + search.html + 478 additional paths).
Method: live HTTP GET with 16-24 workers, HTML parse for title/meta/H1/JSON-LD, JSON-LD URL validation, search-index diff, body-text hash/dup analysis.

## Headline

- **1,171/1,171 paths return HTTP 200**, but **478 of them serve the homepage byte-for-byte** (soft 404s), including about.html, glossary.html, page08-electrical.html and 471 generated pages. They are not real content.
- **692/692 search-index slugs resolve 200**, but the index has descriptions for only 21 entries; **671/692 are empty**.
- **15 pages have malformed meta descriptions** (`<meta` prefix missing).
- **17 indexed pages have malformed JSON-LD URLs** (`https://https://…` / `knnx-demand` typo), plus index/about/glossary/search (20-21 total).
- **0 pages have a canonical tag**.
- **670 pages are thin (~900 chars / ~150 words, all <200 words)**; **236 pages are exact text duplicates** in 106 groups; **53 duplicate title groups cover all 670** (generic "Home X Repair — Knox Demand Guide").
- The 21 core guides average ~2,197 chars / ~350 words and have unique titles.
- **sitemap.xml and robots.txt are byte-identical to index.html** (200 text/html). No XML sitemap, no robots rules.

## Summary

| Check | Result |
|---|---|
| HTTP 200 | 1,171/1,171 paths (but 478 = homepage placeholder) |
| Real content pages | 692 indexed + search.html |
| Title present | 693/693 |
| Unique titles | 76 (53 duplicate groups / 670 pages) |
| Meta description valid | 678/693 (15 malformed) |
| Meta 150-160 chars | 3/693 |
| Meta avg length | 121.6 chars |
| H1 present | 692/693 (search.html none) |
| JSON-LD present | 693/693 |
| JSON-LD invalid JSON | 0 |
| JSON-LD malformed URL | 17 indexed + 4 placeholder/utility pages |
| Canonical tag | 0/1,171 |
| Search-index entries | 692; 671 empty descriptions; 0 empty titles |
| Sitemap / robots | both 200 text/html, identical to index.html |

## Pages with issues

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `index.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain English. | Knox Demand answers every homeowner question — buying, maintenance, p… | Organization,Article **URL BUG** | ISSUES: schema URL |
| `page01-afford.html` | 200 | How Much House Can I Afford? \| Knox Demand | How Much House Can I Afford? | **MALFORMED** (no `<meta` prefix) | FAQPage | ISSUES: meta |
| `page02-preapproval.html` | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | What Is Mortgage Pre-Approval? | **MALFORMED** (no `<meta` prefix) | FAQPage | ISSUES: meta |
| `page03-leaky-faucet.html` | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | How to Fix a Leaky Kitchen Faucet | **MALFORMED** (no `<meta` prefix) | FAQPage | ISSUES: meta |
| `page05-unclog-sink.html` | 200 | How to Unclog a Kitchen Sink \| Knox Demand | How to Unclog a Kitchen Sink | **MALFORMED** (no `<meta` prefix) | FAQPage | ISSUES: meta |
| `page06-electrical.html` | 200 | How to Fix a Tripped Breaker \| Knox Demand | How to Fix a Tripped Breaker | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page07-toilet.html` | 200 | How to Fix a Running Toilet \| Knox Demand | How to Fix a Running Toilet | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page09-hvac-system.html` | 200 | How to Maintain Your HVAC System \| Knox Demand | How to Maintain Your HVAC System | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page10-roof-gut.html` | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | How to Inspect Your Roof & Gutters | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page11-lawn.html` | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | How to Maintain Your Lawn & Yard | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page12-pests.html` | 200 | How to Handle Pests & Animals \| Knox Demand | How to Handle Pests & Animals | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page13-safety.html` | 200 | How to Check Smoke & CO Detectors \| Knox Demand | How to Check Smoke & CO Detectors | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page14-paint.html` | 200 | How to Refresh a Room with Paint \| Knox Demand | How to Refresh a Room with Paint | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page15-checklist.html` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | How to Build a Home Maintenance Checklist | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page16-pipe.html` | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | How to Fix a Leaky Pipe Under the Sink | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page17-bathroom-sink.html` | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | How to Fix a Clogged Bathroom Sink | **MALFORMED** (no `<meta` prefix) | FAQPage **URL BUG** | ISSUES: meta, schema URL |
| `page18-winterize.html` | 200 | How to Winterize Your Home \| Knox Demand | How to Winterize Your Home | How to winterize your home: pipes, attic, windows, and furnace to pre… | FAQPage **URL BUG** | ISSUES: schema URL |
| `page19-bed-bug-bites.html` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to get rid of bed bugs: identify, treat, and prevent bed bug bite… | Article **URL BUG** | ISSUES: schema URL |
| `page19-garden-bed.html` | 200 | How to Build a Raised Garden Bed — DIY Guide | How to Build a Raised Garden Bed | How to build a raised garden bed: step-by-step guide for beginners. W… | Article **URL BUG** | ISSUES: schema URL |
| `page20-toddler-bed.html` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed | How to choose the right bed frame: match to mattress size, style, and… | Article **URL BUG** | ISSUES: schema URL |
| `page21-mattress.html` | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | How to Choose the Right Mattress & Sizes | How to choose the right mattress: types (memory foam, hybrid, latex),… | Article **URL BUG** | ISSUES: schema URL |
| `search.html` | 200 | Search — Knox Demand |  | Search the Knox Demand across all homeowner questions, guides, and ma… | NONE | ISSUES: no H1, no schema |
| `about.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain English. | ok (145) | Organization,Article **URL BUG** | ISSUES: placeholder, not-in-SI |
| `glossary.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain English. | ok (145) | Organization,Article **URL BUG** | ISSUES: placeholder, not-in-SI |

22 of the 693 indexed/search pages have structural issues; the other 671 pass title/meta/H1/schema. The 24 rows above add about/glossary (not in the index).

## Search index

- 692 entries, all slugs return HTTP 200; 0 missing targets.
- 671/692 entries have empty `description` and `keywords` (only index + the 21 core guides are populated).
- 3 served pages are not in the index: about.html, glossary.html, search.html. about/glossary are homepage placeholders; search is a utility page (should be noindex).
- Stale index titles vs live: page19-bed-bug-bites.html, page19-garden-bed.html.

## Content quality

- 670 underscored pages (page99+): average 900 chars / ~150 words; **all <200 words**.
- 106 exact body-text duplicate groups covering 236 pages.
- 53 duplicate title groups cover 670 pages; largest groups: 40× "Home Hvac Repair", 30× "Home Home Repair", 30× "Home Home Improvement", 20× each for Appliances/Fabric/Repair Service/Maintenance/Handyman/DIY/Clothing Repair.
- 21 hyphenated core guides (page01-21): average 2,197 chars / ~350 words; unique titles.
- 478 additional paths are byte-identical to index.html (7,159 B), including about.html, glossary.html, page08-electrical.html, live_home.html, home.html, probe_live.html, site-deployment.html and 471 generated underscored pages.

## Critical blockers

1. `sitemap.xml` and `robots.txt` return the homepage HTML (200, text/html, md5 456ab01a24aeefa9f62c957c662dbdfb) — no XML sitemap, no robots rules. This blocks discovery/crawling.
2. 478 paths return 200 with index.html bytes — consistent with an SPA catch-all serving the homepage for missing files. Disable the fallback or return 404; remove the placeholder files.
3. 670 thin pages with duplicate titles; 236 exact text duplicates. These are likely to be treated as thin/duplicate content.
4. 15 malformed meta descriptions; 17 malformed schema URLs; 0 canonical tags.

## Artifacts

- `_audit_run3/knox_audit_report.csv` — 693 rows: Page | HTTP | Title | H1 | Meta | Schema | Status (+ schema blocks, malformed flag, canonical).
- `_audit_run3/issue_table.md` — the 24-row issue table.
- `_audit_run3/soft404_pages.csv` — 478 homepage-placeholder URLs.
- `_audit_run3/schema_scan.json`, `text_stats.json`, `results.json`, `results_extra.json` — raw audit data.
- Prior report: `SEO_AUDIT_2026-12-04_live.md` (695-page crawl, same structural findings).
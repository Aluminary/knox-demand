# Knox Demand SEO Audit — 2026-12-04

Site: https://5cd66aa1.knox-demand.pages.dev (Cloudflare Pages preview deployment)
Scope: 704 content HTML files; 692 in search-index.json; 702 crawlable canonical URLs + 2 broken double-.html filenames.
Note: this is a Cloudflare Pages preview URL; Cloudflare adds `X-Robots-Tag: noindex` to all preview responses. Confirm the production custom domain is not noindexed.

## Summary

| Check | Result |
|---|---|
| Indexed pages | 692 |
| HTTP 200 at canonical URL | 692/692 |
| .html URLs direct HTTP | 0/692 (all 308 to extensionless) |
| Title present, 10–65 chars | 692/692 |
| Meta description present | 677/692 (15 missing) |
| Exactly one H1 | 692/692 |
| JSON-LD parses | 704/704 |
| JSON-LD has malformed absolute URL | 29/704 |
| Basic per-page checks pass | 671/704 |
| Pages failing any basic check | 33 |
| Search-index slug coverage | 692/692 indexed pages; 12 content files not indexed |

## A. Indexed pages that fail a basic check (21)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| index.html | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 | 145 chars | Organization, Article; bad host x4 | FAIL: bad JSON-LD host x4 |
| page01-afford.html | 200 | How Much House Can I Afford? \| Knox Demand | 1 | missing | FAQPage | FAIL: no meta |
| page02-preapproval.html | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | 1 | missing | FAQPage | FAIL: no meta |
| page03-leaky-faucet.html | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | 1 | missing | FAQPage | FAIL: no meta |
| page05-unclog-sink.html | 200 | How to Unclog a Kitchen Sink \| Knox Demand | 1 | missing | FAQPage | FAIL: no meta |
| page06-electrical.html | 200 | How to Fix a Tripped Breaker \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page07-toilet.html | 200 | How to Fix a Running Toilet \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page09-hvac-system.html | 200 | How to Maintain Your HVAC System \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page10-roof-gut.html | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page11-lawn.html | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page12-pests.html | 200 | How to Handle Pests & Animals \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page13-safety.html | 200 | How to Check Smoke & CO Detectors \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page14-paint.html | 200 | How to Refresh a Room with Paint \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page15-checklist.html | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page16-pipe.html | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page17-bathroom-sink.html | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | 1 | missing | FAQPage; bad host x2 | FAIL: no meta; bad JSON-LD host x2 |
| page18-winterize.html | 200 | How to Winterize Your Home \| Knox Demand | 1 | 119 chars | FAQPage; bad host x2 | FAIL: bad JSON-LD host x2 |
| page19-bed-bug-bites.html | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | 1 | 156 chars | Article; bad host x12 | FAIL: bad JSON-LD host x12 |
| page19-garden-bed.html | 200 | How to Build a Raised Garden Bed — DIY Guide | 1 | 132 chars | Article; bad host x11 | FAIL: bad JSON-LD host x11 |
| page20-toddler-bed.html | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 1 | 154 chars | Article; bad host x11 | FAIL: bad JSON-LD host x11 |
| page21-mattress.html | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | 1 | 150 chars | Article; bad host x11 | FAIL: bad JSON-LD host x11 |

## B. Content files not in search-index.json (12)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| about.html, glossary.html, page08-electrical.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html, dummy_check.html, live_home.html, live_p01.html, live_p03.html, live_p19.html, live_page01.html | 200 | Knox Demand | Every Homeowner Question, Answered | 1 | 145 | Organization, Article; bad host x4 | Exact homepage copy x11; not in search index |
| search.html | 200 | Search — Knox Demand | 0 | 84 | SearchPage; bad host x2 | No H1; not in search index |

## Search-index verification

| Check | Result |
|---|---|
| Slugs in search-index.json | 692 |
| Slugs resolving 200 at canonical URL | 692/692 (all via 308 from .html to extensionless) |
| .html URLs returning 200 directly | 0/692 |
| Extensionless canonical URLs returning 200 | 691/692; index.html 308 to / |
| Content files not referenced | 12 (11 exact homepage copies + search.html) |
| Search-index title mismatches vs live | 2 (page19-bed-bug-bites, page19-garden-bed) |
| Search-index meta mismatches vs live | 4 (minor wording; page04, page19-bed, page20, page21) |

## Site-wide findings

1. **/sitemap.xml and /robots.txt return the homepage HTML (200, text/html), not XML/text.** The real XML sitemap is `content/sitemap.xml` (695 URLs) but points at the old preview host `3cae537a`, includes `search.html` and the two `.html.html` broken pages, and omits `index.html`. Root `sitemap.xml`/`robots.txt` in the repo are homepage copies (7,188 bytes; 7,159 live).
2. **11 content files (13 URL variants including .html and extensionless) are byte-identical to the homepage (7,159 bytes)** and are live at 200: `about`, `about.html`, `glossary`, `glossary.html`, `page08-electrical(.html)`, `page500…html.html`, `page501…html.html`, `dummy_check`, `live_home`, `live_p01`, `live_p03`, `live_p19`, `live_page01`. They are not noindexed and not in the search index, so they are likely to be indexed as duplicate homepage content.
3. **Unknown paths and missing assets return 200 homepage:** `/nonexistent-12345`, `/logo.png`, `/style.css`, `/favicon.ico` all return the 7,188-byte homepage. This creates soft 404s and prevents assets from loading correctly.
4. **No canonical tags on any of the 704 pages.** 8 OG:url values are malformed (`https://https://49ac77ed...`). All 692 `.html` search-index URLs 308 to extensionless, but the index uses the `.html` form.
5. **Content quality is the largest issue:** 670/692 indexed pages share a title with another page (only 75 unique titles). 668/692 are under 150 words (median 142; max 762). 236/692 are exact visible-text duplicates in 106 groups (max 4 pages). Top title groups: “Home Hvac Repair — Knox Demand Guide” x40, “Home Home Repair” x30, “Home Home Improvement” x30, and nine titles x20 each.
6. **Schema coverage is thin:** 674 pages have only a top-level Article, 17 only FAQPage, 1 Organization+Article (homepage). No page has a BreadcrumbList. JSON-LD parses on all 704 pages, but 29 pages contain malformed absolute URLs (the `https://https://…` double-host bug).

## Priority fixes

1. Replace root `sitemap.xml` and `robots.txt` with real files; deploy `content/sitemap.xml` with the production host, 692 canonical extensionless URLs, and `index.html`; remove `search.html` and the two `.html.html` entries unless intentionally indexed.
2. Remove the 11 homepage-duplicate pages from the build output (or noindex them). Remove temp files `dummy_check.html`, `live_*.html`, and rename/fix the double-.html pages.
3. Add meta descriptions to pages 1–17; fix the malformed JSON-LD host on pages 6–21 and the homepage; add an H1 to `search.html`.
4. Add canonical tags (extensionless) to every page and switch `search-index.json` to extensionless slugs, or serve `.html` with 200 instead of 308.
5. Address content depth/duplication: consolidate the 670 duplicate-title pages, expand the 668 pages under 150 words, or noindex/remove the thin templates. Add BreadcrumbList + Organization/FAQ schema per the template.
6. Confirm whether the production custom domain inherits the preview `X-Robots-Tag: noindex` (automatic on Cloudflare Pages preview URLs; expected to be absent on production).


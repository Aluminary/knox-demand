# Knox Demand SEO Audit — 5cd66aa1 (live)

**URL:** https://5cd66aa1.knox-demand.pages.dev  
**Run:** 2026-12-06 14:48 ET  
**Scope:** all 692 slugs in the live `search-index.json`  
**Method:** live HTTP fetch of each clean URL and its `.html` slug; parse title, meta description, H1, JSON-LD; crawl internal links; compare the index to the live pages; probe non-indexed local files and a random missing path.

## Deployment note

`5cd66aa1` is a Cloudflare Pages deployment hash, not the apex. **Every response on this deployment — including `/robots.txt` and `/sitemap.xml` — returns `X-Robots-Tag: noindex`.** The apex `https://knox-demand.pages.dev/` does not send that header (verified with `curl -I`). If 5cd66aa1 is a preview, the noindex is expected; if it is the URL you intend to rank, the header must be removed. The content on 5cd66aa1 is also the older 692-page build: 670 of 692 pages are duplicate template pages. A prior production audit of the apex recorded 700 URLs, 0 `noindex`, and only 2 duplicate title groups / 14 pages, so do not promote 5cd66aa1 as-is.

## Summary

| Check | Result |
|---|---|
| Pages in live `search-index.json` | 692 (692 unique slugs) |
| HTTP 200 on clean URLs | 692 / 692 (100%) |
| HTTP on `.html` index slugs | 692 / 692 return 308 → clean 200 (0 direct 200) |
| Fetch errors / non-200 clean | 0 |
| Unique titles | 22 |
| Duplicate title groups / pages | 53 groups / 670 pages |
| Titles < 50 chars | 688 |
| Titles 50–60 chars | 3 |
| Titles > 60 chars | 1 (61 chars) |
| Meta description present | 677 / 692 (15 missing) |
| Meta 150–160 chars | 3 |
| Meta < 150 chars | 674 |
| H1 present | 692 / 692 |
| Duplicate H1 groups / pages | 53 groups / 670 pages |
| JSON-LD present / valid JSON | 692 / 692; 0 invalid |
| JSON-LD with malformed URL (`https://https://`) | 17 |
| Pages with BreadcrumbList | 0 / 692 |
| FAQPage with zero questions | 12 |
| Article with no image | 675 |
| Article with no datePublished/Modified | 670 |
| Pages with no internal links ingoing | 685 / 692 |
| `X-Robots-Tag` | `noindex` on every response (preview deployment) |
| Soft 404 catch-all | any unknown path returns 200 + homepage body |

**Status counts:** 686 FAIL / 6 WARN / 0 OK. No page passes every check. The 22 unique-title pages are the only real content; the other 670 are duplicate filler templates.

## The 22 unique pages

Clean URL = slug without `.html`; the `.html` slug returns 308 to it. `Meta` is `Y (length)` or `MISSING`. `Schema` shows the JSON-LD type and material flags (BreadcrumbList is absent on all 692, so it is not repeated here).

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `index.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | Every Homeowner Question,Answered — in Plain English. | Y (145) | Organization+Article; BAD URL; NO IMAGE | **WARN** |
| `page01-afford.html` | 200 | How Much House Can I Afford? \| Knox Demand | How Much House Can I Afford? | MISSING | FAQPage (2Q) | **FAIL** |
| `page02-preapproval.html` | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | What Is Mortgage Pre-Approval? | MISSING | FAQPage (2Q) | **FAIL** |
| `page03-leaky-faucet.html` | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | How to Fix a Leaky Kitchen Faucet | MISSING | FAQPage (2Q) | **FAIL** |
| `page04-hvac-filter.html` | 200 | How to Change Your HVAC Air Filter \| Knox Demand | How to Change Your HVAC Air Filter | Y (134) | FAQPage (2Q) | **WARN** |
| `page05-unclog-sink.html` | 200 | How to Unclog a Kitchen Sink \| Knox Demand | How to Unclog a Kitchen Sink | MISSING | FAQPage (2Q) | **FAIL** |
| `page06-electrical.html` | 200 | How to Fix a Tripped Breaker \| Knox Demand | How to Fix a Tripped Breaker | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page07-toilet.html` | 200 | How to Fix a Running Toilet \| Knox Demand | How to Fix a Running Toilet | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page09-hvac-system.html` | 200 | How to Maintain Your HVAC System \| Knox Demand | How to Maintain Your HVAC System | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page10-roof-gut.html` | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | How to Inspect Your Roof & Gutters | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page11-lawn.html` | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | How to Maintain Your Lawn & Yard | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page12-pests.html` | 200 | How to Handle Pests & Animals \| Knox Demand | How to Handle Pests & Animals | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page13-safety.html` | 200 | How to Check Smoke & CO Detectors \| Knox Demand | How to Check Smoke & CO Detectors | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page14-paint.html` | 200 | How to Refresh a Room with Paint \| Knox Demand | How to Refresh a Room with Paint | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page15-checklist.html` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | How to Build a Home Maintenance Checklist | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page16-pipe.html` | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | How to Fix a Leaky Pipe Under the Sink | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page17-bathroom-sink.html` | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | How to Fix a Clogged Bathroom Sink | MISSING | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page18-winterize.html` | 200 | How to Winterize Your Home \| Knox Demand | How to Winterize Your Home | Y (119) | FAQPage; BAD URL; EMPTY FAQ | **FAIL** |
| `page19-bed-bug-bites.html` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to Get Rid of Bed Bugs — Complete Guide 2026 | Y (156) | Article; BAD URL; NO IMAGE | **WARN** |
| `page19-garden-bed.html` | 200 | How to Build a Raised Garden Bed — DIY Guide | How to Build a Raised Garden Bed | Y (132) | Article; BAD URL; NO IMAGE | **WARN** |
| `page20-toddler-bed.html` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed | Y (154) | Article; BAD URL; NO IMAGE | **WARN** |
| `page21-mattress.html` | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | How to Choose the Right Mattress & Sizes | Y (150) | Article; BAD URL; NO IMAGE | **WARN** |

## Duplicate template groups (53 groups / 670 pages)

These pages share the same title and H1 and are ~150-word filler copies. The group table lists one representative page per title; the full 692-row table is in `search-index-audit-5cd66aa1.csv`.

| Pages | Example page | HTTP | Title | H1 | Meta | Schema | Status |
|---:|---|---|---|---|---|---|---|
| 40 | `page23_hvac-furnace-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | Y (116) | Article; NO IMAGE; NO DATE | **FAIL** |
| 30 | `page134_home-improvement-home-improvement.html` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | Y (118) | Article; NO IMAGE; NO DATE | **FAIL** |
| 30 | `page100_home-repair-home-repairs.html` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | Y (109) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page100_appliances-appliance-repairs-near-me.html` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | Y (133) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page154_clothing-clothing-repair.html` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page153_DIY-diy.html` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | Y (92) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page100_fabric-fabric-repair-services.html` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | Y (126) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page133_handyman-handyman.html` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | Y (102) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page113_maintenance-maintenance.html` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | Y (108) | Article; NO IMAGE; NO DATE | **FAIL** |
| 20 | `page101_repair-service-repair-service-checklist.html` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | Y (124) | Article; NO IMAGE; NO DATE | **FAIL** |
| 11 | `page154_home-repair-services-home-repair-services.html` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | Y (126) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page304_camera-camera-repair.html` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | Y (117) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page262_carpet-carpet-repair.html` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | Y (117) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page302_chimney-chimney-repair.html` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page244_computer-computer-repair.html` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page73_contractor-contractor.html` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | Y (106) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page134_contractors-contractor.html` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | Y (107) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page122_deck-deck-repair.html` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | Y (113) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page100_doors-doors-repairs-near-me.html` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | Y (124) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page104_dry-cleaning-dry-cleaning.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | Y (122) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page162_dryer-dryer-repair.html` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | Y (115) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page224_electronics-electronics-repair.html` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | Y (127) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page34_fireplace-fireplace-repair.html` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | Y (123) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page194_fix-fix-repair.html` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | Y (111) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page282_flooring-flooring-repair.html` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page144_footwear-footwear-repair.html` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page114_handyman-services-handyman.html` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | Y (111) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page124_hearing-hearing-repair.html` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page174_help-help-repair.html` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | Y (113) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page204_jewelry-jewelry-repair.html` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page62_lighting-lighting-repair.html` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page176_local-home-repairs-local-home-repair.html` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | Y (121) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page264_mobile-mobile-repair.html` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | Y (117) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page184_optical-optical-repair.html` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page202_oven-oven-repair.html` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | Y (113) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page142_pest_control-pest_control-repair.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | Y (129) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page284_phone-phone-repair.html` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | Y (115) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page102_plumbing-repair-plumbing-repair.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | Y (128) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page54_pool-pool-repair.html` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | Y (113) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page114_railing-railing-repair.html` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page182_refrigerator-refrigerator-repair.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | Y (129) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page53_service-plumbing-service.html` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | Y (109) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page114_services-service.html` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | Y (101) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page102_siding-siding-repair.html` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | Y (117) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page222_sink-sink-repair.html` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | Y (113) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page100_stairs-stairs-repairs.html` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | Y (118) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page134_storage-storage-repair.html` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page242_toilet-toilet-repair.html` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | Y (117) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page114_upholstery-upholstery-repair.html` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | Y (125) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page74_walking-walking-repair.html` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page164_watch-watch-repair.html` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | Y (115) | Article; NO IMAGE; NO DATE | **FAIL** |
| 10 | `page62_windows-windows-repair.html` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |
| 9 | `page322_garbage-garbage-repair.html` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | Y (119) | Article; NO IMAGE; NO DATE | **FAIL** |

Group sizes: 41 groups × 10, 7 × 20, 2 × 30, 1 × 40, 1 × 11, 1 × 9. The largest is "Home Hvac Repair — Knox Demand Guide" (40 pages).

## Search-index verification

| Check | Result |
|---|---|
| Live index entries | 692; unique slugs 692 |
| Live index vs local `search-index.json` | identical JSON (same hash) |
| Index slugs returning clean 200 | 692 / 692 |
| Index slugs returning `.html` 308 → 200 | 692 / 692 |
| Index entries with description | 21 / 692 |
| Index descriptions missing | 671 / 692 |
| Index descriptions 150–160 | 1 / 692 |
| Index descriptions < 150 | 691 / 692 |
| Index duplicate title groups | 53 |
| Index titles < 50 / 50–60 / > 60 | 687 / 4 / 1 |
| Index vs live title mismatches | 2 (page19-bed-bug-bites, page19-garden-bed) |
| Pages linked from other live pages | 7 (home, page01–05, page15) |
| Orphaned pages | 685 / 692 |
| Local page files not in index / not deployed | 470 of 1,162 |
| Those 470 URLs | all 200, but body is the homepage (soft 404) |
| `/robots.txt` and `/sitemap.xml` | both return the homepage HTML with 200, not robots/sitemap files |

The two index/live title mismatches:

- `page19-bed-bug-bites.html`: index says "How to Get Rid of Bed Bugs (Complete Guide) | Knox Demand"; live page says "How to Get Rid of Bed Bugs — Complete Guide 2026".
- `page19-garden-bed.html`: index says "How to Build a Raised Garden Bed | Knox Demand"; live page says "How to Build a Raised Garden Bed — DIY Guide".

The 470 non-deployed local page files were probed: all return 200 with the homepage template (7,159 bytes; same title/H1/meta/JSON-LD). They are not real pages; the site has a catch-all that serves the homepage for unknown paths. A random missing path (`/this-page-does-not-exist-12345`) also returns 200 with the homepage. This masks 404s and makes "all pages return 200" a false health signal.

## Critical issues

1. **Noindex header on the whole preview.** Every 5cd66aa1 response, including HTML pages and robots/sitemap, sends `X-Robots-Tag: noindex`. The apex does not. If 5cd66aa1 is the intended production URL, this alone prevents indexing.
2. **Soft-404 catch-all.** Unknown paths and the 470 undeployed local page files return 200 with the homepage. There is no real 404 page; search engines can treat missing URLs as soft 404s and may index the homepage for those URLs.
3. **670 duplicate filler pages.** 53 title groups, 670 pages, all with the same title/H1, meta 92–133 chars, and Article schema with no image/date. Only 22 pages are unique (17 FAQ, 4 guides, home). This is doorway/thin content, not a 692-page content site.
4. **Title/meta scale is off.** 688 titles < 50 chars (target 50–60); only 3 are in range and 1 is 61. 15 pages have no meta description; 674 are < 150 chars; only 3 are 150–160. The 670 duplicate metas are 92–133 chars.
5. **Schema gaps.** 0 BreadcrumbList on any page; 17 malformed `https://https://` URLs (home + 12 empty-FAQ pages + 4 unique articles); 12 FAQPage blocks with no `mainEntity`; 675 Articles with no image; 670 with no date. All JSON-LD parses as valid JSON, but 12 FAQ blocks are ignored by Google and the malformed URLs are invalid.
6. **Orphaned pages.** Only 7 pages are linked from other live pages; 685 have no incoming internal links. The homepage links to page01–05 and anchors; the rest are unreachable by crawling.
7. **`.html` slugs 308 to clean URLs.** All 692 index slugs return 308 → 200. The canonical clean URLs are 200, but `search-index.json` and internal links use the non-canonical `.html` form. Normalize the index and links to clean URLs.
8. **No robots/sitemap files.** `/robots.txt` and `/sitemap.xml` return the homepage HTML (200, `text/html`) on this deployment, with the noindex header. There is no XML sitemap or real robots rules on 5cd66aa1.

## Recommended order

1. Confirm the target: deploy the rewritten build to the apex (which is indexable) rather than promoting 5cd66aa1. If 5cd66aa1 must be production, remove the `X-Robots-Tag: noindex` header and fix the catch-all so unknown paths return a real 404.
2. Remove or rewrite the 670 duplicate template pages; keep the 22 unique pages and add genuinely distinct content. Do not ship a 692-page index with 670 near-copies.
3. Fix the 15 missing meta descriptions and write 150–160-char descriptions for all 692; fix the 688 short titles and the one 61-char title to 50–60 chars, unique per page.
4. Add BreadcrumbList to every page; fix the 17 malformed schema URLs; populate the 12 empty FAQPage blocks; add Article images and dates; add Organization/WebSite/Publish/Update data where missing.
5. Add internal links so every page is reachable (target: 0 orphans); update `search-index.json` to clean URLs and unique descriptions; add a real `sitemap.xml` and `robots.txt`.
6. Re-run this audit after the deploy; the CSV has all 692 rows for before/after comparison.

## Files

- `search-index-audit-5cd66aa1.csv` — all 692 pages with HTTP, title, H1, meta, schema, flags, status.
- `_audit_work/audit5cd/live_results.jsonl` — raw per-page fetch/parse data.
- `_audit_work/audit5cd/live_html_initial.json` — `.html` slug initial statuses (all 308).
- `_audit_work/audit5cd/extras_all.json` — 470 non-deployed local page probes.

# SEO Audit — Knox Demand (5cd66aa1)

**URL:** https://5cd66aa1.knox-demand.pages.dev  
**Run:** 2026-12-04  
**Scope:** 704 HTML URLs (692 search-index pages + 12 non-index HTML files), plus live `search-index.json`.

## Bottom line

- **HTTP:** 704/704 URLs return **200** (including the 11 duplicate homepage copies and search.html).
- **Structure:** 671/692 search-index pages are structurally clean (title, meta, H1, valid JSON-LD). **21 SI pages have issues**; all 12 non-SI files also have issues.
- **Biggest SEO problem:** only **22/692 SI pages have unique titles**; **670/692 (96.8%) share one of 53 duplicate title groups** (and the same 53 duplicate H1 groups). Only **page04** is both uniquely titled and structurally clean.
- **search-index.json:** all **692/692 content slugs** are present and return 200, but **12 HTML files are not referenced** (11 exact homepage copies + search.html). The SI is also stale: **671/692 descriptions are empty** and **690/692 titles differ from the updated local HTML**.
- **Schema:** all 704 pages have valid JSON-LD, but **29 pages contain malformed `https://https://49ac77ed...` URLs** (old host + double scheme); page10 also has a `knnx-demand` typo.
- **Root cause:** 5cd66aa1 is serving an old build. The local `content/` HTML has 690/704 unique titles and corrected meta, but the live build and `search-index.json` still carry the old generic templates. Rebuild the SI and redeploy.
- **URL style:** 693/704 URLs 308-redirect from `.html` to the extensionless form (all 692 SI pages + `search.html`). The 11 duplicate homepage copies serve `.html` directly. The SI uses `.html` slugs, so every indexed page 308-redirects; canonical/sitemap URLs should use the final extensionless form.

## Page-level results — SI pages with issues (21)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| index.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL |
| page01-afford.html | 200 | How Much House Can I Afford? / Knox Demand | How Much House Can I Afford? | MISSING (broken tag) | FAQPage | broken meta |
| page02-preapproval.html | 200 | What Is Mortgage Pre-Approval? / Knox Demand | What Is Mortgage Pre-Approval? | MISSING (broken tag) | FAQPage | broken meta |
| page03-leaky-faucet.html | 200 | How to Fix a Leaky Kitchen Faucet / Knox Demand | How to Fix a Leaky Kitchen Faucet | MISSING (broken tag) | FAQPage | broken meta |
| page05-unclog-sink.html | 200 | How to Unclog a Kitchen Sink / Knox Demand | How to Unclog a Kitchen Sink | MISSING (broken tag) | FAQPage | broken meta |
| page06-electrical.html | 200 | How to Fix a Tripped Breaker / Knox Demand | How to Fix a Tripped Breaker | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page07-toilet.html | 200 | How to Fix a Running Toilet / Knox Demand | How to Fix a Running Toilet | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page09-hvac-system.html | 200 | How to Maintain Your HVAC System / Knox Demand | How to Maintain Your HVAC System | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page10-roof-gut.html | 200 | How to Inspect Your Roof & Gutters / Knox Demand | How to Inspect Your Roof & Gutters | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page11-lawn.html | 200 | How to Maintain Your Lawn & Yard / Knox Demand | How to Maintain Your Lawn & Yard | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page12-pests.html | 200 | How to Handle Pests & Animals / Knox Demand | How to Handle Pests & Animals | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page13-safety.html | 200 | How to Check Smoke & CO Detectors / Knox Demand | How to Check Smoke & CO Detectors | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page14-paint.html | 200 | How to Refresh a Room with Paint / Knox Demand | How to Refresh a Room with Paint | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page15-checklist.html | 200 | How to Build a Home Maintenance Checklist / Knox Demand | How to Build a Home Maintenance Checklist | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page16-pipe.html | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | How to Fix a Leaky Pipe Under the Sink | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page17-bathroom-sink.html | 200 | How to Fix a Clogged Bathroom Sink / Knox Demand | How to Fix a Clogged Bathroom Sink | MISSING (broken tag) | FAQPage (bad URL) | broken meta; bad schema URL |
| page18-winterize.html | 200 | How to Winterize Your Home / Knox Demand | How to Winterize Your Home | OK | FAQPage (bad URL) | bad schema URL |
| page19-bed-bug-bites.html | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to Get Rid of Bed Bugs — Complete Guide 2026 | OK | Article (bad URL) | bad schema URL |
| page19-garden-bed.html | 200 | How to Build a Raised Garden Bed — DIY Guide | How to Build a Raised Garden Bed | OK | Article (bad URL) | bad schema URL |
| page20-toddler-bed.html | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed | OK | Article (bad URL) | bad schema URL |
| page21-mattress.html | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | How to Choose the Right Mattress & Sizes | OK | Article (bad URL) | bad schema URL |

## Page-level results — non-SI pages (12)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| about.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| dummy_check.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| glossary.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| live_home.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| live_p01.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| live_p03.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| live_p19.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| live_page01.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| page08-electrical.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| page500-story-home-journey.html.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| page501-story-home-fixes-planting.html.html | 200 | Knox Demand / Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain Eng… | OK | Organization+Article (bad URL) | bad schema URL; not in SI |
| search.html | 200 | Search — Knox Demand | — | OK | SearchPage (bad URL) | no H1; bad schema URL; not in SI |

The 11 non-SI homepage copies are byte-identical to `index.html` (7,188 bytes, SHA-256 `b011cb88…`): about.html, glossary.html, page08-electrical.html, dummy_check.html, live_home.html, live_p01.html, live_p03.html, live_p19.html, live_page01.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html. They are not linked from the homepage and not in the SI.

## Duplicate titles / H1s (692 SI pages)

| Duplicate group | Pages | Example slugs |
|---|---:|---|
| home hvac repair — knox demand guide | 40 | `page23_hvac-furnace-repair.html`, `page25_hvac-boiler-repair.html`, `page27_hvac-ac-repair.html`, `page29_hvac-hvac-maintenance.html` … |
| home home repair — knox demand guide | 30 | `page100_home-repair-home-repairs.html`, `page102_home-repair-home-repair-checklist.html`, `page104_home-repair-home-home-repair.html`, `page106_home-repair-home-repair-guide.html` … |
| home home improvement — knox demand guide | 30 | `page134_home-improvement-home-improvement.html`, `page136_home-improvement-home-improvement-near-me.html`, `page138_home-improvement-home-improvement-tips.html`, `page140_home-improvement-home-improvements.html` … |
| home appliances repair — knox demand guide | 20 | `page100_appliances-appliance-repairs-near-me.html`, `page134_appliances-appliance-repair.html`, `page136_appliances-appliance-repair-near-me.html`, `page138_appliances-appliance-repair-tips.html` … |
| home fabric repair — knox demand guide | 20 | `page100_fabric-fabric-repair-services.html`, `page102_fabric-fabric-repairs-near-me.html`, `page174_fabric-fabric-repair.html`, `page176_fabric-fabric-repair-near-me.html` … |
| home repair service — knox demand guide | 20 | `page101_repair-service-repair-service-checklist.html`, `page103_repair-service-repair-home-service.html`, `page105_repair-service-repair-service-guide.html`, `page107_repair-service-repair-service-cost.html` … |
| home maintenance — knox demand guide | 20 | `page113_maintenance-maintenance.html`, `page115_maintenance-maintenance-near-me.html`, `page117_maintenance-maintenance-tips.html`, `page119_maintenance-maintenance-services.html` … |
| home handyman — knox demand guide | 20 | `page133_handyman-handyman.html`, `page135_handyman-handyman-near-me.html`, `page137_handyman-handyman-tips.html`, `page139_handyman-handymen.html` … |
| home diy — knox demand guide | 20 | `page153_DIY-diy.html`, `page155_DIY-diy-near-me.html`, `page157_DIY-diy-tips.html`, `page159_DIY-diys.html` … |
| home clothing repair — knox demand guide | 20 | `page154_clothing-clothing-repair.html`, `page156_clothing-clothing-repair-near-me.html`, `page158_clothing-clothing-repair-tips.html`, `page160_clothing-clothing-repairs.html` … |
| home home repair services — knox demand guide | 11 | `page154_home-repair-services-home-repair-services.html`, `page156_home-repair-services-home-repair-services-near-me.html`, `page158_home-repair-services-home-repair-services-tips.html`, `page160_home-repair-services-home-repair-services-and-repairs.html` … |
| home doors repair — knox demand guide | 10 | `page100_doors-doors-repairs-near-me.html`, `page82_doors-doors-repair.html`, `page84_doors-doors-repair-near-me.html`, `page86_doors-doors-repair-tips.html` … |

**Totals:** 53 duplicate title groups covering 670 pages; 53 duplicate H1 groups covering the same pages. 22 SI pages have unique titles; the other 670 are in duplicate groups.

Top groups: 40 HVAC pages (`home hvac repair — knox demand guide`), 30 `home home repair`, 30 `home home improvement`, then 20 each for appliances, fabric, repair service, maintenance, handyman, DIY, and clothing repair.

## search-index.json coverage and metadata

| Check | Result |
|---|---|
| Slug coverage | 692/692 content slugs present; every one returns 200 |
| Pages not in SI | 12/704 HTML files (11 homepage copies + search.html) |
| SI descriptions empty | 671/692 |
| SI title ≠ local HTML title | 690/692 (local HTML has been updated; SI has not) |
| SI generic/duplicate titles | 670/692 |
| Live SI vs live HTML title mismatches | 2 (page19-bed-bug-bites, page19-garden-bed) |
| Live SI vs live HTML description mismatches | 4 (page04-hvac-filter, page19-bed-bug-bites, page20-toddler-bed, page21-mattress) |
| Live SI vs local SI | byte-identical (same stale file) |
| Redirects | 693/704 URLs 308 to extensionless; 11 duplicate copies serve `.html` directly |

The live `search-index.json` is the same file as `content/search-index.json` (SHA-256 `f1df6f74…`). It has all the right slugs but stale/empty metadata for the generated pages.

## JSON-LD schema

| Type | Pages (of 704) |
|---|---:|
| Article | 674 |
| FAQPage | 17 |
| Organization+Article | 12 |
| SearchPage | 1 |

All 704 pages have at least one JSON-LD block and all blocks parse. **29 pages contain malformed URLs** of the form `https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/…` (double scheme + duplicated host). This affects 12 Organization+Article pages, search.html, and 16 FAQ/Article pages (06, 07, 09–21, including both page19 files). page10 also has `knnx-demand` in one URL.

The 12 Organization+Article pages are `index.html` plus 11 byte-identical copies (`about.html`, `glossary.html`, `page08-electrical.html`, `dummy_check.html`, `live_home.html`, `live_p01.html`, `live_p03.html`, `live_p19.html`, `live_page01.html`, `page500-story-home-journey.html.html`, `page501-story-home-fixes-planting.html.html`). The Organization block uses the old `49ac77ed` host.

## Additional issues

- `/sitemap.xml` returns the homepage HTML (200, `text/html`, 7,188 bytes), not an XML sitemap. `/robots.txt` also returns the homepage HTML (200, `text/html`).
- 693/704 URLs 308-redirect from `.html` to the extensionless form; the 11 duplicate copies are the only `.html` URLs that serve directly. The SI uses `.html` slugs, so every indexed page redirects. Canonical/sitemap URLs should use the final extensionless form.
- Sampled pages (page01, page100, index) have no `<link rel="canonical">` and no `og:url`. The local files have canonical/OG URLs pointing to an old host (`3cae537a` / `49ac77ed`).
- The 11 duplicate homepage copies are not linked from the homepage, but they return 200 and have no `noindex`, so they are indexable if discovered.

## Recommended fixes (priority)

1. **Rebuild `search-index.json` from the updated `content/*.html`** and redeploy. This fixes the 670 duplicate titles, 671 empty descriptions, and the SI/HTML title mismatches. The local HTML already has 690/704 unique titles.
2. **Fix the 15 broken meta tags** (page01–17 except page04/page08). The local files already contain correct `<meta name="description">` tags; the live build is stale.
3. **Fix the schema URL template**: remove the double `https://`, replace the old `49ac77ed` host with the canonical host, and fix the `knnx-demand` typo on page10.
4. **Remove or noindex the 11 homepage copies** and delete the 8 stray test files (`dummy_check.html`, `live_*.html`, `page500/501…html.html`). They are not in the SI and not linked.
5. **Add a real XML sitemap and robots.txt** (currently both return the homepage), plus canonical/OG URLs on all pages.
6. **Add an H1 to search.html**; decide whether about/glossary/search should be noindex if they are utility pages.

## Artifacts

- Per-page CSV: `_live_audit_report_5cd66aa1.csv` (704 rows + header).
- Raw JSON: `_live_audit_full_5cd66aa1.json`.

# Knox Demand — Live SEO Audit (5cd66aa1.knox-demand.pages.dev)

Generated from a live crawl of all 692 URLs in search-index.json.

## Summary

- HTTP 200: 692/692 (only /index.html redirects to /)
- Unique titles: 22; pages sharing a title with another page: 670 (53 duplicate groups)
- Exact duplicate HTML bodies: 236 pages in 106 groups (up to 4 copies per page)
- Pages < 4 KB (thin template shells): 670
- Missing/invalid meta description: 15 (malformed tag: `<` missing before `name=`); 12 more are 92-98 chars
- JSON-LD: all blocks parse; 17 pages contain `https://https://<old-hash>.knox-demand.pages.dev.knox-demand.pages.dev/...` in @id/url
- BreadcrumbList: 0/692. Organization: 1/692 (homepage only)
- Title < 30 chars: 20 (all 'Home Diy — Knox Demand Guide'); title > 60: 1 (page20, 61)
- Search index: 692 entries, all 200, no orphans; 1,871 other repo slugs return the homepage fallback (not real pages)
- /sitemap.xml, /robots.txt, /sitemap_index.xml all return the homepage HTML (text/html) — no real sitemap/robots
- Unknown URLs return the homepage with 200 (catch-all) — soft 404s
- 670/692 pages contain hardcoded nav links to the old deployment 5c8052c7.knox-demand.pages.dev (still live)

## Pages with concrete defects

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| index.html | 200 | Knox Demand | Every Homeowner Question, Answered | Every Homeowner Question,Answered — in Plain English. | Y | Organization/Article | schema URL doubled |
| page01-afford.html | 200 | How Much House Can I Afford? | Knox Demand | How Much House Can I Afford? | N | FAQPage | meta tag malformed; no meta |
| page02-preapproval.html | 200 | What Is Mortgage Pre-Approval? | Knox Demand | What Is Mortgage Pre-Approval? | N | FAQPage | meta tag malformed; no meta |
| page03-leaky-faucet.html | 200 | How to Fix a Leaky Kitchen Faucet | Knox Demand | How to Fix a Leaky Kitchen Faucet | N | FAQPage | meta tag malformed; no meta |
| page05-unclog-sink.html | 200 | How to Unclog a Kitchen Sink | Knox Demand | How to Unclog a Kitchen Sink | N | FAQPage | meta tag malformed; no meta |
| page06-electrical.html | 200 | How to Fix a Tripped Breaker | Knox Demand | How to Fix a Tripped Breaker | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page07-toilet.html | 200 | How to Fix a Running Toilet | Knox Demand | How to Fix a Running Toilet | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page09-hvac-system.html | 200 | How to Maintain Your HVAC System | Knox Demand | How to Maintain Your HVAC System | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page10-roof-gut.html | 200 | How to Inspect Your Roof & Gutters | Knox Demand | How to Inspect Your Roof & Gutters | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page11-lawn.html | 200 | How to Maintain Your Lawn & Yard | Knox Demand | How to Maintain Your Lawn & Yard | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page12-pests.html | 200 | How to Handle Pests & Animals | Knox Demand | How to Handle Pests & Animals | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page13-safety.html | 200 | How to Check Smoke & CO Detectors | Knox Demand | How to Check Smoke & CO Detectors | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page14-paint.html | 200 | How to Refresh a Room with Paint | Knox Demand | How to Refresh a Room with Paint | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page15-checklist.html | 200 | How to Build a Home Maintenance Checklist | Knox Demand | How to Build a Home Maintenance Checklist | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page16-pipe.html | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | How to Fix a Leaky Pipe Under the Sink | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page17-bathroom-sink.html | 200 | How to Fix a Clogged Bathroom Sink | Knox Demand | How to Fix a Clogged Bathroom Sink | N | FAQPage | meta tag malformed; no meta; schema URL doubled |
| page18-winterize.html | 200 | How to Winterize Your Home | Knox Demand | How to Winterize Your Home | Y | FAQPage | schema URL doubled |
| page19-bed-bug-bites.html | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to Get Rid of Bed Bugs — Complete Guide 2026 | Y | Article | schema URL doubled |
| page19-garden-bed.html | 200 | How to Build a Raised Garden Bed — DIY Guide | How to Build a Raised Garden Bed | Y | Article | schema URL doubled |
| page20-toddler-bed.html | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed | Y | Article | schema URL doubled; title 61 chars |
| page21-mattress.html | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | How to Choose the Right Mattress & Sizes | Y | Article | schema URL doubled |
| page153/155/157/159/161/163/165/167/169/171/214/216/218/220/222/224/226/228/230/232 (20 DIY pages) | 200 | 'Home Diy — Knox Demand Guide' (28) | same | Y (92-98 chars) | Article | title 28 chars; 12 metas 92-98 chars |

## search-index.json

- 692 entries, 692 unique slugs, all HTTP 200 and returning distinct pages.
- No internal links from live pages point to a non-indexed slug (0).
- 1,871 slug candidates in all_content_slugs.txt / 472 root page files are not in the index; all return the homepage fallback, so they are not live pages.
- Index is complete for live URLs, but it includes 236 exact-duplicate pages and 670 thin pages.

## Recommendation order

1. Consolidate/remove the 670 thin pages (236 exact duplicates). Keep the 22 unique-content pages.
2. Fix the meta template (`<` missing) and the doubled-domain URL template; add BreadcrumbList + Organization site-wide.
3. Fix nav host to the current deployment (5cd66aa1) or use relative links.
4. Add a real sitemap.xml and robots.txt; disable the catch-all or serve 404 for unknown paths.
5. Fix the 20 duplicate DIY titles and 12 short metas.

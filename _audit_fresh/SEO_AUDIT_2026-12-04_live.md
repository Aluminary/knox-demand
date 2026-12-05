# Knox Demand — Live SEO Audit (2026-12-04)

**URL:** https://5cd66aa1.knox-demand.pages.dev  
**Scope:** 693 live HTML pages (692 in search-index.json + `search.html`), plus catch-all / robots / sitemap behavior and search-index coverage.  
**Method:** Fresh HTTP audit of every slug in live `search-index.json`, plus direct probes for redirects, headers, and orphan files. Full per-page CSV: `_audit_fresh/audit.csv` (692 rows).

## Verdict

All 693 final pages serve **200**, and all have a title and valid JSON-LD. But the site is **explicitly de-indexed**: every 200 response carries `x-robots-tag: noindex`. The 692 indexed `.html` slugs **308-redirect** to extensionless URLs (which are the real 200s), and `/search.html` is live but missing from `search-index.json`. 15 pages have a broken `<meta>` description tag, 18 pages contain malformed double-host JSON-LD URLs, 12 FAQPage blocks have no `mainEntity`, and 675 Article blocks all lack `image` (670 also lack `datePublished`/`mainEntityOfPage`).

## Check summary

| Check | Result |
|---|---|
| Pages audited | 693 (692 indexed + `search.html`) |
| HTTP 200 at final URL | 693/693 |
| Indexed `.html` slug returns 200 directly | 0/692 (all 308 → extensionless) |
| `x-robots-tag: noindex` on 200 HTML | 693/693 (0 indexable) |
| Title present | 693/693 |
| Exactly one H1 | 692/693 (`search.html` has 0) |
| Valid meta description | 678/693 (15 broken/absent) |
| Meta 150–160 chars | 3/693 (page19 156, page20 154, page21 150) |
| Valid JSON-LD JSON | 693/693 (0 invalid blocks) |
| Root schema types | 675 Article, 17 FAQPage, 1 SearchPage |
| Article with `image` | 0/675 |
| Article with `datePublished` + `mainEntityOfPage` | 5/675 (index + 4 newer guides; all malformed URLs) |
| FAQPage with real Q&A | 5/17 (12 empty) |
| JSON-LD double-host URL bug | 18/693 |
| Canonical tag | 0/693 |
| In `search-index.json` | 692/693 (`search.html` missing) |
| Sitemap / robots.txt | Invalid — both return the 7,188-byte homepage HTML |
| Unique titles / 692 pages | 75 |

## Pages failing an on-page check (22 unique)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `index.html` | 308→200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | OK (145) | Organization + Article (6) | JSON_URL_BUG |
| `page01-afford.html` | 308→200 | How Much House Can I Afford? \| Knox Demand | 1 — How Much House Can I Afford? | MISSING (broken `<meta>`) | FAQPage (2 Q&A) | NO_META |
| `page02-preapproval.html` | 308→200 | What Is Mortgage Pre-Approval? \| Knox Demand | 1 — What Is Mortgage Pre-Approval? | MISSING (broken `<meta>`) | FAQPage (2 Q&A) | NO_META |
| `page03-leaky-faucet.html` | 308→200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | 1 — How to Fix a Leaky Kitchen Faucet | MISSING (broken `<meta>`) | FAQPage (2 Q&A) | NO_META |
| `page05-unclog-sink.html` | 308→200 | How to Unclog a Kitchen Sink \| Knox Demand | 1 — How to Unclog a Kitchen Sink | MISSING (broken `<meta>`) | FAQPage (2 Q&A) | NO_META |
| `page06-electrical.html` | 308→200 | How to Fix a Tripped Breaker \| Knox Demand | 1 — How to Fix a Tripped Breaker | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page07-toilet.html` | 308→200 | How to Fix a Running Toilet \| Knox Demand | 1 — How to Fix a Running Toilet | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page09-hvac-system.html` | 308→200 | How to Maintain Your HVAC System \| Knox Demand | 1 — How to Maintain Your HVAC System | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page10-roof-gut.html` | 308→200 | How to Inspect Your Roof & Gutters \| Knox Demand | 1 — How to Inspect Your Roof & Gutters | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page11-lawn.html` | 308→200 | How to Maintain Your Lawn & Yard \| Knox Demand | 1 — How to Maintain Your Lawn & Yard | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page12-pests.html` | 308→200 | How to Handle Pests & Animals \| Knox Demand | 1 — How to Handle Pests & Animals | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page13-safety.html` | 308→200 | How to Check Smoke & CO Detectors \| Knox Demand | 1 — How to Check Smoke & CO Detectors | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page14-paint.html` | 308→200 | How to Refresh a Room with Paint \| Knox Demand | 1 — How to Refresh a Room with Paint | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page15-checklist.html` | 308→200 | How to Build a Home Maintenance Checklist \| Knox Demand | 1 — How to Build a Home Maintenance Checklist | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page16-pipe.html` | 308→200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | 1 — How to Fix a Leaky Pipe Under the Sink | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page17-bathroom-sink.html` | 308→200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | 1 — How to Fix a Clogged Bathroom Sink | MISSING (broken `<meta>`) | FAQPage (0 Q&A) | NO_META; JSON_URL_BUG |
| `page18-winterize.html` | 308→200 | How to Winterize Your Home \| Knox Demand | 1 — How to Winterize Your Home | OK (119) | FAQPage (0 Q&A) | JSON_URL_BUG |
| `page19-bed-bug-bites.html` | 308→200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | 1 — How to Get Rid of Bed Bugs — Complete Guide 2026 | OK (156) | Article (7 fields) | JSON_URL_BUG |
| `page19-garden-bed.html` | 308→200 | How to Build a Raised Garden Bed — DIY Guide | 1 — How to Build a Raised Garden Bed | OK (132) | Article (7 fields) | JSON_URL_BUG |
| `page20-toddler-bed.html` | 308→200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 1 — How to Choose the Right Bed Frame & Toddler Bed | OK (154) | Article (7 fields) | JSON_URL_BUG |
| `page21-mattress.html` | 308→200 | How to Choose the Right Mattress & Sizes — Knox Demand | 1 — How to Choose the Right Mattress & Sizes | OK (150) | Article (7 fields) | JSON_URL_BUG |
| `search.html` | 308→200 | Search — Knox Demand | 0 — — | OK (84) | SearchPage | NO_H1; JSON_URL_BUG; NOT_IN_INDEX |

The other **671 pages** pass the structural checks (692 − 21): `page04-hvac-filter.html` (FAQPage, 2 Q&A) and 670 templated Article pages. Those 670 Articles are valid JSON-LD but all lack `image`; 670 lack `datePublished`/`mainEntityOfPage`. They still carry the systemic issues below.

## Search-index coverage

| Scope | Pages | In index | Missing |
|---|---|---|---|
| Live indexed HTML | 692 | 692 | 0 |
| Live HTML total | 693 | 692 | 1 (`search.html`) |
| Indexed `.html` slugs that resolve directly | 0/692 | — | all 308 → extensionless |
| Repo HTML orphans not deployed | 13 | — | return the 7,188-byte homepage with 200 (soft 404) |

The live `search-index.json` contains 692 pages. Every one is a real page, but every one is referenced by its `.html` form, which 308-redirects to the extensionless canonical URL. `/search` is a real page (200, SearchPage, malformed URL) but is absent from the index. The 13 orphan HTML files in the repo (`about.html`, `glossary.html`, `page08-electrical.html`, the `page500/501...html.html` files, etc.) are not deployed; requesting them returns the homepage with 200.

## Systemic issues

1. **Site-wide `x-robots-tag: noindex`** — present on `/`, every article, `/search`, `/sitemap.xml`, `/robots.txt`, and the catch-all. This alone prevents indexing. Remove it at the edge (Cloudflare Transform Rule/Worker) before anything else.
2. **No valid robots.txt or sitemap.xml** — both return the 7,188-byte homepage HTML with 200 and `noindex`. There is no XML sitemap and no robots directives.
3. **Catch-all returns homepage 200** — `/nonexistent-xyz-123.html`, `/about.html`, `/style.css`, etc. all return the 7,188-byte homepage with 200. No 404, so soft 404s and broken assets are invisible to status checks.
4. **`.html` URLs 308-redirect to extensionless** — 692/692 indexed slugs. The search index and internal links use `.html`; the live canonical URLs are extensionless. Pick one form and update the index/links.
5. **Malformed base-URL variable** — 18 pages embed `https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/...` in JSON-LD `@id`, `url`, `logo`, and `mainEntityOfPage`. This covers `index.html`, page06–21, and `search.html`.
6. **Incomplete schema templates** — all 675 Article blocks lack `image`; 670 also lack `datePublished`/`mainEntityOfPage`; 12 FAQPage blocks have no `mainEntity` (empty FAQ). Only `page04-hvac-filter.html` has a complete, valid FAQ schema (2 Q&A) and passes the structural checks.
7. **Title duplication** — 692 pages have only 75 unique titles. 670 pages share one of 53 templated titles (e.g., 40 pages say “Home Hvac Repair — Knox Demand Guide”), a duplicate-title/cannibalization risk.
8. **Stale deployment** — live homepage is 7,188 B vs repo `index.html` 13,443 B (content 14,098 B); live page01 is 6,142 B vs repo 9,742 B. HEAD is `452da8a9` (2026-12-02), but the live build is older; the live build also still has the broken meta tags. A redeploy is required for repo fixes to take effect.

## Recommended order

1. Remove the edge `noindex` header; verify with `curl -I` that it is gone.
2. Fix the 15 broken `<meta>` tags (missing `<meta` opening) and add canonical + `index, follow` to every page.
3. Replace the malformed base-URL variable in the template (18 pages).
4. Add `image`, `datePublished`, `dateModified`, `author`, `mainEntityOfPage` to Article schema; populate the 12 empty FAQPage blocks or remove the type.
5. Add a real `sitemap.xml` (692–693 absolute URLs, extensionless canonical form) and `robots.txt`; deploy them as static files.
6. Add an H1 to `search.html` and either index it deliberately or noindex it; remove/redirect the 13 orphan HTML paths with a real 404.
7. Fix the 308 `.html` → extensionless mismatch: regenerate `search-index.json` and internal links to the extensionless canonical URLs (or force `.html` and stop redirecting).
8. Redeploy HEAD, regenerate the search index, and re-run this audit.
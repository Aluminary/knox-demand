# Knox Demand — SEO Audit (Production apex)

**URL:** https://knox-demand.pages.dev  
**Run:** 2026-12-06 13:25 ET  
**Scope:** 700 URLs (live search-index slugs + core pages missing from the index)  
**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD validity, canonical, X-Robots-Tag)

> **Live production.** The apex is indexable (no `X-Robots-Tag`). The biggest issue is canonicals: 691/700 point to the old deployment `3cae537a`, 8 have none, and only `/page12-pests` points to the apex.

## Summary

| Check | Result |
|---|---|
| URLs audited | 700 |
| HTTP 200 | 700/700 |
| Content-check OK | 660/700 |
| `X-Robots-Tag: noindex` | 0/700 |
| Missing meta description | 0 |
| Title >60 chars | 33 |
| Missing H1 | 0 |
| Multiple H1s | 2 |
| Missing/invalid JSON-LD | 5 |
| Soft 404 (200 homepage body) | 3 |
| Missing canonical | 8 |
| Canonical to old deployment `3cae537a` | 691 |
| Not in `search-index.json` | 8 |
| Duplicate title groups / pages | 2 / 14 |

## Content issues (40 pages)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `/` | 200 | Knox Demand \| Home Repair, Plumbing, HVAC & More for Old Houses | Every home question, answered. | 169 chars | OK 2; 2/2 valid; Organization, FAQPage | title 63>60; no canonical |
| `/about` | 200 | About Knox Demand \| Homeowner Guides & Maintenance | About Knox Demand \| Homeowner Guides & Maintenance | 106 chars | none | no/invalid JSON-LD; not in search-index; no canonical |
| `/browse` | 200 | Browse All Guides \| Knox Demand | Browse All 694 Guides | 185 chars | none | no/invalid JSON-LD; not in search-index; no canonical |
| `/glossary` | 200 | Glossary \| Knox Demand | Glossary: Home Repair Terms | 133 chars | none | no/invalid JSON-LD; not in search-index; no canonical |
| `/page02-preapproval` | 200 | 02 preapproval \| Knox Demand | Mortgage Pre-Approval | 140 chars | OK 1; 1/1 valid; FAQPage | 2 H1s; canonical -> old deployment 3cae537a |
| `/page08-electrical` | 200 | How to Fix a Tripped Circuit Breaker \| Knox Demand | How to Fix a Tripped Circuit Breaker | 93 chars | none | no/invalid JSON-LD; not in search-index; canonical -> old deployment 3cae537a |
| `/page102_plumbing-repair-plumbing-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 128 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page104_plumbing-repair-plumbing-repair-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 136 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page106_plumbing-repair-plumbing-repair-tips` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page108_plumbing-repair-plumbing-repairs` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 129 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page110_plumbing-repair-plumbing-repair-checklist` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 138 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page112_plumbing-repair-plumbing-home-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page114_plumbing-repair-plumbing-repair-guide` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 134 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page116_plumbing-repair-plumbing-repair-cost` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page118_plumbing-repair-plumbing-repair-services` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page12-pests` | 200 | How to Handle 12 Common Home Pests \| Knox Demand | How to Handle 12 Common Home Pests | 160 chars | none | no/invalid JSON-LD |
| `/page120_plumbing-repair-plumbing-repairs-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page142_home-improvement-home-improvement-checklist` | 200 | 142 home improvement home improvement checklist \| Knox Demand | 142 home improvement home improvement checklist | 128 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page156_home-repair-services-home-repair-services-near-me` | 200 | 156 home repair services home repair services near me \| Knox Demand | 156 home repair services home repair services near me | 134 chars | OK 1; 1/1 valid; Article | title 67>60; canonical -> old deployment 3cae537a |
| `/page158_home-repair-services-home-repair-services-tips` | 200 | 158 home repair services home repair services tips \| Knox Demand | 158 home repair services home repair services tips | 131 chars | OK 1; 1/1 valid; Article | title 64>60; canonical -> old deployment 3cae537a |
| `/page160_home-repair-services-home-repair-services-and-repairs` | 200 | 160 home repair services home repair services and repairs \| Knox Demand | 160 home repair services home repair services and repairs | 138 chars | OK 1; 1/1 valid; Article | title 71>60; canonical -> old deployment 3cae537a |
| `/page162_home-repair-services-home-repair-services-near-me` | 200 | 162 home repair services home repair services near me \| Knox Demand | 162 home repair services home repair services near me | 134 chars | OK 1; 1/1 valid; Article | title 67>60; canonical -> old deployment 3cae537a |
| `/page164_home-repair-services-home-repair-services-companies` | 200 | 164 home repair services home repair services companies \| Knox Demand | 164 home repair services home repair services companies | 136 chars | OK 1; 1/1 valid; Article | title 69>60; canonical -> old deployment 3cae537a |
| `/page166_home-repair-services-home-repair-services-cities` | 200 | 166 home repair services home repair services cities \| Knox Demand | 166 home repair services home repair services cities | 133 chars | OK 1; 1/1 valid; Article | title 66>60; canonical -> old deployment 3cae537a |
| `/page168_home-repair-services-home-repair-services-providers` | 200 | 168 home repair services home repair services providers \| Knox Demand | 168 home repair services home repair services providers | 136 chars | OK 1; 1/1 valid; Article | title 69>60; canonical -> old deployment 3cae537a |
| `/page170_home-repair-services-home-repair-services-nationwide` | 200 | 170 home repair services home repair services nationwide \| Knox Demand | 170 home repair services home repair services nationwide | 137 chars | OK 1; 1/1 valid; Article | title 70>60; canonical -> old deployment 3cae537a |
| `/page172_home-repair-services-home-repair-services-by-city` | 200 | 172 home repair services home repair services by city \| Knox Demand | 172 home repair services home repair services by city | 134 chars | OK 1; 1/1 valid; Article | title 67>60; canonical -> old deployment 3cae537a |
| `/page174_home-repair-services-home-repair-services-for-seniors` | 200 | 174 home repair services home repair services for seniors \| Knox Demand | 174 home repair services home repair services for seniors | 138 chars | OK 1; 1/1 valid; Article | title 71>60; canonical -> old deployment 3cae537a |
| `/page178_local-home-repairs-local-home-repair-near-me` | 200 | 178 local home repairs local home repair near me \| Knox Demand | 178 local home repairs local home repair near me | 129 chars | OK 1; 1/1 valid; Article | title 62>60; canonical -> old deployment 3cae537a |
| `/page181_home-improvement-home-improvement-checklist` | 200 | 181 home improvement home improvement checklist \| Knox Demand | 181 home improvement home improvement checklist | 128 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page184_local-home-repairs-local-home-repair-checklist` | 200 | 184 local home repairs local home repair checklist \| Knox Demand | 184 local home repairs local home repair checklist | 131 chars | OK 1; 1/1 valid; Article | title 64>60; canonical -> old deployment 3cae537a |
| `/page19-bed-bug-bites` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 \| Knox Demand | How to Get Rid of Bed Bugs — Complete Guide 2026 | 156 chars | OK 1; 1/1 valid; Article | title 62>60; canonical -> old deployment 3cae537a |
| `/page192_local-home-repairs-local-home-repair-services` | 200 | 192 local home repairs local home repair services \| Knox Demand | 192 local home repairs local home repair services | 130 chars | OK 1; 1/1 valid; Article | title 63>60; canonical -> old deployment 3cae537a |
| `/page194_local-home-repairs-local-home-repairs-near-me` | 200 | 194 local home repairs local home repairs near me \| Knox Demand | 194 local home repairs local home repairs near me | 130 chars | OK 1; 1/1 valid; Article | title 63>60; canonical -> old deployment 3cae537a |
| `/page20-toddler-bed` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 154 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page242_home-improvement-home-improvement-checklist` | 200 | 242 home improvement home improvement checklist \| Knox Demand | 242 home improvement home improvement checklist | 128 chars | OK 1; 1/1 valid; Article | title 61>60; canonical -> old deployment 3cae537a |
| `/page500-story-home-journey` | 200 | Knox Demand \| Home Repair, Plumbing, HVAC & More for Old Houses | Every home question, answered. | 169 chars | OK 2; 2/2 valid; Organization, FAQPage | soft 404 (homepage body); title 63>60; not in search-index; no canonical |
| `/page501-story-home-fixes-planting` | 200 | Knox Demand \| Home Repair, Plumbing, HVAC & More for Old Houses | Every home question, answered. | 169 chars | OK 2; 2/2 valid; Organization, FAQPage | soft 404 (homepage body); title 63>60; not in search-index; no canonical |
| `/privacy` | 200 | Knox Demand \| Home Repair, Plumbing, HVAC & More for Old Houses | Every home question, answered. | 169 chars | OK 2; 2/2 valid; Organization, FAQPage | soft 404 (homepage body); title 63>60; not in search-index; no canonical |
| `/search` | 200 | Search — Knox Demand | Knox Demand | 84 chars | OK 1; 1/1 valid; SearchPage | 2 H1s; not in search-index; no canonical |

## Search-index check

- `search-index.json`: 692 entries represented; 8 page slugs missing.
- Missing: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy`, `/search`.
- All 700 HTTP-200 URLs were checked; every indexed URL returns 200.

## Infrastructure

| URL | HTTP | Content-Type | Size | Status |
|---|---|---|---|---|
| `/sitemap.xml` | 200 | application/xml | 151,005 bytes | Valid XML sitemap |
| `/robots.txt` | 200 | text/plain | 1,539 bytes | Valid robots.txt |
| `/search-index.json` | 200 | application/json | 692 entries | Valid |
| every HTML response | 200 | text/html | — | No noindex header |

## Notes

- 33 titles exceed 60 chars (including `/` at 63 and page500/page501/privacy at 63).
- 5 pages have no JSON-LD: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page12-pests`.
- 3 pages are soft 404s: `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy` (they serve the homepage body).
- `/page02-preapproval` and `/search` have two H1s.
- 691/700 canonicals point to the old deployment `3cae537a`; 8 have none; 1 points to the apex. This is the biggest remaining production issue.
- 2 duplicate-title groups: 4x the homepage title and 10x `Home Plumbing Repair Repair — Knox Demand Guide | Knox Demand`.
- 8 pages are missing from `search-index.json`: the same 8 not crawled by the index.

**Full data:** `_audit_apex_fresh_202612052345.csv` (700 rows, columns: path, url, http, title, h1, meta, schema, canonical, x_robots, status, issues).
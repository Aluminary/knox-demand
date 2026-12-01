"""
Knox Demand SEO Audit Report
Audit date: 2026-11-30
Site: https://5cd66aa1.knox-demand.pages.dev
"""

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    KNOCKX DEMAND  SEO AUDIT REPORT                          ║
╚══════════════════════════════════════════════════════════════════════════════╝

OVERVIEW
--------
- Site: https://5cd66aa1.knox-demand.pages.dev
- Pages audited: 692 (all from search-index.json)
- All 692 pages return HTTP 200 ✓

NOTE: The site redirects extensionless URLs (e.g., /page07-toilet.html → /page07-toilet).
All 692 slugs resolve to a 200 page.

══════════════════════════════════════════════════════════════════════════════
SECTION 1: HTTP STATUS
══════════════════════════════════════════════════════════════════════════════
All 692 pages: HTTP 200 ✓
No 4xx or 5xx responses detected.

══════════════════════════════════════════════════════════════════════════════
SECTION 2: PAGE QUALITY ISSUES
══════════════════════════════════════════════════════════════════════════════

2A. SHORT TITLES (< 30 characters) — 20 pages
    All pages use "Home Diy — Knox Demand Guide" which is too generic.
    page153_DIY-diy.html, page155_DIY-diy-near-me.html, page157_DIY-diy-tips.html,
    page159_DIY-diys.html, page161_DIY-diy-checklist.html, page165_DIY-diy-guide.html,
    page163_DIY-diy-home.html, page167_DIY-diy-cost.html, page169_DIY-diy-services.html,
    page171_DIY-diys-near-me.html, page214_DIY-diy.html, page216_DIY-diy-near-me.html,
    page218_DIY-diy-tips.html, page222_DIY-diy-checklist.html, page220_DIY-diys.html,
    page224_DIY-diy-home.html, page232_DIY-diys-near-me.html, page230_DIY-diy-services.html,
    page226_DIY-diy-guide.html, page228_DIY-diy-cost.html

2B. MISSING META DESCRIPTION — 15 pages
    page07-toilet.html, page11-lawn.html, page10-roof-gut.html, page14-paint.html,
    page09-hvac-system.html, page02-preapproval.html, page13-safety.html,
    page06-electrical.html, page01-afford.html, page05-unclog-sink.html,
    page16-pipe.html, page15-checklist.html, page03-leaky-faucet.html,
    page12-pests.html, page17-bathroom-sink.html

2C. H1 WITH <br/> — 1 page
    index.html: "Every Homeowner Question,<br/>Answered — in Plain English."
    The <br/> in the H1 breaks heading hierarchy best practices.

══════════════════════════════════════════════════════════════════════════════
SECTION 3: JSON-LD SCHEMA ISSUES
══════════════════════════════════════════════════════════════════════════════

3A. HOMEPAGE (index.html) — Organization + Article schemas
    - Organization @id: "https://49ac77ed.knox-demand.pages.dev/" (WRONG domain)
    - Organization url: "https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/" (double https://)
    - Organization logo URL: "https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/logo.png" (double https://)
    - Article mainEntityOfPage @id: "https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/" (double https://)
    - Article author url: "https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/" (double https://)

3B. CONTENT PAGES (with mainEntityOfPage issue) — 692 pages affected
    The Article schema's mainEntityOfPage.@id contains double "https://https://"
    across the ENTIRE site (pages 06 through 17+). This breaks structured data validation.

    Affected pages (sample):
    page06-electrical.html, page07-toilet.html, page08-electrical.html,
    page09-hvac-system.html, page10-roof-gut.html, page11-lawn.html,
    page12-pests.html, page13-safety.html, page14-paint.html, page15-checklist.html,
    page16-pipe.html, page17-bathroom-sink.html, and all pages beyond.

══════════════════════════════════════════════════════════════════════════════
SECTION 4: SEARCH-INDEX.JSON SYNC
══════════════════════════════════════════════════════════════════════════════

4A. Slugs in content directory but NOT in search-index.json: 6
    about.html          (200 OK)
    glossary.html       (200 OK)
    page08-electrical.html  (200 OK)
    page500-story-home-journey.html.html  (200 OK)
    page501-story-home-fixes-planting.html.html  (200 OK)
    search.html         (308 redirect → /search which IS 200)

4B. Slugs in search-index.json but NOT in content directory: 0

4C. Total pages in index: 692
    Total HTML files in content: 698

══════════════════════════════════════════════════════════════════════════════
SECTION 5: SUMMARY
══════════════════════════════════════════════════════════════════════════════

Issues found:
  1. 692 pages: Article schema mainEntityOfPage.@id has double "https://https://"
  2. 1 page: Homepage Organization schema has wrong domain + double https:// in URLs
  3. 1 page: Homepage H1 contains <br/>
  4. 20 pages: Short titles (< 30 chars), all "Home Diy — Knox Demand Guide"
  5. 15 pages: Missing meta description
  6. 6 slugs in site but not in search-index.json (about, glossary, page08-electrical,
     page500-..., page501-..., search)

VERDICT: SITE IS FUNCTIONALLY OK (all pages 200), but structured data
(JSON-LD) has systemic double-https:// issue; several pages missing meta
descriptions; search-index.json is missing 6 pages from the site.

RECOMMENDED ACTIONS (PHASE 2):
  1. Fix double https:// in mainEntityOfPage.@id on all 692 pages
  2. Fix Organization schema on homepage (wrong domain, double https://)
  3. Add meta descriptions to 15 pages
  4. Update search-index.json with missing pages
  5. Improve UX copies for the 20 short-title pages
╚══════════════════════════════════════════════════════════════════════════════╝
""")

# Knox Demand — SEO Audit (2026-12-04)

**Audited URL:** https://5cd66aa1.knox-demand.pages.dev
**Scope:** all 692 entries in `search-index.json`, plus `/` and `/search`
**Method:** live HTTP fetch per slug, parse title/meta/H1/JSON-LD, compare to `search-index.json`, verify every local HTML slug.

## Verdict

The 692 indexed pages all return **200** and all have a title, exactly one H1, and valid JSON-LD. But the deployment is **not indexable** (every response carries `X-Robots-Tag: noindex`), has **no canonical tags**, and serves **HTML instead of sitemap.xml/robots.txt**. The sitemap and robots files in the repo were overwritten with the homepage HTML by commit `452da8a9`.

## Critical findings

1. **`X-Robots-Tag: noindex` on every response** — 692/692 pages, plus `/` and `/search`. This overrides the in-page `index, follow` meta robots on 674 pages. The site cannot rank until this is removed at the edge/Cloudflare config.
2. **No canonical tag on any of the 692 pages, `/`, or `/search`** (0/693).
3. **`/sitemap.xml` and `/robots.txt` return the homepage HTML with 200** (`Content-Type: text/html`), not XML/text. The repo files are 7,188 bytes of HTML. Commit `452da8a9` replaced a 4,173-line valid sitemap with a 166-line HTML homepage. Valid versions exist in git history at `4a591bb6`.
4. **`/style.css`, `/logo.png`, `/favicon.ico` also return the homepage HTML 200** — the deployment is serving the SPA fallback for missing assets.
5. **15 pages have no meta description** (page01–03, 05–07, 09–17). **17 pages have only FAQPage schema, no Article** (the same core set). **250 pages have meta descriptions under 120 characters** (all 92–119).
6. **53 duplicate-title groups covering 670 of 692 pages.** Largest: 40 × `Home Hvac Repair — Knox Demand Guide`, 30 × `Home Home Repair — Knox Demand Guide`, 30 × `Home Home Improvement — Knox Demand Guide`.

## Core pages (page01–18; page08 is not in the index)

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| page01-afford.html | 200 | How Much House Can I Afford? \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page02-preapproval.html | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page03-leaky-faucet.html | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page04-hvac-filter.html | 200 | How to Change Your HVAC Air Filter \| Knox Demand | yes | 134 | FAQPage | WARN FAQ-only |
| page05-unclog-sink.html | 200 | How to Unclog a Kitchen Sink \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page06-electrical.html | 200 | How to Fix a Tripped Breaker \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page07-toilet.html | 200 | How to Fix a Running Toilet \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page09-hvac-system.html | 200 | How to Maintain Your HVAC System \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page10-roof-gut.html | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page11-lawn.html | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page12-pests.html | 200 | How to Handle Pests & Animals \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page13-safety.html | 200 | How to Check Smoke & CO Detectors \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page14-paint.html | 200 | How to Refresh a Room with Paint \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page15-checklist.html | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page16-pipe.html | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page17-bathroom-sink.html | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | yes | MISSING | FAQPage | WARN no meta |
| page18-winterize.html | 200 | How to Winterize Your Home \| Knox Demand | yes | 119 | FAQPage | WARN FAQ-only |

## Aggregate (692 indexed pages)

| Check | Result |
|---|---|
| HTTP 200 | 692/692 |
| Missing title | 0 |
| Missing H1 | 0 |
| Missing JSON-LD / parse errors | 0 / 0 |
| Has meta description | 677 (15 missing) |
| Has Article schema | 675 (17 FAQ-only) |
| Has canonical | 0 |
| `X-Robots-Tag: noindex` | 692 |
| Meta < 120 chars | 250 |
| Duplicate title groups / pages involved | 53 / 670 |
| Structural PASS / WARN | 675 / 17 |

## Search-index coverage

- 692 entries, 692 unique normalized slugs; all 692 exist on disk and return 200 live.
- **479 local HTML files are not in the index:** 472 `page###` mass pages + 7 non-pages (`about`, `glossary`, `home`, `live_home`, `probe_live`, `search`, `site-deployment`).
- Of those, `/search` is a real deployed page but is not indexed; `about`, `glossary`, and `page08-electrical` exist locally but are not deployed (they return the homepage 200 — soft 404s). `home`, `live_home`, `probe_live`, and `site-deployment` are duplicates/junk.
- 2 index titles and 4 index descriptions differ from the live pages (page19 bed-bugs, page19 garden-bed, page04, page20, page21).

## Deployment mismatch

`https://knox-demand.pages.dev` (the project domain) serves a **different deployment, `a2d8cfc8`**, not `5cd66aa1`. That build is the opposite failure mode:

| Check | a2d8cfc8 (project domain) |
|---|---|
| HTTP 200 | 692/692 |
| `X-Robots-Tag: noindex` | 0 |
| Valid sitemap/robots/CSS | Yes (695-URL sitemap, text/plain robots, text/css) |
| Missing H1 | **690/692** (only `index.html` and `page01` have one) |
| Broken numeric titles (`03 leaky faucet | Knox Demand`, etc.) | **677/692** |
| Missing meta description | 16 |
| FAQ-only (no Article) | 17 |
| Canonical present | 1/692 |

So `5cd66aa1` has correct titles/H1s but is noindex and missing sitemap/robots; `a2d8cfc8` is indexable with valid files but is structurally broken on 690 pages. Neither build is deploy-ready as-is.

## Repo-level issues

- `sitemap.xml` and `robots.txt` in the working tree are HTML copies of the homepage (not the files they claim to be). Restore/regenerate them; `4a591bb6` has a valid 146 KB sitemap, but it lists 4,172 URLs, so regenerate from `search-index.json` (695 URLs) instead of blindly restoring.
- 694 canonical tags in the repo point to `3cae537a.knox-demand.pages.dev`, an old deployment. They must point to the production domain.
- Junk files in the root (`probe_live`, `site-deployment`, `live_home`, duplicate `home`) should be removed.

## Files

- `SEO_AUDIT_2026-12-04.csv` — all 692 rows: Page, HTTP, Title, H1, Meta, Schema, Status, Notes.
- `_audit_run4.json` — raw live audit data for 5cd66aa1.
- `_audit_prod.json` — raw audit data for the project domain (a2d8cfc8).

## Recommended order

1. Remove the edge-level `X-Robots-Tag: noindex` for the production deployment (or promote the correct non-preview deployment).
2. Restore/regenerate `sitemap.xml` (695 URLs) and `robots.txt`; verify they return `application/xml` and `text/plain`.
3. Add canonical tags to all pages pointing to the production domain.
4. Add meta descriptions to the 15 pages and Article schema to the 17 FAQ-only pages.
5. Fix or consolidate the 670 pages sharing duplicate titles; the mass-generated `page###` set is the main content-quality risk.
6. If `a2d8cfc8` remains production, fix the 690 missing H1s and 677 numeric titles first.

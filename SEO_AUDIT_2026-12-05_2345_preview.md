# Knox Demand — SEO Audit (Preview 5cd66aa1)

**URL:** https://5cd66aa1.knox-demand.pages.dev  
**Run:** 2026-12-05 23:45 ET  
**Scope:** 700 URLs (live search-index slugs + /search.html + 7 content pages missing from the index)  
**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD blocks, canonical, X-Robots-Tag)

> **Important:** `5cd66aa1` is a Cloudflare preview/stale deployment, not production. Every response carries `X-Robots-Tag: noindex`, and `/sitemap.xml`, `/robots.txt`, `/style.css` and unknown URLs return the homepage HTML with 200. Production is the apex `https://knox-demand.pages.dev` (no noindex header). See the production report for the live-site audit.

## Summary

| Check | Result |
|---|---|
| URLs audited | 700 |
| HTTP 200 | 700/700 |
| Content-check OK (excluding sitewide noindex) | 676/700 |
| `X-Robots-Tag: noindex` | 700/700 |
| Missing meta description | 15 |
| Title >60 chars | 1 |
| Missing H1 | 1 |
| Multiple H1s | 0 |
| Missing/invalid JSON-LD | 0 |
| Soft 404 (200 homepage body) | 7 |
| Missing canonical | 700 |
| Not in `search-index.json` | 8 |
| Duplicate title groups / pages | 54 / 678 |

## Full page table

Page | HTTP | Title | H1 | Meta | Schema | Status
|---|---|---|---|---|---|---|
| `/` | 200 | Knox Demand \| Every Homeowner Question, Answered | Every Homeowner Question, Answered — in Plain English. | 145 chars | OK 2; Organization, Article | OK |
| `/about` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/browse` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/glossary` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/page01-afford` | 200 | How Much House Can I Afford? \| Knox Demand | How Much House Can I Afford? | missing | OK 1; FAQPage | no meta description |
| `/page02-preapproval` | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | What Is Mortgage Pre-Approval? | missing | OK 1; FAQPage | no meta description |
| `/page03-leaky-faucet` | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | How to Fix a Leaky Kitchen Faucet | missing | OK 1; FAQPage | no meta description |
| `/page04-hvac-filter` | 200 | How to Change Your HVAC Air Filter \| Knox Demand | How to Change Your HVAC Air Filter | 134 chars | OK 1; FAQPage | OK |
| `/page05-unclog-sink` | 200 | How to Unclog a Kitchen Sink \| Knox Demand | How to Unclog a Kitchen Sink | missing | OK 1; FAQPage | no meta description |
| `/page06-electrical` | 200 | How to Fix a Tripped Breaker \| Knox Demand | How to Fix a Tripped Breaker | missing | OK 1; FAQPage | no meta description |
| `/page07-toilet` | 200 | How to Fix a Running Toilet \| Knox Demand | How to Fix a Running Toilet | missing | OK 1; FAQPage | no meta description |
| `/page08-electrical` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/page09-hvac-system` | 200 | How to Maintain Your HVAC System \| Knox Demand | How to Maintain Your HVAC System | missing | OK 1; FAQPage | no meta description |
| `/page10-roof-gut` | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | How to Inspect Your Roof & Gutters | missing | OK 1; FAQPage | no meta description |
| `/page100_appliances-appliance-repairs-near-me` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page100_doors-doors-repairs-near-me` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page100_fabric-fabric-repair-services` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page100_home-repair-home-repairs` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 109 chars | OK 1; Article | OK |
| `/page100_stairs-stairs-repairs` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page101_repair-service-repair-service-checklist` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page102_fabric-fabric-repairs-near-me` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page102_home-repair-home-repair-checklist` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page102_plumbing-repair-plumbing-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page102_siding-siding-repair` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page102_stairs-stairs-repair-checklist` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page103_repair-service-repair-home-service` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page104_dry-cleaning-dry-cleaning` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page104_home-repair-home-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page104_plumbing-repair-plumbing-repair-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 136 chars | OK 1; Article | OK |
| `/page104_siding-siding-repair-near-me` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page104_stairs-stairs-home-repair` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page105_repair-service-repair-service-guide` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page106_dry-cleaning-dry-cleaning-near-me` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page106_home-repair-home-repair-guide` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page106_plumbing-repair-plumbing-repair-tips` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page106_siding-siding-repair-tips` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page106_stairs-stairs-repair-guide` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page107_repair-service-repair-service-cost` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page108_dry-cleaning-dry-cleaning-tips` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page108_home-repair-home-repair-cost` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page108_plumbing-repair-plumbing-repairs` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page108_siding-siding-repairs` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page108_stairs-stairs-repair-cost` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page109_repair-service-repair-service-providers` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page11-lawn` | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | How to Maintain Your Lawn & Yard | missing | OK 1; FAQPage | no meta description |
| `/page110_dry-cleaning-dry-cleanings` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page110_home-repair-home-repair-services` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page110_plumbing-repair-plumbing-repair-checklist` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page110_siding-siding-repair-checklist` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page110_stairs-stairs-repair-services` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page111_repair-service-repair-service-near-me` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page112_dry-cleaning-dry-cleaning-checklist` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page112_home-repair-home-repairs-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page112_plumbing-repair-plumbing-home-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page112_siding-siding-home-repair` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page112_stairs-stairs-repairs-near-me` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page113_maintenance-maintenance` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page114_dry-cleaning-dry-cleaning-home-repair` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page114_handyman-services-handyman` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page114_plumbing-repair-plumbing-repair-guide` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page114_railing-railing-repair` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page114_services-service` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 101 chars | OK 1; Article | OK |
| `/page114_siding-siding-repair-guide` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page114_upholstery-upholstery-repair` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page115_maintenance-maintenance-near-me` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page116_dry-cleaning-dry-cleaning-guide` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page116_handyman-services-handyman-near-me` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page116_plumbing-repair-plumbing-repair-cost` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page116_railing-railing-repair-near-me` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page116_services-service-near-me` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 109 chars | OK 1; Article | OK |
| `/page116_siding-siding-repair-cost` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page116_upholstery-upholstery-repair-near-me` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page117_maintenance-maintenance-tips` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page118_dry-cleaning-dry-cleaning-cost` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page118_handyman-services-handyman-tips` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page118_plumbing-repair-plumbing-repair-services` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page118_railing-railing-repair-tips` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page118_services-service-tips` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 106 chars | OK 1; Article | OK |
| `/page118_siding-siding-repair-services` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page118_upholstery-upholstery-repair-tips` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page119_maintenance-maintenance-services` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page12-pests` | 200 | How to Handle Pests & Animals \| Knox Demand | How to Handle Pests & Animals | missing | OK 1; FAQPage | no meta description |
| `/page120_dry-cleaning-dry-cleaning-services` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page120_handyman-services-handymen` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page120_plumbing-repair-plumbing-repairs-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page120_railing-railing-repairs` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page120_services-services` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page120_siding-siding-repairs-near-me` | 200 | Home Siding Repair — Knox Demand Guide | Home Siding Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page120_upholstery-upholstery-repairs` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page121_maintenance-maintenance-checklist` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page122_deck-deck-repair` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page122_dry-cleaning-dry-cleanings-near-me` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | Home Dry Cleaning Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page122_handyman-services-handyman-checklist` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page122_railing-railing-repair-checklist` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page122_services-service-checklist` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page122_upholstery-upholstery-repair-checklist` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 135 chars | OK 1; Article | OK |
| `/page123_maintenance-maintenance-home` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page124_deck-deck-repair-near-me` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page124_handyman-services-handyman-home` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page124_hearing-hearing-repair` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page124_railing-railing-home-repair` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page124_services-service-home` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 106 chars | OK 1; Article | OK |
| `/page124_upholstery-upholstery-home-repair` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page125_maintenance-maintenance-guide` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page126_deck-deck-repair-tips` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page126_handyman-services-handyman-guide` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page126_hearing-hearing-repair-near-me` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page126_railing-railing-repair-guide` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page126_services-service-guide` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page126_upholstery-upholstery-repair-guide` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page127_maintenance-maintenance-cost` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page128_deck-deck-repairs` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page128_handyman-services-handyman-cost` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page128_hearing-hearing-repair-tips` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page128_railing-railing-repair-cost` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page128_services-service-cost` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 106 chars | OK 1; Article | OK |
| `/page128_upholstery-upholstery-repair-cost` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page129_maintenance-maintenance-providers` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page13-safety` | 200 | How to Check Smoke & CO Detectors \| Knox Demand | How to Check Smoke & CO Detectors | missing | OK 1; FAQPage | no meta description |
| `/page130_deck-deck-repair-checklist` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page130_handyman-services-handyman-services` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page130_hearing-hearing-repairs` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page130_railing-railing-repair-services` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page130_services-service-providers` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page130_upholstery-upholstery-repair-services` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page131_maintenance-maintenance-near-me` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page132_deck-deck-home-repair` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page132_handyman-services-handymen-near-me` | 200 | Home Handyman Services — Knox Demand Guide | Home Handyman Services — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page132_hearing-hearing-repair-checklist` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page132_railing-railing-repairs-near-me` | 200 | Home Railing Repair — Knox Demand Guide | Home Railing Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page132_services-service-near-me` | 200 | Home Services — Knox Demand Guide | Home Services — Knox Demand Guide | 109 chars | OK 1; Article | OK |
| `/page132_upholstery-upholstery-repairs-near-me` | 200 | Home Upholstery Repair — Knox Demand Guide | Home Upholstery Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page133_handyman-handyman` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page134_appliances-appliance-repair` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page134_contractors-contractor` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page134_deck-deck-repair-guide` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page134_hearing-hearing-home-repair` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page134_home-improvement-home-improvement` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page134_storage-storage-repair` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page135_handyman-handyman-near-me` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 110 chars | OK 1; Article | OK |
| `/page136_appliances-appliance-repair-near-me` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page136_contractors-contractor-near-me` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page136_deck-deck-repair-cost` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page136_hearing-hearing-repair-guide` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page136_home-improvement-home-improvement-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page136_storage-storage-repair-near-me` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page137_handyman-handyman-tips` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page138_appliances-appliance-repair-tips` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page138_contractors-contractor-tips` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page138_deck-deck-repair-services` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page138_hearing-hearing-repair-cost` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page138_home-improvement-home-improvement-tips` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page138_storage-storage-repair-tips` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page139_handyman-handymen` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page14-paint` | 200 | How to Refresh a Room with Paint \| Knox Demand | How to Refresh a Room with Paint | missing | OK 1; FAQPage | no meta description |
| `/page140_appliances-appliance-repairs` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page140_contractors-contractors` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page140_deck-deck-repairs-near-me` | 200 | Home Deck Repair — Knox Demand Guide | Home Deck Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page140_hearing-hearing-repair-services` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page140_home-improvement-home-improvements` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page140_storage-storage-repairs` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page141_handyman-handyman-checklist` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page142_appliances-appliance-repair-checklist` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page142_contractors-contractor-checklist` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page142_hearing-hearing-repairs-near-me` | 200 | Home Hearing Repair — Knox Demand Guide | Home Hearing Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page142_home-improvement-home-improvement-checklist` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page142_pest_control-pest_control-repair` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page142_storage-storage-repair-checklist` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page143_handyman-handyman-home` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page144_appliances-appliance-home-repair` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page144_contractors-contractor-home` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page144_footwear-footwear-repair` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page144_home-improvement-home-improvement-home` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page144_pest_control-pest_control-repair-near-me` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page144_storage-storage-home-repair` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page145_handyman-handyman-guide` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page146_appliances-appliance-repair-guide` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page146_contractors-contractor-guide` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page146_footwear-footwear-repair-near-me` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page146_home-improvement-home-improvement-guide` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page146_pest_control-pest_control-repair-tips` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page146_storage-storage-repair-guide` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page147_handyman-handyman-cost` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page148_appliances-appliance-repair-cost` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page148_contractors-contractor-cost` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page148_footwear-footwear-repair-tips` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page148_home-improvement-home-improvement-cost` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page148_pest_control-pest_control-repairs` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page148_storage-storage-repair-cost` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page149_handyman-handyman-services` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page15-checklist` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | How to Build a Home Maintenance Checklist | missing | OK 1; FAQPage | no meta description |
| `/page150_appliances-appliance-repair-services` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page150_contractors-contractor-services` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page150_footwear-footwear-repairs` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page150_home-improvement-home-improvement-services` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page150_pest_control-pest_control-repair-checklist` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 139 chars | OK 1; Article | OK |
| `/page150_storage-storage-repair-services` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page151_handyman-handymen-near-me` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 110 chars | OK 1; Article | OK |
| `/page152_appliances-appliance-repairs-near-me` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page152_contractors-contractors-near-me` | 200 | Home Contractors — Knox Demand Guide | Home Contractors — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page152_footwear-footwear-repair-checklist` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page152_home-improvement-home-improvements-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page152_pest_control-pest_control-home-repair` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page152_storage-storage-repairs-near-me` | 200 | Home Storage Repair — Knox Demand Guide | Home Storage Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page153_DIY-diy` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 92 chars | OK 1; Article | OK |
| `/page154_clothing-clothing-repair` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page154_footwear-footwear-home-repair` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page154_home-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page154_home-repair-services-home-repair-services` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page154_pest_control-pest_control-repair-guide` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 135 chars | OK 1; Article | OK |
| `/page154_repair-service-repair-service` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page155_DIY-diy-near-me` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 100 chars | OK 1; Article | OK |
| `/page156_clothing-clothing-repair-near-me` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page156_footwear-footwear-repair-guide` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page156_home-home-repair-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page156_home-repair-services-home-repair-services-near-me` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page156_pest_control-pest_control-repair-cost` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page156_repair-service-repair-service-near-me` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page157_DIY-diy-tips` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page158_clothing-clothing-repair-tips` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page158_footwear-footwear-repair-cost` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page158_home-home-repair-tips` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page158_home-repair-services-home-repair-services-tips` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page158_pest_control-pest_control-repair-services` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page158_repair-service-repair-service-tips` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page159_DIY-diys` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 93 chars | OK 1; Article | OK |
| `/page16-pipe` | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | How to Fix a Leaky Pipe Under the Sink | missing | OK 1; FAQPage | no meta description |
| `/page160_clothing-clothing-repairs` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page160_footwear-footwear-repair-services` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page160_home-home-repairs` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page160_home-repair-services-home-repair-services-and-repairs` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page160_pest_control-pest_control-repairs-near-me` | 200 | Home Pest_Control Repair — Knox Demand Guide | Home Pest_Control Repair — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page160_repair-service-repair-services` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page161_DIY-diy-checklist` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page162_clothing-clothing-repair-checklist` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page162_dryer-dryer-repair` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page162_footwear-footwear-repairs-near-me` | 200 | Home Footwear Repair — Knox Demand Guide | Home Footwear Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page162_home-home-repair-checklist` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page162_home-repair-services-home-repair-services-near-me` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page162_repair-service-repair-service-checklist` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page163_DIY-diy-home` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page164_clothing-clothing-home-repair` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page164_dryer-dryer-repair-near-me` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page164_home-home-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page164_home-repair-services-home-repair-services-companies` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 136 chars | OK 1; Article | OK |
| `/page164_repair-service-repair-home-service` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page164_watch-watch-repair` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page165_DIY-diy-guide` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 98 chars | OK 1; Article | OK |
| `/page166_clothing-clothing-repair-guide` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page166_dryer-dryer-repair-tips` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page166_home-home-repair-guide` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page166_home-repair-services-home-repair-services-cities` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page166_repair-service-repair-service-guide` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page166_watch-watch-repair-near-me` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page167_DIY-diy-cost` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page168_clothing-clothing-repair-cost` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page168_dryer-dryer-repairs` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page168_home-home-repair-cost` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page168_home-repair-services-home-repair-services-providers` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 136 chars | OK 1; Article | OK |
| `/page168_repair-service-repair-service-cost` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page168_watch-watch-repair-tips` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page169_DIY-diy-services` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 101 chars | OK 1; Article | OK |
| `/page17-bathroom-sink` | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | How to Fix a Clogged Bathroom Sink | missing | OK 1; FAQPage | no meta description |
| `/page170_clothing-clothing-repair-services` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page170_dryer-dryer-repair-checklist` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page170_home-home-repair-services` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page170_home-repair-services-home-repair-services-nationwide` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page170_repair-service-repair-service-providers` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page170_watch-watch-repairs` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page171_DIY-diys-near-me` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 101 chars | OK 1; Article | OK |
| `/page172_clothing-clothing-repairs-near-me` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page172_dryer-dryer-home-repair` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page172_home-home-repairs-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page172_home-repair-services-home-repair-services-by-city` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page172_repair-service-repair-service-near-me` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page172_watch-watch-repair-checklist` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page173_home-improvement-home-improvement` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page174_dryer-dryer-repair-guide` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page174_fabric-fabric-repair` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page174_help-help-repair` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page174_home-repair-services-home-repair-services-for-seniors` | 200 | Home Home Repair Services — Knox Demand Guide | Home Home Repair Services — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page174_maintenance-maintenance` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page174_watch-watch-home-repair` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page175_home-improvement-home-improvement-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page176_dryer-dryer-repair-cost` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page176_fabric-fabric-repair-near-me` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page176_help-help-repair-near-me` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page176_local-home-repairs-local-home-repair` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page176_maintenance-maintenance-near-me` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page176_watch-watch-repair-guide` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page177_home-improvement-home-improvement-tips` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page178_dryer-dryer-repair-services` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page178_fabric-fabric-repair-tips` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page178_help-help-repair-tips` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page178_local-home-repairs-local-home-repair-near-me` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page178_maintenance-maintenance-tips` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page178_watch-watch-repair-cost` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page179_home-improvement-home-improvements` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page18-winterize` | 200 | How to Winterize Your Home \| Knox Demand | How to Winterize Your Home | 119 chars | OK 1; FAQPage | OK |
| `/page180_dryer-dryer-repairs-near-me` | 200 | Home Dryer Repair — Knox Demand Guide | Home Dryer Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page180_fabric-fabric-repairs` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page180_help-help-repairs` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page180_local-home-repairs-local-home-repair-tips` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page180_maintenance-maintenance-services` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page180_watch-watch-repair-services` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page181_home-improvement-home-improvement-checklist` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page182_fabric-fabric-repair-checklist` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page182_help-help-repair-checklist` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page182_local-home-repairs-local-home-repairs` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page182_maintenance-maintenance-checklist` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page182_refrigerator-refrigerator-repair` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page182_watch-watch-repairs-near-me` | 200 | Home Watch Repair — Knox Demand Guide | Home Watch Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page183_home-improvement-home-improvement-home` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page184_fabric-fabric-home-repair` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page184_help-help-home-repair` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page184_local-home-repairs-local-home-repair-checklist` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page184_maintenance-maintenance-home` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page184_optical-optical-repair` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page184_refrigerator-refrigerator-repair-near-me` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page185_home-improvement-home-improvement-guide` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page186_fabric-fabric-repair-guide` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page186_help-help-repair-guide` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page186_local-home-repairs-local-home-home-repair` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page186_maintenance-maintenance-guide` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page186_optical-optical-repair-near-me` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page186_refrigerator-refrigerator-repair-tips` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page187_home-improvement-home-improvement-cost` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page188_fabric-fabric-repair-cost` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page188_help-help-repair-cost` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page188_local-home-repairs-local-home-repair-guide` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page188_maintenance-maintenance-cost` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page188_optical-optical-repair-tips` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page188_refrigerator-refrigerator-repairs` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page189_home-improvement-home-improvement-services` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page19-bed-bug-bites` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | How to Get Rid of Bed Bugs — Complete Guide 2026 | 156 chars | OK 1; Article | OK |
| `/page19-garden-bed` | 200 | How to Build a Raised Garden Bed — DIY Guide | How to Build a Raised Garden Bed | 132 chars | OK 1; Article | OK |
| `/page190_fabric-fabric-repair-services` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page190_help-help-repair-services` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page190_local-home-repairs-local-home-repair-cost` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page190_maintenance-maintenance-providers` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page190_optical-optical-repairs` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page190_refrigerator-refrigerator-repair-checklist` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 139 chars | OK 1; Article | OK |
| `/page191_home-improvement-home-improvements-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page192_fabric-fabric-repairs-near-me` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page192_help-help-repairs-near-me` | 200 | Home Help Repair — Knox Demand Guide | Home Help Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page192_local-home-repairs-local-home-repair-services` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page192_maintenance-maintenance-near-me` | 200 | Home Maintenance — Knox Demand Guide | Home Maintenance — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page192_optical-optical-repair-checklist` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page192_refrigerator-refrigerator-home-repair` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page193_home-repair-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page194_fix-fix-repair` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page194_handyman-handyman` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page194_local-home-repairs-local-home-repairs-near-me` | 200 | Home Local Home Repairs — Knox Demand Guide | Home Local Home Repairs — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page194_optical-optical-home-repair` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page194_refrigerator-refrigerator-repair-guide` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 135 chars | OK 1; Article | OK |
| `/page195_home-repair-home-repair-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page196_fix-fix-repair-near-me` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page196_handyman-handyman-near-me` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 110 chars | OK 1; Article | OK |
| `/page196_optical-optical-repair-guide` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page196_refrigerator-refrigerator-repair-cost` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page197_home-repair-home-repair-tips` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page198_fix-fix-repair-tips` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page198_handyman-handyman-tips` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page198_optical-optical-repair-cost` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page198_refrigerator-refrigerator-repair-services` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page199_home-repair-home-repairs` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 109 chars | OK 1; Article | OK |
| `/page20-toddler-bed` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed | 154 chars | OK 1; Article | title 61>60 |
| `/page200_fix-fix-repairs` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page200_handyman-handymen` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page200_optical-optical-repair-services` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page200_refrigerator-refrigerator-repairs-near-me` | 200 | Home Refrigerator Repair — Knox Demand Guide | Home Refrigerator Repair — Knox Demand Guide | 138 chars | OK 1; Article | OK |
| `/page201_home-repair-home-repair-checklist` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page202_fix-fix-repair-checklist` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page202_handyman-handyman-checklist` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page202_optical-optical-repairs-near-me` | 200 | Home Optical Repair — Knox Demand Guide | Home Optical Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page202_oven-oven-repair` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page203_home-repair-home-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page204_fix-fix-home-repair` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page204_handyman-handyman-home` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page204_jewelry-jewelry-repair` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page204_oven-oven-repair-near-me` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page205_home-repair-home-repair-guide` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page206_fix-fix-repair-guide` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page206_handyman-handyman-guide` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page206_jewelry-jewelry-repair-near-me` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page206_oven-oven-repair-tips` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page207_home-repair-home-repair-cost` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page208_fix-fix-repair-cost` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page208_handyman-handyman-cost` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page208_jewelry-jewelry-repair-tips` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page208_oven-oven-repairs` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page209_home-repair-home-repair-services` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page21-mattress` | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | How to Choose the Right Mattress & Sizes | 150 chars | OK 1; Article | OK |
| `/page210_fix-fix-repair-services` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page210_handyman-handyman-services` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page210_jewelry-jewelry-repairs` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page210_oven-oven-repair-checklist` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page211_home-repair-home-repairs-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page212_fix-fix-repairs-near-me` | 200 | Home Fix Repair — Knox Demand Guide | Home Fix Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page212_handyman-handymen-near-me` | 200 | Home Handyman — Knox Demand Guide | Home Handyman — Knox Demand Guide | 110 chars | OK 1; Article | OK |
| `/page212_jewelry-jewelry-repair-checklist` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page212_oven-oven-home-repair` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page214_DIY-diy` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 92 chars | OK 1; Article | OK |
| `/page214_jewelry-jewelry-home-repair` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page214_oven-oven-repair-guide` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page216_DIY-diy-near-me` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 100 chars | OK 1; Article | OK |
| `/page216_jewelry-jewelry-repair-guide` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page216_oven-oven-repair-cost` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page218_DIY-diy-tips` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page218_jewelry-jewelry-repair-cost` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page218_oven-oven-repair-services` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page220_DIY-diys` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 93 chars | OK 1; Article | OK |
| `/page220_jewelry-jewelry-repair-services` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page220_oven-oven-repairs-near-me` | 200 | Home Oven Repair — Knox Demand Guide | Home Oven Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page222_DIY-diy-checklist` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 102 chars | OK 1; Article | OK |
| `/page222_jewelry-jewelry-repairs-near-me` | 200 | Home Jewelry Repair — Knox Demand Guide | Home Jewelry Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page222_sink-sink-repair` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page224_DIY-diy-home` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page224_electronics-electronics-repair` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page224_sink-sink-repair-near-me` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page226_DIY-diy-guide` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 98 chars | OK 1; Article | OK |
| `/page226_electronics-electronics-repair-near-me` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 135 chars | OK 1; Article | OK |
| `/page226_sink-sink-repair-tips` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page228_DIY-diy-cost` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 97 chars | OK 1; Article | OK |
| `/page228_electronics-electronics-repair-tips` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page228_sink-sink-repairs` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page230_DIY-diy-services` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 101 chars | OK 1; Article | OK |
| `/page230_electronics-electronics-repairs` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page230_sink-sink-repair-checklist` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page232_DIY-diys-near-me` | 200 | Home Diy — Knox Demand Guide | Home Diy — Knox Demand Guide | 101 chars | OK 1; Article | OK |
| `/page232_electronics-electronics-repair-checklist` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 137 chars | OK 1; Article | OK |
| `/page232_sink-sink-home-repair` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page234_electronics-electronics-home-repair` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page234_home-improvement-home-improvement` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page234_sink-sink-repair-guide` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page236_electronics-electronics-repair-guide` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page236_home-improvement-home-improvement-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page236_sink-sink-repair-cost` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page238_electronics-electronics-repair-cost` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page238_home-improvement-home-improvement-tips` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page238_sink-sink-repair-services` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page23_hvac-furnace-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page240_electronics-electronics-repair-services` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 136 chars | OK 1; Article | OK |
| `/page240_home-improvement-home-improvements` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page240_sink-sink-repairs-near-me` | 200 | Home Sink Repair — Knox Demand Guide | Home Sink Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page242_electronics-electronics-repairs-near-me` | 200 | Home Electronics Repair — Knox Demand Guide | Home Electronics Repair — Knox Demand Guide | 136 chars | OK 1; Article | OK |
| `/page242_home-improvement-home-improvement-checklist` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page242_toilet-toilet-repair` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page244_computer-computer-repair` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page244_home-improvement-home-improvement-home` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page244_toilet-toilet-repair-near-me` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page246_computer-computer-repair-near-me` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page246_home-improvement-home-improvement-guide` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page246_toilet-toilet-repair-tips` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page248_computer-computer-repair-tips` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page248_home-improvement-home-improvement-cost` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page248_toilet-toilet-repairs` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page250_computer-computer-repairs` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page250_home-improvement-home-improvement-services` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page250_toilet-toilet-repair-checklist` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page252_computer-computer-repair-checklist` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page252_home-improvement-home-improvements-near-me` | 200 | Home Home Improvement — Knox Demand Guide | Home Home Improvement — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page252_toilet-toilet-home-repair` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page254_computer-computer-home-repair` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page254_toilet-toilet-repair-guide` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page256_computer-computer-repair-guide` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page256_toilet-toilet-repair-cost` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page258_computer-computer-repair-cost` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page258_toilet-toilet-repair-services` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page25_hvac-boiler-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page260_computer-computer-repair-services` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page260_toilet-toilet-repairs-near-me` | 200 | Home Toilet Repair — Knox Demand Guide | Home Toilet Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page262_carpet-carpet-repair` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page262_computer-computer-repairs-near-me` | 200 | Home Computer Repair — Knox Demand Guide | Home Computer Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page264_carpet-carpet-repair-near-me` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page264_mobile-mobile-repair` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page266_carpet-carpet-repair-tips` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page266_mobile-mobile-repair-near-me` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page268_carpet-carpet-repairs` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page268_mobile-mobile-repair-tips` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page270_carpet-carpet-repair-checklist` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page270_mobile-mobile-repairs` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page272_carpet-carpet-home-repair` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page272_mobile-mobile-repair-checklist` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page274_carpet-carpet-repair-guide` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page274_mobile-mobile-home-repair` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page276_carpet-carpet-repair-cost` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page276_mobile-mobile-repair-guide` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page278_carpet-carpet-repair-services` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page278_mobile-mobile-repair-cost` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page27_hvac-ac-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page280_carpet-carpet-repairs-near-me` | 200 | Home Carpet Repair — Knox Demand Guide | Home Carpet Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page280_mobile-mobile-repair-services` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page282_flooring-flooring-repair` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page282_mobile-mobile-repairs-near-me` | 200 | Home Mobile Repair — Knox Demand Guide | Home Mobile Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page284_flooring-flooring-repair-near-me` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page284_phone-phone-repair` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page286_flooring-flooring-repair-tips` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page286_phone-phone-repair-near-me` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page288_flooring-flooring-repairs` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page288_phone-phone-repair-tips` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page290_flooring-flooring-repair-checklist` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page290_phone-phone-repairs` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page292_flooring-flooring-home-repair` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page292_phone-phone-repair-checklist` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page294_flooring-flooring-repair-guide` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page294_phone-phone-home-repair` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page296_flooring-flooring-repair-cost` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page296_phone-phone-repair-guide` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page298_flooring-flooring-repair-services` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page298_phone-phone-repair-cost` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page29_hvac-hvac-maintenance` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page300_flooring-flooring-repairs-near-me` | 200 | Home Flooring Repair — Knox Demand Guide | Home Flooring Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page300_phone-phone-repair-services` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page302_chimney-chimney-repair` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page302_phone-phone-repairs-near-me` | 200 | Home Phone Repair — Knox Demand Guide | Home Phone Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page304_camera-camera-repair` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page304_chimney-chimney-repair-near-me` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page306_camera-camera-repair-near-me` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page306_chimney-chimney-repair-tips` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page308_camera-camera-repair-tips` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page308_chimney-chimney-repairs` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page310_camera-camera-repairs` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page310_chimney-chimney-repair-checklist` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page312_camera-camera-repair-checklist` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page312_chimney-chimney-home-repair` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page314_camera-camera-home-repair` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page314_chimney-chimney-repair-guide` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page316_camera-camera-repair-guide` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page316_chimney-chimney-repair-cost` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page318_camera-camera-repair-cost` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page318_chimney-chimney-repair-services` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page31_hvac-heat-pump-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page320_camera-camera-repair-services` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page320_chimney-chimney-repairs-near-me` | 200 | Home Chimney Repair — Knox Demand Guide | Home Chimney Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page322_camera-camera-repairs-near-me` | 200 | Home Camera Repair — Knox Demand Guide | Home Camera Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page322_garbage-garbage-repair` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page324_garbage-garbage-repair-near-me` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page326_garbage-garbage-repair-tips` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page328_garbage-garbage-repairs` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page330_garbage-garbage-repair-checklist` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page332_garbage-garbage-home-repair` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page334_garbage-garbage-repair-guide` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page336_garbage-garbage-repair-cost` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page338_garbage-garbage-repair-services` | 200 | Home Garbage Repair — Knox Demand Guide | Home Garbage Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page33_hvac-duct-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page34_fireplace-fireplace-repair` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page35_hvac-thermostat-installation` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page36_fireplace-fireplace-repair-near-me` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page36_hvac-furnace-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page37_hvac-air-filter-replacement` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page38_fireplace-fireplace-repair-tips` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page38_hvac-boiler-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page39_hvac-vent-cleaning` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page40_fireplace-fireplace-repairs` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page40_hvac-ac-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page41_hvac-furnace-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page41_hvac-heat-recovery-ventilator` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page42_fireplace-fireplace-repair-checklist` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page42_hvac-hvac-maintenance` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page43_hvac-boiler-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page44_fireplace-fireplace-home-repair` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page44_hvac-heat-pump-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page45_hvac-ac-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page46_fireplace-fireplace-repair-guide` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page46_hvac-duct-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page47_hvac-hvac-maintenance` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page48_fireplace-fireplace-repair-cost` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page48_hvac-thermostat-installation` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page49_hvac-heat-pump-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page500-story-home-journey` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/page501-story-home-fixes-planting` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/page50_fireplace-fireplace-repair-services` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page50_hvac-air-filter-replacement` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page51_hvac-duct-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page52_fireplace-fireplace-repairs-near-me` | 200 | Home Fireplace Repair — Knox Demand Guide | Home Fireplace Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page52_hvac-vent-cleaning` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page53_hvac-thermostat-installation` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page53_service-plumbing-service` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 109 chars | OK 1; Article | OK |
| `/page54_hvac-heat-recovery-ventilator` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page54_pool-pool-repair` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page55_hvac-air-filter-replacement` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page55_service-plumbing-service-near-me` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page56_hvac-water-heater-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page56_pool-pool-repair-near-me` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page57_hvac-vent-cleaning` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page57_service-plumbing-service-tips` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page58_hvac-garage-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page58_pool-pool-repair-tips` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page59_hvac-heat-recovery-ventilator` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page59_service-plumbing-services` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 110 chars | OK 1; Article | OK |
| `/page60_hvac-security-system` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page60_pool-pool-repairs` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page61_hvac-water-heater-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page61_service-plumbing-service-checklist` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page62_hvac-energy-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page62_lighting-lighting-repair` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page62_pool-pool-repair-checklist` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page62_windows-windows-repair` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page63_hvac-garage-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page63_service-plumbing-home-service` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page64_clothing-clothing-repair` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page64_hvac-insulation-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page64_lighting-lighting-repair-near-me` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page64_pool-pool-home-repair` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page64_windows-windows-repair-near-me` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page65_hvac-security-system` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page65_service-plumbing-service-guide` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page66_clothing-clothing-repair-near-me` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page66_lighting-lighting-repair-tips` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page66_pool-pool-repair-guide` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page66_windows-windows-repair-tips` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page67_hvac-energy-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page67_service-plumbing-service-cost` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page68_clothing-clothing-repair-tips` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page68_lighting-lighting-repairs` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page68_pool-pool-repair-cost` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page68_windows-windows-repairs` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page69_hvac-insulation-repair` | 200 | Home Hvac Repair — Knox Demand Guide | Home Hvac Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page69_service-plumbing-service-providers` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page70_clothing-clothing-repairs` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page70_lighting-lighting-repair-checklist` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page70_pool-pool-repair-services` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page70_windows-windows-repair-checklist` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page71_service-plumbing-service-near-me` | 200 | Home Service — Knox Demand Guide | Home Service — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page72_clothing-clothing-repair-checklist` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 131 chars | OK 1; Article | OK |
| `/page72_lighting-lighting-home-repair` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page72_pool-pool-repairs-near-me` | 200 | Home Pool Repair — Knox Demand Guide | Home Pool Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page72_windows-windows-home-repair` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page73_contractor-contractor` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 106 chars | OK 1; Article | OK |
| `/page74_clothing-clothing-home-repair` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page74_lighting-lighting-repair-guide` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page74_walking-walking-repair` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page74_windows-windows-repair-guide` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page75_contractor-contractor-near-me` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page76_clothing-clothing-repair-guide` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page76_lighting-lighting-repair-cost` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page76_walking-walking-repair-near-me` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page76_windows-windows-repair-cost` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page77_contractor-contractor-tips` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page78_clothing-clothing-repair-cost` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 126 chars | OK 1; Article | OK |
| `/page78_lighting-lighting-repair-services` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page78_walking-walking-repair-tips` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page78_windows-windows-repair-services` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page79_contractor-contractors` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 107 chars | OK 1; Article | OK |
| `/page80_clothing-clothing-repair-services` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page80_lighting-lighting-repairs-near-me` | 200 | Home Lighting Repair — Knox Demand Guide | Home Lighting Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page80_walking-walking-repairs` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page80_windows-windows-repairs-near-me` | 200 | Home Windows Repair — Knox Demand Guide | Home Windows Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page81_contractor-contractor-checklist` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page82_appliances-appliance-repair` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page82_clothing-clothing-repairs-near-me` | 200 | Home Clothing Repair — Knox Demand Guide | Home Clothing Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page82_doors-doors-repair` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page82_walking-walking-repair-checklist` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page83_contractor-contractor-home` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page84_appliances-appliance-repair-near-me` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 132 chars | OK 1; Article | OK |
| `/page84_doors-doors-repair-near-me` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page84_fabric-fabric-repair` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page84_walking-walking-home-repair` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page85_contractor-contractor-guide` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 112 chars | OK 1; Article | OK |
| `/page86_appliances-appliance-repair-tips` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page86_doors-doors-repair-tips` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page86_fabric-fabric-repair-near-me` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page86_walking-walking-repair-guide` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page87_contractor-contractor-cost` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 111 chars | OK 1; Article | OK |
| `/page88_appliances-appliance-repairs` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page88_doors-doors-repairs` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page88_fabric-fabric-repair-tips` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page88_walking-walking-repair-cost` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page89_contractor-contractor-services` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page90_appliances-appliance-repair-checklist` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 134 chars | OK 1; Article | OK |
| `/page90_doors-doors-repair-checklist` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page90_fabric-fabric-repairs` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 118 chars | OK 1; Article | OK |
| `/page90_walking-walking-repair-services` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page91_contractor-contractors-near-me` | 200 | Home Contractor — Knox Demand Guide | Home Contractor — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/page92_appliances-appliance-home-repair` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page92_doors-doors-home-repair` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page92_fabric-fabric-repair-checklist` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 127 chars | OK 1; Article | OK |
| `/page92_walking-walking-repairs-near-me` | 200 | Home Walking Repair — Knox Demand Guide | Home Walking Repair — Knox Demand Guide | 128 chars | OK 1; Article | OK |
| `/page93_repair-service-repair-service` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 114 chars | OK 1; Article | OK |
| `/page94_appliances-appliance-repair-guide` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 130 chars | OK 1; Article | OK |
| `/page94_doors-doors-repair-guide` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 121 chars | OK 1; Article | OK |
| `/page94_fabric-fabric-home-repair` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page94_home-repair-home-repair` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 108 chars | OK 1; Article | OK |
| `/page94_stairs-stairs-repair` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 117 chars | OK 1; Article | OK |
| `/page95_repair-service-repair-service-near-me` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page96_appliances-appliance-repair-cost` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 129 chars | OK 1; Article | OK |
| `/page96_doors-doors-repair-cost` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 120 chars | OK 1; Article | OK |
| `/page96_fabric-fabric-repair-guide` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 123 chars | OK 1; Article | OK |
| `/page96_home-repair-home-repair-near-me` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 116 chars | OK 1; Article | OK |
| `/page96_stairs-stairs-repair-near-me` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 125 chars | OK 1; Article | OK |
| `/page97_repair-service-repair-service-tips` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 119 chars | OK 1; Article | OK |
| `/page98_appliances-appliance-repair-services` | 200 | Home Appliances Repair — Knox Demand Guide | Home Appliances Repair — Knox Demand Guide | 133 chars | OK 1; Article | OK |
| `/page98_doors-doors-repair-services` | 200 | Home Doors Repair — Knox Demand Guide | Home Doors Repair — Knox Demand Guide | 124 chars | OK 1; Article | OK |
| `/page98_fabric-fabric-repair-cost` | 200 | Home Fabric Repair — Knox Demand Guide | Home Fabric Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page98_home-repair-home-repair-tips` | 200 | Home Home Repair — Knox Demand Guide | Home Home Repair — Knox Demand Guide | 113 chars | OK 1; Article | OK |
| `/page98_stairs-stairs-repair-tips` | 200 | Home Stairs Repair — Knox Demand Guide | Home Stairs Repair — Knox Demand Guide | 122 chars | OK 1; Article | OK |
| `/page99_repair-service-repair-services` | 200 | Home Repair Service — Knox Demand Guide | Home Repair Service — Knox Demand Guide | 115 chars | OK 1; Article | OK |
| `/privacy` | 200 | — (homepage) | — (homepage) | 145 chars | OK 2; Organization, Article | soft 404 (homepage body) |
| `/search` | 200 | Search — Knox Demand | — | 84 chars | OK 1; SearchPage | no H1 |

## Search-index check

- `search-index.json`: 692 entries represented; 8 page slugs missing.
- Missing: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy`, `/search`.
- All 700 HTTP-200 URLs were checked; every indexed URL returns 200.

## Infrastructure

| URL | HTTP | Returns | Status |
|---|---|---|---|
| `/sitemap.xml` | 200 | Homepage HTML (7,188 bytes) | Not a sitemap |
| `/robots.txt` | 200 | Homepage HTML (7,188 bytes) | Not robots.txt |
| `/style.css` | 200 | Homepage HTML (7,159 bytes) | Not CSS |
| unknown path | 200 | Homepage HTML | Soft 404 / catch-all fallback |
| every HTML response | 200 | `X-Robots-Tag: noindex` | Site-wide noindex |

## Notes

- 15 pages (page01–17 except page04) have no meta description in this build; the local source has metas, so this looks like stale-build damage.
- `/search` is a real page but has no H1 and is missing from `search-index.json`.
- 7 content pages (`about`, `browse`, `glossary`, `page08-electrical`, `page500-story-home-journey`, `page501-story-home-fixes-planting`, `privacy`) are not in this deployment; they return the homepage 200 via the catch-all fallback.
- 54 duplicate-title groups / 678 pages; largest is 40x `Home Hvac Repair — Knox Demand Guide`.
- The deployment is stale: live `page23` is the old 3,178-byte generic page; the repo has a 7,438-byte rewrite. Deploy the latest build and re-audit.

**Full data:** `_audit_5cd66aa1_fresh_202612052345.csv` (700 rows, columns: path, url, http, title, h1, meta, schema, canonical, status, issues).

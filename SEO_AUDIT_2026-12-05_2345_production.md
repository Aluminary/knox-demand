# Knox Demand — SEO Audit (Production apex)

**URL:** https://knox-demand.pages.dev  
**Run:** 2026-12-05 23:45 ET  
**Scope:** 700 URLs (live search-index slugs + /search.html + 7 content pages missing from the index)  
**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD blocks, canonical, X-Robots-Tag)

> **Live production.** This is the apex `knox-demand.pages.dev` (indexable, no `X-Robots-Tag`). The `5cd66aa1` hash is a preview deployment with site-wide `noindex` and is audited separately.

## Summary

| Check | Result |
|---|---|
| URLs audited | 700 |
| HTTP 200 | 700/700 |
| Content-check OK (excluding sitewide noindex) | 660/700 |
| `X-Robots-Tag: noindex` | 0/700 |
| Missing meta description | 0 |
| Title >60 chars | 33 |
| Missing H1 | 0 |
| Multiple H1s | 2 |
| Missing/invalid JSON-LD | 5 |
| Soft 404 (200 homepage body) | 3 |
| Missing canonical | 8 |
| Not in `search-index.json` | 8 |
| Duplicate title groups / pages | 2 / 14 |

## Full page table

Page | HTTP | Title | H1 | Meta | Schema | Status
|---|---|---|---|---|---|---|
| `/` | 200 | Knox Demand \| Home Repair, Plumbing, HVAC & More for Old Houses | Every home question, answered. | 169 chars | OK 2; Organization, FAQPage | title 63>60; meta 169>160 |
| `/about` | 200 | About Knox Demand \| Homeowner Guides & Maintenance | About Knox Demand \| Homeowner Guides & Maintenance | 106 chars | OK 0 | no valid JSON-LD |
| `/browse` | 200 | Browse All Guides \| Knox Demand | Browse All 694 Guides | 185 chars | OK 0 | meta 185>160; no valid JSON-LD |
| `/glossary` | 200 | Glossary \| Knox Demand | Glossary: Home Repair Terms | 133 chars | OK 0 | no valid JSON-LD |
| `/page01-afford` | 200 | How Much House Can I Afford in Knoxville? (2026 Guide) | How Much House Can I Afford? | 150 chars | OK 1; FAQPage | OK |
| `/page02-preapproval` | 200 | 02 preapproval \| Knox Demand | Mortgage Pre-Approval | 140 chars | OK 1; FAQPage | 2 H1s |
| `/page03-leaky-faucet` | 200 | How to Fix a Leaky Faucet in 30 Minutes (No Plumber Needed) | Fix a Leaky Faucet in 30 Minutes | 72 chars | OK 1; FAQPage | OK |
| `/page04-hvac-filter` | 200 | How to Change Your HVAC Air Filter (Step-by-Step) | How to Change Your HVAC Air Filter | 148 chars | OK 1; FAQPage | OK |
| `/page05-unclog-sink` | 200 | 05 unclog sink \| Knox Demand | 05 unclog sink | 71 chars | OK 1; FAQPage | OK |
| `/page06-electrical` | 200 | 06 electrical \| Knox Demand | 06 electrical | 70 chars | OK 1; FAQPage | OK |
| `/page07-toilet` | 200 | 07 toilet \| Knox Demand | 07 toilet | 66 chars | OK 1; FAQPage | OK |
| `/page08-electrical` | 200 | How to Fix a Tripped Circuit Breaker \| Knox Demand | How to Fix a Tripped Circuit Breaker | 93 chars | OK 0 | no valid JSON-LD |
| `/page09-hvac-system` | 200 | How Your HVAC System Actually Works (Plain English) | How Your HVAC System Works | 135 chars | OK 1; FAQPage | OK |
| `/page10-roof-gut` | 200 | 10 roof gut \| Knox Demand | 10 roof gut | 68 chars | OK 1; FAQPage | OK |
| `/page100_appliances-appliance-repairs-near-me` | 200 | 100 appliances appliance repairs near me \| Knox Demand | 100 appliances appliance repairs near me | 133 chars | OK 1; Article | OK |
| `/page100_doors-doors-repairs-near-me` | 200 | 100 doors doors repairs near me \| Knox Demand | 100 doors doors repairs near me | 124 chars | OK 1; Article | OK |
| `/page100_fabric-fabric-repair-services` | 200 | 100 fabric fabric repair services \| Knox Demand | 100 fabric fabric repair services | 126 chars | OK 1; Article | OK |
| `/page100_home-repair-home-repairs` | 200 | 100 home repair home repairs \| Knox Demand | 100 home repair home repairs | 109 chars | OK 1; Article | OK |
| `/page100_stairs-stairs-repairs` | 200 | 100 stairs stairs repairs \| Knox Demand | 100 stairs stairs repairs | 118 chars | OK 1; Article | OK |
| `/page101_repair-service-repair-service-checklist` | 200 | 101 repair service repair service checklist \| Knox Demand | 101 repair service repair service checklist | 124 chars | OK 1; Article | OK |
| `/page102_fabric-fabric-repairs-near-me` | 200 | 102 fabric fabric repairs near me \| Knox Demand | 102 fabric fabric repairs near me | 126 chars | OK 1; Article | OK |
| `/page102_home-repair-home-repair-checklist` | 200 | 102 home repair home repair checklist \| Knox Demand | 102 home repair home repair checklist | 118 chars | OK 1; Article | OK |
| `/page102_plumbing-repair-plumbing-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 128 chars | OK 1; Article | title 61>60 |
| `/page102_siding-siding-repair` | 200 | 102 siding siding repair \| Knox Demand | 102 siding siding repair | 117 chars | OK 1; Article | OK |
| `/page102_stairs-stairs-repair-checklist` | 200 | 102 stairs stairs repair checklist \| Knox Demand | 102 stairs stairs repair checklist | 127 chars | OK 1; Article | OK |
| `/page103_repair-service-repair-home-service` | 200 | 103 repair service repair home service \| Knox Demand | 103 repair service repair home service | 119 chars | OK 1; Article | OK |
| `/page104_dry-cleaning-dry-cleaning` | 200 | 104 dry cleaning dry cleaning \| Knox Demand | 104 dry cleaning dry cleaning | 122 chars | OK 1; Article | OK |
| `/page104_home-repair-home-home-repair` | 200 | 104 home repair home home repair \| Knox Demand | 104 home repair home home repair | 113 chars | OK 1; Article | OK |
| `/page104_plumbing-repair-plumbing-repair-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 136 chars | OK 1; Article | title 61>60 |
| `/page104_siding-siding-repair-near-me` | 200 | 104 siding siding repair near me \| Knox Demand | 104 siding siding repair near me | 125 chars | OK 1; Article | OK |
| `/page104_stairs-stairs-home-repair` | 200 | 104 stairs stairs home repair \| Knox Demand | 104 stairs stairs home repair | 122 chars | OK 1; Article | OK |
| `/page105_repair-service-repair-service-guide` | 200 | 105 repair service repair service guide \| Knox Demand | 105 repair service repair service guide | 120 chars | OK 1; Article | OK |
| `/page106_dry-cleaning-dry-cleaning-near-me` | 200 | 106 dry cleaning dry cleaning near me \| Knox Demand | 106 dry cleaning dry cleaning near me | 130 chars | OK 1; Article | OK |
| `/page106_home-repair-home-repair-guide` | 200 | 106 home repair home repair guide \| Knox Demand | 106 home repair home repair guide | 114 chars | OK 1; Article | OK |
| `/page106_plumbing-repair-plumbing-repair-tips` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | title 61>60 |
| `/page106_siding-siding-repair-tips` | 200 | 106 siding siding repair tips \| Knox Demand | 106 siding siding repair tips | 122 chars | OK 1; Article | OK |
| `/page106_stairs-stairs-repair-guide` | 200 | 106 stairs stairs repair guide \| Knox Demand | 106 stairs stairs repair guide | 123 chars | OK 1; Article | OK |
| `/page107_repair-service-repair-service-cost` | 200 | 107 repair service repair service cost \| Knox Demand | 107 repair service repair service cost | 119 chars | OK 1; Article | OK |
| `/page108_dry-cleaning-dry-cleaning-tips` | 200 | 108 dry cleaning dry cleaning tips \| Knox Demand | 108 dry cleaning dry cleaning tips | 127 chars | OK 1; Article | OK |
| `/page108_home-repair-home-repair-cost` | 200 | 108 home repair home repair cost \| Knox Demand | 108 home repair home repair cost | 113 chars | OK 1; Article | OK |
| `/page108_plumbing-repair-plumbing-repairs` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 129 chars | OK 1; Article | title 61>60 |
| `/page108_siding-siding-repairs` | 200 | 108 siding siding repairs \| Knox Demand | 108 siding siding repairs | 118 chars | OK 1; Article | OK |
| `/page108_stairs-stairs-repair-cost` | 200 | 108 stairs stairs repair cost \| Knox Demand | 108 stairs stairs repair cost | 122 chars | OK 1; Article | OK |
| `/page109_repair-service-repair-service-providers` | 200 | 109 repair service repair service providers \| Knox Demand | 109 repair service repair service providers | 124 chars | OK 1; Article | OK |
| `/page11-lawn` | 200 | 11 lawn \| Knox Demand | 11 lawn | 64 chars | OK 1; FAQPage | OK |
| `/page110_dry-cleaning-dry-cleanings` | 200 | 110 dry cleaning dry cleanings \| Knox Demand | 110 dry cleaning dry cleanings | 123 chars | OK 1; Article | OK |
| `/page110_home-repair-home-repair-services` | 200 | 110 home repair home repair services \| Knox Demand | 110 home repair home repair services | 117 chars | OK 1; Article | OK |
| `/page110_plumbing-repair-plumbing-repair-checklist` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 138 chars | OK 1; Article | title 61>60 |
| `/page110_siding-siding-repair-checklist` | 200 | 110 siding siding repair checklist \| Knox Demand | 110 siding siding repair checklist | 127 chars | OK 1; Article | OK |
| `/page110_stairs-stairs-repair-services` | 200 | 110 stairs stairs repair services \| Knox Demand | 110 stairs stairs repair services | 126 chars | OK 1; Article | OK |
| `/page111_repair-service-repair-service-near-me` | 200 | 111 repair service repair service near me \| Knox Demand | 111 repair service repair service near me | 122 chars | OK 1; Article | OK |
| `/page112_dry-cleaning-dry-cleaning-checklist` | 200 | 112 dry cleaning dry cleaning checklist \| Knox Demand | 112 dry cleaning dry cleaning checklist | 132 chars | OK 1; Article | OK |
| `/page112_home-repair-home-repairs-near-me` | 200 | 112 home repair home repairs near me \| Knox Demand | 112 home repair home repairs near me | 117 chars | OK 1; Article | OK |
| `/page112_plumbing-repair-plumbing-home-repair` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | title 61>60 |
| `/page112_siding-siding-home-repair` | 200 | 112 siding siding home repair \| Knox Demand | 112 siding siding home repair | 122 chars | OK 1; Article | OK |
| `/page112_stairs-stairs-repairs-near-me` | 200 | 112 stairs stairs repairs near me \| Knox Demand | 112 stairs stairs repairs near me | 126 chars | OK 1; Article | OK |
| `/page113_maintenance-maintenance` | 200 | 113 maintenance maintenance \| Knox Demand | 113 maintenance maintenance | 108 chars | OK 1; Article | OK |
| `/page114_dry-cleaning-dry-cleaning-home-repair` | 200 | 114 dry cleaning dry cleaning home repair \| Knox Demand | 114 dry cleaning dry cleaning home repair | 134 chars | OK 1; Article | OK |
| `/page114_handyman-services-handyman` | 200 | 114 handyman services handyman \| Knox Demand | 114 handyman services handyman | 111 chars | OK 1; Article | OK |
| `/page114_plumbing-repair-plumbing-repair-guide` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 134 chars | OK 1; Article | title 61>60 |
| `/page114_railing-railing-repair` | 200 | 114 railing railing repair \| Knox Demand | 114 railing railing repair | 119 chars | OK 1; Article | OK |
| `/page114_services-service` | 200 | 114 services service \| Knox Demand | 114 services service | 101 chars | OK 1; Article | OK |
| `/page114_siding-siding-repair-guide` | 200 | 114 siding siding repair guide \| Knox Demand | 114 siding siding repair guide | 123 chars | OK 1; Article | OK |
| `/page114_upholstery-upholstery-repair` | 200 | 114 upholstery upholstery repair \| Knox Demand | 114 upholstery upholstery repair | 125 chars | OK 1; Article | OK |
| `/page115_maintenance-maintenance-near-me` | 200 | 115 maintenance maintenance near me \| Knox Demand | 115 maintenance maintenance near me | 116 chars | OK 1; Article | OK |
| `/page116_dry-cleaning-dry-cleaning-guide` | 200 | 116 dry cleaning dry cleaning guide \| Knox Demand | 116 dry cleaning dry cleaning guide | 128 chars | OK 1; Article | OK |
| `/page116_handyman-services-handyman-near-me` | 200 | 116 handyman services handyman near me \| Knox Demand | 116 handyman services handyman near me | 119 chars | OK 1; Article | OK |
| `/page116_plumbing-repair-plumbing-repair-cost` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 133 chars | OK 1; Article | title 61>60 |
| `/page116_railing-railing-repair-near-me` | 200 | 116 railing railing repair near me \| Knox Demand | 116 railing railing repair near me | 127 chars | OK 1; Article | OK |
| `/page116_services-service-near-me` | 200 | 116 services service near me \| Knox Demand | 116 services service near me | 109 chars | OK 1; Article | OK |
| `/page116_siding-siding-repair-cost` | 200 | 116 siding siding repair cost \| Knox Demand | 116 siding siding repair cost | 122 chars | OK 1; Article | OK |
| `/page116_upholstery-upholstery-repair-near-me` | 200 | 116 upholstery upholstery repair near me \| Knox Demand | 116 upholstery upholstery repair near me | 133 chars | OK 1; Article | OK |
| `/page117_maintenance-maintenance-tips` | 200 | 117 maintenance maintenance tips \| Knox Demand | 117 maintenance maintenance tips | 113 chars | OK 1; Article | OK |
| `/page118_dry-cleaning-dry-cleaning-cost` | 200 | 118 dry cleaning dry cleaning cost \| Knox Demand | 118 dry cleaning dry cleaning cost | 127 chars | OK 1; Article | OK |
| `/page118_handyman-services-handyman-tips` | 200 | 118 handyman services handyman tips \| Knox Demand | 118 handyman services handyman tips | 116 chars | OK 1; Article | OK |
| `/page118_plumbing-repair-plumbing-repair-services` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; Article | title 61>60 |
| `/page118_railing-railing-repair-tips` | 200 | 118 railing railing repair tips \| Knox Demand | 118 railing railing repair tips | 124 chars | OK 1; Article | OK |
| `/page118_services-service-tips` | 200 | 118 services service tips \| Knox Demand | 118 services service tips | 106 chars | OK 1; Article | OK |
| `/page118_siding-siding-repair-services` | 200 | 118 siding siding repair services \| Knox Demand | 118 siding siding repair services | 126 chars | OK 1; Article | OK |
| `/page118_upholstery-upholstery-repair-tips` | 200 | 118 upholstery upholstery repair tips \| Knox Demand | 118 upholstery upholstery repair tips | 130 chars | OK 1; Article | OK |
| `/page119_maintenance-maintenance-services` | 200 | 119 maintenance maintenance services \| Knox Demand | 119 maintenance maintenance services | 117 chars | OK 1; Article | OK |
| `/page12-pests` | 200 | How to Handle 12 Common Home Pests \| Knox Demand | How to Handle 12 Common Home Pests | 160 chars | OK 0 | no valid JSON-LD |
| `/page120_dry-cleaning-dry-cleaning-services` | 200 | 120 dry cleaning dry cleaning services \| Knox Demand | 120 dry cleaning dry cleaning services | 131 chars | OK 1; Article | OK |
| `/page120_handyman-services-handymen` | 200 | 120 handyman services handymen \| Knox Demand | 120 handyman services handymen | 111 chars | OK 1; Article | OK |
| `/page120_plumbing-repair-plumbing-repairs-near-me` | 200 | Home Plumbing Repair Repair — Knox Demand Guide \| Knox Demand | Home Plumbing Repair Repair — Knox Demand Guide | 137 chars | OK 1; Article | title 61>60 |
| `/page120_railing-railing-repairs` | 200 | 120 railing railing repairs \| Knox Demand | 120 railing railing repairs | 120 chars | OK 1; Article | OK |
| `/page120_services-services` | 200 | 120 services services \| Knox Demand | 120 services services | 102 chars | OK 1; Article | OK |
| `/page120_siding-siding-repairs-near-me` | 200 | 120 siding siding repairs near me \| Knox Demand | 120 siding siding repairs near me | 126 chars | OK 1; Article | OK |
| `/page120_upholstery-upholstery-repairs` | 200 | 120 upholstery upholstery repairs \| Knox Demand | 120 upholstery upholstery repairs | 126 chars | OK 1; Article | OK |
| `/page121_maintenance-maintenance-checklist` | 200 | 121 maintenance maintenance checklist \| Knox Demand | 121 maintenance maintenance checklist | 118 chars | OK 1; Article | OK |
| `/page122_deck-deck-repair` | 200 | 122 deck deck repair \| Knox Demand | 122 deck deck repair | 113 chars | OK 1; Article | OK |
| `/page122_dry-cleaning-dry-cleanings-near-me` | 200 | 122 dry cleaning dry cleanings near me \| Knox Demand | 122 dry cleaning dry cleanings near me | 131 chars | OK 1; Article | OK |
| `/page122_handyman-services-handyman-checklist` | 200 | 122 handyman services handyman checklist \| Knox Demand | 122 handyman services handyman checklist | 121 chars | OK 1; Article | OK |
| `/page122_railing-railing-repair-checklist` | 200 | 122 railing railing repair checklist \| Knox Demand | 122 railing railing repair checklist | 129 chars | OK 1; Article | OK |
| `/page122_services-service-checklist` | 200 | 122 services service checklist \| Knox Demand | 122 services service checklist | 111 chars | OK 1; Article | OK |
| `/page122_upholstery-upholstery-repair-checklist` | 200 | 122 upholstery upholstery repair checklist \| Knox Demand | 122 upholstery upholstery repair checklist | 135 chars | OK 1; Article | OK |
| `/page123_maintenance-maintenance-home` | 200 | 123 maintenance maintenance home \| Knox Demand | 123 maintenance maintenance home | 113 chars | OK 1; Article | OK |
| `/page124_deck-deck-repair-near-me` | 200 | 124 deck deck repair near me \| Knox Demand | 124 deck deck repair near me | 121 chars | OK 1; Article | OK |
| `/page124_handyman-services-handyman-home` | 200 | 124 handyman services handyman home \| Knox Demand | 124 handyman services handyman home | 116 chars | OK 1; Article | OK |
| `/page124_hearing-hearing-repair` | 200 | 124 hearing hearing repair \| Knox Demand | 124 hearing hearing repair | 119 chars | OK 1; Article | OK |
| `/page124_railing-railing-home-repair` | 200 | 124 railing railing home repair \| Knox Demand | 124 railing railing home repair | 124 chars | OK 1; Article | OK |
| `/page124_services-service-home` | 200 | 124 services service home \| Knox Demand | 124 services service home | 106 chars | OK 1; Article | OK |
| `/page124_upholstery-upholstery-home-repair` | 200 | 124 upholstery upholstery home repair \| Knox Demand | 124 upholstery upholstery home repair | 130 chars | OK 1; Article | OK |
| `/page125_maintenance-maintenance-guide` | 200 | 125 maintenance maintenance guide \| Knox Demand | 125 maintenance maintenance guide | 114 chars | OK 1; Article | OK |
| `/page126_deck-deck-repair-tips` | 200 | 126 deck deck repair tips \| Knox Demand | 126 deck deck repair tips | 118 chars | OK 1; Article | OK |
| `/page126_handyman-services-handyman-guide` | 200 | 126 handyman services handyman guide \| Knox Demand | 126 handyman services handyman guide | 117 chars | OK 1; Article | OK |
| `/page126_hearing-hearing-repair-near-me` | 200 | 126 hearing hearing repair near me \| Knox Demand | 126 hearing hearing repair near me | 127 chars | OK 1; Article | OK |
| `/page126_railing-railing-repair-guide` | 200 | 126 railing railing repair guide \| Knox Demand | 126 railing railing repair guide | 125 chars | OK 1; Article | OK |
| `/page126_services-service-guide` | 200 | 126 services service guide \| Knox Demand | 126 services service guide | 107 chars | OK 1; Article | OK |
| `/page126_upholstery-upholstery-repair-guide` | 200 | 126 upholstery upholstery repair guide \| Knox Demand | 126 upholstery upholstery repair guide | 131 chars | OK 1; Article | OK |
| `/page127_maintenance-maintenance-cost` | 200 | 127 maintenance maintenance cost \| Knox Demand | 127 maintenance maintenance cost | 113 chars | OK 1; Article | OK |
| `/page128_deck-deck-repairs` | 200 | 128 deck deck repairs \| Knox Demand | 128 deck deck repairs | 114 chars | OK 1; Article | OK |
| `/page128_handyman-services-handyman-cost` | 200 | 128 handyman services handyman cost \| Knox Demand | 128 handyman services handyman cost | 116 chars | OK 1; Article | OK |
| `/page128_hearing-hearing-repair-tips` | 200 | 128 hearing hearing repair tips \| Knox Demand | 128 hearing hearing repair tips | 124 chars | OK 1; Article | OK |
| `/page128_railing-railing-repair-cost` | 200 | 128 railing railing repair cost \| Knox Demand | 128 railing railing repair cost | 124 chars | OK 1; Article | OK |
| `/page128_services-service-cost` | 200 | 128 services service cost \| Knox Demand | 128 services service cost | 106 chars | OK 1; Article | OK |
| `/page128_upholstery-upholstery-repair-cost` | 200 | 128 upholstery upholstery repair cost \| Knox Demand | 128 upholstery upholstery repair cost | 130 chars | OK 1; Article | OK |
| `/page129_maintenance-maintenance-providers` | 200 | 129 maintenance maintenance providers \| Knox Demand | 129 maintenance maintenance providers | 118 chars | OK 1; Article | OK |
| `/page13-safety` | 200 | Home Safety Checklist: 45 Things to Check This Weekend | Home Safety Checklist | 131 chars | OK 1; FAQPage | OK |
| `/page130_deck-deck-repair-checklist` | 200 | 130 deck deck repair checklist \| Knox Demand | 130 deck deck repair checklist | 123 chars | OK 1; Article | OK |
| `/page130_handyman-services-handyman-services` | 200 | 130 handyman services handyman services \| Knox Demand | 130 handyman services handyman services | 120 chars | OK 1; Article | OK |
| `/page130_hearing-hearing-repairs` | 200 | 130 hearing hearing repairs \| Knox Demand | 130 hearing hearing repairs | 120 chars | OK 1; Article | OK |
| `/page130_railing-railing-repair-services` | 200 | 130 railing railing repair services \| Knox Demand | 130 railing railing repair services | 128 chars | OK 1; Article | OK |
| `/page130_services-service-providers` | 200 | 130 services service providers \| Knox Demand | 130 services service providers | 111 chars | OK 1; Article | OK |
| `/page130_upholstery-upholstery-repair-services` | 200 | 130 upholstery upholstery repair services \| Knox Demand | 130 upholstery upholstery repair services | 134 chars | OK 1; Article | OK |
| `/page131_maintenance-maintenance-near-me` | 200 | 131 maintenance maintenance near me \| Knox Demand | 131 maintenance maintenance near me | 116 chars | OK 1; Article | OK |
| `/page132_deck-deck-home-repair` | 200 | 132 deck deck home repair \| Knox Demand | 132 deck deck home repair | 118 chars | OK 1; Article | OK |
| `/page132_handyman-services-handymen-near-me` | 200 | 132 handyman services handymen near me \| Knox Demand | 132 handyman services handymen near me | 119 chars | OK 1; Article | OK |
| `/page132_hearing-hearing-repair-checklist` | 200 | 132 hearing hearing repair checklist \| Knox Demand | 132 hearing hearing repair checklist | 129 chars | OK 1; Article | OK |
| `/page132_railing-railing-repairs-near-me` | 200 | 132 railing railing repairs near me \| Knox Demand | 132 railing railing repairs near me | 128 chars | OK 1; Article | OK |
| `/page132_services-service-near-me` | 200 | 132 services service near me \| Knox Demand | 132 services service near me | 109 chars | OK 1; Article | OK |
| `/page132_upholstery-upholstery-repairs-near-me` | 200 | 132 upholstery upholstery repairs near me \| Knox Demand | 132 upholstery upholstery repairs near me | 134 chars | OK 1; Article | OK |
| `/page133_handyman-handyman` | 200 | 133 handyman handyman \| Knox Demand | 133 handyman handyman | 102 chars | OK 1; Article | OK |
| `/page134_appliances-appliance-repair` | 200 | 134 appliances appliance repair \| Knox Demand | 134 appliances appliance repair | 124 chars | OK 1; Article | OK |
| `/page134_contractors-contractor` | 200 | 134 contractors contractor \| Knox Demand | 134 contractors contractor | 107 chars | OK 1; Article | OK |
| `/page134_deck-deck-repair-guide` | 200 | 134 deck deck repair guide \| Knox Demand | 134 deck deck repair guide | 119 chars | OK 1; Article | OK |
| `/page134_hearing-hearing-home-repair` | 200 | 134 hearing hearing home repair \| Knox Demand | 134 hearing hearing home repair | 124 chars | OK 1; Article | OK |
| `/page134_home-improvement-home-improvement` | 200 | 134 home improvement home improvement \| Knox Demand | 134 home improvement home improvement | 118 chars | OK 1; Article | OK |
| `/page134_storage-storage-repair` | 200 | 134 storage storage repair \| Knox Demand | 134 storage storage repair | 119 chars | OK 1; Article | OK |
| `/page135_handyman-handyman-near-me` | 200 | 135 handyman handyman near me \| Knox Demand | 135 handyman handyman near me | 110 chars | OK 1; Article | OK |
| `/page136_appliances-appliance-repair-near-me` | 200 | 136 appliances appliance repair near me \| Knox Demand | 136 appliances appliance repair near me | 132 chars | OK 1; Article | OK |
| `/page136_contractors-contractor-near-me` | 200 | 136 contractors contractor near me \| Knox Demand | 136 contractors contractor near me | 115 chars | OK 1; Article | OK |
| `/page136_deck-deck-repair-cost` | 200 | 136 deck deck repair cost \| Knox Demand | 136 deck deck repair cost | 118 chars | OK 1; Article | OK |
| `/page136_hearing-hearing-repair-guide` | 200 | 136 hearing hearing repair guide \| Knox Demand | 136 hearing hearing repair guide | 125 chars | OK 1; Article | OK |
| `/page136_home-improvement-home-improvement-near-me` | 200 | 136 home improvement home improvement near me \| Knox Demand | 136 home improvement home improvement near me | 126 chars | OK 1; Article | OK |
| `/page136_storage-storage-repair-near-me` | 200 | 136 storage storage repair near me \| Knox Demand | 136 storage storage repair near me | 127 chars | OK 1; Article | OK |
| `/page137_handyman-handyman-tips` | 200 | 137 handyman handyman tips \| Knox Demand | 137 handyman handyman tips | 107 chars | OK 1; Article | OK |
| `/page138_appliances-appliance-repair-tips` | 200 | 138 appliances appliance repair tips \| Knox Demand | 138 appliances appliance repair tips | 129 chars | OK 1; Article | OK |
| `/page138_contractors-contractor-tips` | 200 | 138 contractors contractor tips \| Knox Demand | 138 contractors contractor tips | 112 chars | OK 1; Article | OK |
| `/page138_deck-deck-repair-services` | 200 | 138 deck deck repair services \| Knox Demand | 138 deck deck repair services | 122 chars | OK 1; Article | OK |
| `/page138_hearing-hearing-repair-cost` | 200 | 138 hearing hearing repair cost \| Knox Demand | 138 hearing hearing repair cost | 124 chars | OK 1; Article | OK |
| `/page138_home-improvement-home-improvement-tips` | 200 | 138 home improvement home improvement tips \| Knox Demand | 138 home improvement home improvement tips | 123 chars | OK 1; Article | OK |
| `/page138_storage-storage-repair-tips` | 200 | 138 storage storage repair tips \| Knox Demand | 138 storage storage repair tips | 124 chars | OK 1; Article | OK |
| `/page139_handyman-handymen` | 200 | 139 handyman handymen \| Knox Demand | 139 handyman handymen | 102 chars | OK 1; Article | OK |
| `/page14-paint` | 200 | 14 paint \| Knox Demand | 14 paint | 65 chars | OK 1; FAQPage | OK |
| `/page140_appliances-appliance-repairs` | 200 | 140 appliances appliance repairs \| Knox Demand | 140 appliances appliance repairs | 125 chars | OK 1; Article | OK |
| `/page140_contractors-contractors` | 200 | 140 contractors contractors \| Knox Demand | 140 contractors contractors | 108 chars | OK 1; Article | OK |
| `/page140_deck-deck-repairs-near-me` | 200 | 140 deck deck repairs near me \| Knox Demand | 140 deck deck repairs near me | 122 chars | OK 1; Article | OK |
| `/page140_hearing-hearing-repair-services` | 200 | 140 hearing hearing repair services \| Knox Demand | 140 hearing hearing repair services | 128 chars | OK 1; Article | OK |
| `/page140_home-improvement-home-improvements` | 200 | 140 home improvement home improvements \| Knox Demand | 140 home improvement home improvements | 119 chars | OK 1; Article | OK |
| `/page140_storage-storage-repairs` | 200 | 140 storage storage repairs \| Knox Demand | 140 storage storage repairs | 120 chars | OK 1; Article | OK |
| `/page141_handyman-handyman-checklist` | 200 | 141 handyman handyman checklist \| Knox Demand | 141 handyman handyman checklist | 112 chars | OK 1; Article | OK |
| `/page142_appliances-appliance-repair-checklist` | 200 | 142 appliances appliance repair checklist \| Knox Demand | 142 appliances appliance repair checklist | 134 chars | OK 1; Article | OK |
| `/page142_contractors-contractor-checklist` | 200 | 142 contractors contractor checklist \| Knox Demand | 142 contractors contractor checklist | 117 chars | OK 1; Article | OK |
| `/page142_hearing-hearing-repairs-near-me` | 200 | 142 hearing hearing repairs near me \| Knox Demand | 142 hearing hearing repairs near me | 128 chars | OK 1; Article | OK |
| `/page142_home-improvement-home-improvement-checklist` | 200 | 142 home improvement home improvement checklist \| Knox Demand | 142 home improvement home improvement checklist | 128 chars | OK 1; Article | title 61>60 |
| `/page142_pest_control-pest_control-repair` | 200 | 142 pest control pest control repair \| Knox Demand | 142 pest control pest control repair | 129 chars | OK 1; Article | OK |
| `/page142_storage-storage-repair-checklist` | 200 | 142 storage storage repair checklist \| Knox Demand | 142 storage storage repair checklist | 129 chars | OK 1; Article | OK |
| `/page143_handyman-handyman-home` | 200 | 143 handyman handyman home \| Knox Demand | 143 handyman handyman home | 107 chars | OK 1; Article | OK |
| `/page144_appliances-appliance-home-repair` | 200 | 144 appliances appliance home repair \| Knox Demand | 144 appliances appliance home repair | 129 chars | OK 1; Article | OK |
| `/page144_contractors-contractor-home` | 200 | 144 contractors contractor home \| Knox Demand | 144 contractors contractor home | 112 chars | OK 1; Article | OK |
| `/page144_footwear-footwear-repair` | 200 | 144 footwear footwear repair \| Knox Demand | 144 footwear footwear repair | 121 chars | OK 1; Article | OK |
| `/page144_home-improvement-home-improvement-home` | 200 | 144 home improvement home improvement home \| Knox Demand | 144 home improvement home improvement home | 123 chars | OK 1; Article | OK |
| `/page144_pest_control-pest_control-repair-near-me` | 200 | 144 pest control pest control repair near me \| Knox Demand | 144 pest control pest control repair near me | 137 chars | OK 1; Article | OK |
| `/page144_storage-storage-home-repair` | 200 | 144 storage storage home repair \| Knox Demand | 144 storage storage home repair | 124 chars | OK 1; Article | OK |
| `/page145_handyman-handyman-guide` | 200 | 145 handyman handyman guide \| Knox Demand | 145 handyman handyman guide | 108 chars | OK 1; Article | OK |
| `/page146_appliances-appliance-repair-guide` | 200 | 146 appliances appliance repair guide \| Knox Demand | 146 appliances appliance repair guide | 130 chars | OK 1; Article | OK |
| `/page146_contractors-contractor-guide` | 200 | 146 contractors contractor guide \| Knox Demand | 146 contractors contractor guide | 113 chars | OK 1; Article | OK |
| `/page146_footwear-footwear-repair-near-me` | 200 | 146 footwear footwear repair near me \| Knox Demand | 146 footwear footwear repair near me | 129 chars | OK 1; Article | OK |
| `/page146_home-improvement-home-improvement-guide` | 200 | 146 home improvement home improvement guide \| Knox Demand | 146 home improvement home improvement guide | 124 chars | OK 1; Article | OK |
| `/page146_pest_control-pest_control-repair-tips` | 200 | 146 pest control pest control repair tips \| Knox Demand | 146 pest control pest control repair tips | 134 chars | OK 1; Article | OK |
| `/page146_storage-storage-repair-guide` | 200 | 146 storage storage repair guide \| Knox Demand | 146 storage storage repair guide | 125 chars | OK 1; Article | OK |
| `/page147_handyman-handyman-cost` | 200 | 147 handyman handyman cost \| Knox Demand | 147 handyman handyman cost | 107 chars | OK 1; Article | OK |
| `/page148_appliances-appliance-repair-cost` | 200 | 148 appliances appliance repair cost \| Knox Demand | 148 appliances appliance repair cost | 129 chars | OK 1; Article | OK |
| `/page148_contractors-contractor-cost` | 200 | 148 contractors contractor cost \| Knox Demand | 148 contractors contractor cost | 112 chars | OK 1; Article | OK |
| `/page148_footwear-footwear-repair-tips` | 200 | 148 footwear footwear repair tips \| Knox Demand | 148 footwear footwear repair tips | 126 chars | OK 1; Article | OK |
| `/page148_home-improvement-home-improvement-cost` | 200 | 148 home improvement home improvement cost \| Knox Demand | 148 home improvement home improvement cost | 123 chars | OK 1; Article | OK |
| `/page148_pest_control-pest_control-repairs` | 200 | 148 pest control pest control repairs \| Knox Demand | 148 pest control pest control repairs | 130 chars | OK 1; Article | OK |
| `/page148_storage-storage-repair-cost` | 200 | 148 storage storage repair cost \| Knox Demand | 148 storage storage repair cost | 124 chars | OK 1; Article | OK |
| `/page149_handyman-handyman-services` | 200 | 149 handyman handyman services \| Knox Demand | 149 handyman handyman services | 111 chars | OK 1; Article | OK |
| `/page15-checklist` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | How to Build a Home Maintenance Checklist | 98 chars | OK 1; FAQPage | OK |
| `/page150_appliances-appliance-repair-services` | 200 | 150 appliances appliance repair services \| Knox Demand | 150 appliances appliance repair services | 133 chars | OK 1; Article | OK |
| `/page150_contractors-contractor-services` | 200 | 150 contractors contractor services \| Knox Demand | 150 contractors contractor services | 116 chars | OK 1; Article | OK |
| `/page150_footwear-footwear-repairs` | 200 | 150 footwear footwear repairs \| Knox Demand | 150 footwear footwear repairs | 122 chars | OK 1; Article | OK |
| `/page150_home-improvement-home-improvement-services` | 200 | 150 home improvement home improvement services \| Knox Demand | 150 home improvement home improvement services | 127 chars | OK 1; Article | OK |
| `/page150_pest_control-pest_control-repair-checklist` | 200 | 150 pest control pest control repair checklist \| Knox Demand | 150 pest control pest control repair checklist | 139 chars | OK 1; Article | OK |
| `/page150_storage-storage-repair-services` | 200 | 150 storage storage repair services \| Knox Demand | 150 storage storage repair services | 128 chars | OK 1; Article | OK |
| `/page151_handyman-handymen-near-me` | 200 | 151 handyman handymen near me \| Knox Demand | 151 handyman handymen near me | 110 chars | OK 1; Article | OK |
| `/page152_appliances-appliance-repairs-near-me` | 200 | 152 appliances appliance repairs near me \| Knox Demand | 152 appliances appliance repairs near me | 133 chars | OK 1; Article | OK |
| `/page152_contractors-contractors-near-me` | 200 | 152 contractors contractors near me \| Knox Demand | 152 contractors contractors near me | 116 chars | OK 1; Article | OK |
| `/page152_footwear-footwear-repair-checklist` | 200 | 152 footwear footwear repair checklist \| Knox Demand | 152 footwear footwear repair checklist | 131 chars | OK 1; Article | OK |
| `/page152_home-improvement-home-improvements-near-me` | 200 | 152 home improvement home improvements near me \| Knox Demand | 152 home improvement home improvements near me | 127 chars | OK 1; Article | OK |
| `/page152_pest_control-pest_control-home-repair` | 200 | 152 pest control pest control home repair \| Knox Demand | 152 pest control pest control home repair | 134 chars | OK 1; Article | OK |
| `/page152_storage-storage-repairs-near-me` | 200 | 152 storage storage repairs near me \| Knox Demand | 152 storage storage repairs near me | 128 chars | OK 1; Article | OK |
| `/page153_DIY-diy` | 200 | 153 DIY diy \| Knox Demand | 153 DIY diy | 92 chars | OK 1; Article | OK |
| `/page154_clothing-clothing-repair` | 200 | 154 clothing clothing repair \| Knox Demand | 154 clothing clothing repair | 121 chars | OK 1; Article | OK |
| `/page154_footwear-footwear-home-repair` | 200 | 154 footwear footwear home repair \| Knox Demand | 154 footwear footwear home repair | 126 chars | OK 1; Article | OK |
| `/page154_home-home-repair` | 200 | 154 home home repair \| Knox Demand | 154 home home repair | 113 chars | OK 1; Article | OK |
| `/page154_home-repair-services-home-repair-services` | 200 | 154 home repair services home repair services \| Knox Demand | 154 home repair services home repair services | 126 chars | OK 1; Article | OK |
| `/page154_pest_control-pest_control-repair-guide` | 200 | 154 pest control pest control repair guide \| Knox Demand | 154 pest control pest control repair guide | 135 chars | OK 1; Article | OK |
| `/page154_repair-service-repair-service` | 200 | 154 repair service repair service \| Knox Demand | 154 repair service repair service | 114 chars | OK 1; Article | OK |
| `/page155_DIY-diy-near-me` | 200 | 155 DIY diy near me \| Knox Demand | 155 DIY diy near me | 100 chars | OK 1; Article | OK |
| `/page156_clothing-clothing-repair-near-me` | 200 | 156 clothing clothing repair near me \| Knox Demand | 156 clothing clothing repair near me | 129 chars | OK 1; Article | OK |
| `/page156_footwear-footwear-repair-guide` | 200 | 156 footwear footwear repair guide \| Knox Demand | 156 footwear footwear repair guide | 127 chars | OK 1; Article | OK |
| `/page156_home-home-repair-near-me` | 200 | 156 home home repair near me \| Knox Demand | 156 home home repair near me | 121 chars | OK 1; Article | OK |
| `/page156_home-repair-services-home-repair-services-near-me` | 200 | 156 home repair services home repair services near me \| Knox Demand | 156 home repair services home repair services near me | 134 chars | OK 1; Article | title 67>60 |
| `/page156_pest_control-pest_control-repair-cost` | 200 | 156 pest control pest control repair cost \| Knox Demand | 156 pest control pest control repair cost | 134 chars | OK 1; Article | OK |
| `/page156_repair-service-repair-service-near-me` | 200 | 156 repair service repair service near me \| Knox Demand | 156 repair service repair service near me | 122 chars | OK 1; Article | OK |
| `/page157_DIY-diy-tips` | 200 | 157 DIY diy tips \| Knox Demand | 157 DIY diy tips | 97 chars | OK 1; Article | OK |
| `/page158_clothing-clothing-repair-tips` | 200 | 158 clothing clothing repair tips \| Knox Demand | 158 clothing clothing repair tips | 126 chars | OK 1; Article | OK |
| `/page158_footwear-footwear-repair-cost` | 200 | 158 footwear footwear repair cost \| Knox Demand | 158 footwear footwear repair cost | 126 chars | OK 1; Article | OK |
| `/page158_home-home-repair-tips` | 200 | 158 home home repair tips \| Knox Demand | 158 home home repair tips | 118 chars | OK 1; Article | OK |
| `/page158_home-repair-services-home-repair-services-tips` | 200 | 158 home repair services home repair services tips \| Knox Demand | 158 home repair services home repair services tips | 131 chars | OK 1; Article | title 64>60 |
| `/page158_pest_control-pest_control-repair-services` | 200 | 158 pest control pest control repair services \| Knox Demand | 158 pest control pest control repair services | 138 chars | OK 1; Article | OK |
| `/page158_repair-service-repair-service-tips` | 200 | 158 repair service repair service tips \| Knox Demand | 158 repair service repair service tips | 119 chars | OK 1; Article | OK |
| `/page159_DIY-diys` | 200 | 159 DIY diys \| Knox Demand | 159 DIY diys | 93 chars | OK 1; Article | OK |
| `/page16-pipe` | 200 | 16 pipe \| Knox Demand | 16 pipe | 64 chars | OK 1; FAQPage | OK |
| `/page160_clothing-clothing-repairs` | 200 | 160 clothing clothing repairs \| Knox Demand | 160 clothing clothing repairs | 122 chars | OK 1; Article | OK |
| `/page160_footwear-footwear-repair-services` | 200 | 160 footwear footwear repair services \| Knox Demand | 160 footwear footwear repair services | 130 chars | OK 1; Article | OK |
| `/page160_home-home-repairs` | 200 | 160 home home repairs \| Knox Demand | 160 home home repairs | 114 chars | OK 1; Article | OK |
| `/page160_home-repair-services-home-repair-services-and-repairs` | 200 | 160 home repair services home repair services and repairs \| Knox Demand | 160 home repair services home repair services and repairs | 138 chars | OK 1; Article | title 71>60 |
| `/page160_pest_control-pest_control-repairs-near-me` | 200 | 160 pest control pest control repairs near me \| Knox Demand | 160 pest control pest control repairs near me | 138 chars | OK 1; Article | OK |
| `/page160_repair-service-repair-services` | 200 | 160 repair service repair services \| Knox Demand | 160 repair service repair services | 115 chars | OK 1; Article | OK |
| `/page161_DIY-diy-checklist` | 200 | 161 DIY diy checklist \| Knox Demand | 161 DIY diy checklist | 102 chars | OK 1; Article | OK |
| `/page162_clothing-clothing-repair-checklist` | 200 | 162 clothing clothing repair checklist \| Knox Demand | 162 clothing clothing repair checklist | 131 chars | OK 1; Article | OK |
| `/page162_dryer-dryer-repair` | 200 | 162 dryer dryer repair \| Knox Demand | 162 dryer dryer repair | 115 chars | OK 1; Article | OK |
| `/page162_footwear-footwear-repairs-near-me` | 200 | 162 footwear footwear repairs near me \| Knox Demand | 162 footwear footwear repairs near me | 130 chars | OK 1; Article | OK |
| `/page162_home-home-repair-checklist` | 200 | 162 home home repair checklist \| Knox Demand | 162 home home repair checklist | 123 chars | OK 1; Article | OK |
| `/page162_home-repair-services-home-repair-services-near-me` | 200 | 162 home repair services home repair services near me \| Knox Demand | 162 home repair services home repair services near me | 134 chars | OK 1; Article | title 67>60 |
| `/page162_repair-service-repair-service-checklist` | 200 | 162 repair service repair service checklist \| Knox Demand | 162 repair service repair service checklist | 124 chars | OK 1; Article | OK |
| `/page163_DIY-diy-home` | 200 | 163 DIY diy home \| Knox Demand | 163 DIY diy home | 97 chars | OK 1; Article | OK |
| `/page164_clothing-clothing-home-repair` | 200 | 164 clothing clothing home repair \| Knox Demand | 164 clothing clothing home repair | 126 chars | OK 1; Article | OK |
| `/page164_dryer-dryer-repair-near-me` | 200 | 164 dryer dryer repair near me \| Knox Demand | 164 dryer dryer repair near me | 123 chars | OK 1; Article | OK |
| `/page164_home-home-home-repair` | 200 | 164 home home home repair \| Knox Demand | 164 home home home repair | 118 chars | OK 1; Article | OK |
| `/page164_home-repair-services-home-repair-services-companies` | 200 | 164 home repair services home repair services companies \| Knox Demand | 164 home repair services home repair services companies | 136 chars | OK 1; Article | title 69>60 |
| `/page164_repair-service-repair-home-service` | 200 | 164 repair service repair home service \| Knox Demand | 164 repair service repair home service | 119 chars | OK 1; Article | OK |
| `/page164_watch-watch-repair` | 200 | 164 watch watch repair \| Knox Demand | 164 watch watch repair | 115 chars | OK 1; Article | OK |
| `/page165_DIY-diy-guide` | 200 | 165 DIY diy guide \| Knox Demand | 165 DIY diy guide | 98 chars | OK 1; Article | OK |
| `/page166_clothing-clothing-repair-guide` | 200 | 166 clothing clothing repair guide \| Knox Demand | 166 clothing clothing repair guide | 127 chars | OK 1; Article | OK |
| `/page166_dryer-dryer-repair-tips` | 200 | 166 dryer dryer repair tips \| Knox Demand | 166 dryer dryer repair tips | 120 chars | OK 1; Article | OK |
| `/page166_home-home-repair-guide` | 200 | 166 home home repair guide \| Knox Demand | 166 home home repair guide | 119 chars | OK 1; Article | OK |
| `/page166_home-repair-services-home-repair-services-cities` | 200 | 166 home repair services home repair services cities \| Knox Demand | 166 home repair services home repair services cities | 133 chars | OK 1; Article | title 66>60 |
| `/page166_repair-service-repair-service-guide` | 200 | 166 repair service repair service guide \| Knox Demand | 166 repair service repair service guide | 120 chars | OK 1; Article | OK |
| `/page166_watch-watch-repair-near-me` | 200 | 166 watch watch repair near me \| Knox Demand | 166 watch watch repair near me | 123 chars | OK 1; Article | OK |
| `/page167_DIY-diy-cost` | 200 | 167 DIY diy cost \| Knox Demand | 167 DIY diy cost | 97 chars | OK 1; Article | OK |
| `/page168_clothing-clothing-repair-cost` | 200 | 168 clothing clothing repair cost \| Knox Demand | 168 clothing clothing repair cost | 126 chars | OK 1; Article | OK |
| `/page168_dryer-dryer-repairs` | 200 | 168 dryer dryer repairs \| Knox Demand | 168 dryer dryer repairs | 116 chars | OK 1; Article | OK |
| `/page168_home-home-repair-cost` | 200 | 168 home home repair cost \| Knox Demand | 168 home home repair cost | 118 chars | OK 1; Article | OK |
| `/page168_home-repair-services-home-repair-services-providers` | 200 | 168 home repair services home repair services providers \| Knox Demand | 168 home repair services home repair services providers | 136 chars | OK 1; Article | title 69>60 |
| `/page168_repair-service-repair-service-cost` | 200 | 168 repair service repair service cost \| Knox Demand | 168 repair service repair service cost | 119 chars | OK 1; Article | OK |
| `/page168_watch-watch-repair-tips` | 200 | 168 watch watch repair tips \| Knox Demand | 168 watch watch repair tips | 120 chars | OK 1; Article | OK |
| `/page169_DIY-diy-services` | 200 | 169 DIY diy services \| Knox Demand | 169 DIY diy services | 101 chars | OK 1; Article | OK |
| `/page17-bathroom-sink` | 200 | How to Fix a Bathroom Sink Leak (No Plumber Needed) | How to Fix a Bathroom Sink Leak | 134 chars | OK 1; FAQPage | OK |
| `/page170_clothing-clothing-repair-services` | 200 | 170 clothing clothing repair services \| Knox Demand | 170 clothing clothing repair services | 130 chars | OK 1; Article | OK |
| `/page170_dryer-dryer-repair-checklist` | 200 | 170 dryer dryer repair checklist \| Knox Demand | 170 dryer dryer repair checklist | 125 chars | OK 1; Article | OK |
| `/page170_home-home-repair-services` | 200 | 170 home home repair services \| Knox Demand | 170 home home repair services | 122 chars | OK 1; Article | OK |
| `/page170_home-repair-services-home-repair-services-nationwide` | 200 | 170 home repair services home repair services nationwide \| Knox Demand | 170 home repair services home repair services nationwide | 137 chars | OK 1; Article | title 70>60 |
| `/page170_repair-service-repair-service-providers` | 200 | 170 repair service repair service providers \| Knox Demand | 170 repair service repair service providers | 124 chars | OK 1; Article | OK |
| `/page170_watch-watch-repairs` | 200 | 170 watch watch repairs \| Knox Demand | 170 watch watch repairs | 116 chars | OK 1; Article | OK |
| `/page171_DIY-diys-near-me` | 200 | 171 DIY diys near me \| Knox Demand | 171 DIY diys near me | 101 chars | OK 1; Article | OK |
| `/page172_clothing-clothing-repairs-near-me` | 200 | 172 clothing clothing repairs near me \| Knox Demand | 172 clothing clothing repairs near me | 130 chars | OK 1; Article | OK |
| `/page172_dryer-dryer-home-repair` | 200 | 172 dryer dryer home repair \| Knox Demand | 172 dryer dryer home repair | 120 chars | OK 1; Article | OK |
| `/page172_home-home-repairs-near-me` | 200 | 172 home home repairs near me \| Knox Demand | 172 home home repairs near me | 122 chars | OK 1; Article | OK |
| `/page172_home-repair-services-home-repair-services-by-city` | 200 | 172 home repair services home repair services by city \| Knox Demand | 172 home repair services home repair services by city | 134 chars | OK 1; Article | title 67>60 |
| `/page172_repair-service-repair-service-near-me` | 200 | 172 repair service repair service near me \| Knox Demand | 172 repair service repair service near me | 122 chars | OK 1; Article | OK |
| `/page172_watch-watch-repair-checklist` | 200 | 172 watch watch repair checklist \| Knox Demand | 172 watch watch repair checklist | 125 chars | OK 1; Article | OK |
| `/page173_home-improvement-home-improvement` | 200 | 173 home improvement home improvement \| Knox Demand | 173 home improvement home improvement | 118 chars | OK 1; Article | OK |
| `/page174_dryer-dryer-repair-guide` | 200 | 174 dryer dryer repair guide \| Knox Demand | 174 dryer dryer repair guide | 121 chars | OK 1; Article | OK |
| `/page174_fabric-fabric-repair` | 200 | 174 fabric fabric repair \| Knox Demand | 174 fabric fabric repair | 117 chars | OK 1; Article | OK |
| `/page174_help-help-repair` | 200 | 174 help help repair \| Knox Demand | 174 help help repair | 113 chars | OK 1; Article | OK |
| `/page174_home-repair-services-home-repair-services-for-seniors` | 200 | 174 home repair services home repair services for seniors \| Knox Demand | 174 home repair services home repair services for seniors | 138 chars | OK 1; Article | title 71>60 |
| `/page174_maintenance-maintenance` | 200 | 174 maintenance maintenance \| Knox Demand | 174 maintenance maintenance | 108 chars | OK 1; Article | OK |
| `/page174_watch-watch-home-repair` | 200 | 174 watch watch home repair \| Knox Demand | 174 watch watch home repair | 120 chars | OK 1; Article | OK |
| `/page175_home-improvement-home-improvement-near-me` | 200 | 175 home improvement home improvement near me \| Knox Demand | 175 home improvement home improvement near me | 126 chars | OK 1; Article | OK |
| `/page176_dryer-dryer-repair-cost` | 200 | 176 dryer dryer repair cost \| Knox Demand | 176 dryer dryer repair cost | 120 chars | OK 1; Article | OK |
| `/page176_fabric-fabric-repair-near-me` | 200 | 176 fabric fabric repair near me \| Knox Demand | 176 fabric fabric repair near me | 125 chars | OK 1; Article | OK |
| `/page176_help-help-repair-near-me` | 200 | 176 help help repair near me \| Knox Demand | 176 help help repair near me | 121 chars | OK 1; Article | OK |
| `/page176_local-home-repairs-local-home-repair` | 200 | 176 local home repairs local home repair \| Knox Demand | 176 local home repairs local home repair | 121 chars | OK 1; Article | OK |
| `/page176_maintenance-maintenance-near-me` | 200 | 176 maintenance maintenance near me \| Knox Demand | 176 maintenance maintenance near me | 116 chars | OK 1; Article | OK |
| `/page176_watch-watch-repair-guide` | 200 | 176 watch watch repair guide \| Knox Demand | 176 watch watch repair guide | 121 chars | OK 1; Article | OK |
| `/page177_home-improvement-home-improvement-tips` | 200 | 177 home improvement home improvement tips \| Knox Demand | 177 home improvement home improvement tips | 123 chars | OK 1; Article | OK |
| `/page178_dryer-dryer-repair-services` | 200 | 178 dryer dryer repair services \| Knox Demand | 178 dryer dryer repair services | 124 chars | OK 1; Article | OK |
| `/page178_fabric-fabric-repair-tips` | 200 | 178 fabric fabric repair tips \| Knox Demand | 178 fabric fabric repair tips | 122 chars | OK 1; Article | OK |
| `/page178_help-help-repair-tips` | 200 | 178 help help repair tips \| Knox Demand | 178 help help repair tips | 118 chars | OK 1; Article | OK |
| `/page178_local-home-repairs-local-home-repair-near-me` | 200 | 178 local home repairs local home repair near me \| Knox Demand | 178 local home repairs local home repair near me | 129 chars | OK 1; Article | title 62>60 |
| `/page178_maintenance-maintenance-tips` | 200 | 178 maintenance maintenance tips \| Knox Demand | 178 maintenance maintenance tips | 113 chars | OK 1; Article | OK |
| `/page178_watch-watch-repair-cost` | 200 | 178 watch watch repair cost \| Knox Demand | 178 watch watch repair cost | 120 chars | OK 1; Article | OK |
| `/page179_home-improvement-home-improvements` | 200 | 179 home improvement home improvements \| Knox Demand | 179 home improvement home improvements | 119 chars | OK 1; Article | OK |
| `/page18-winterize` | 200 | 18 winterize \| Knox Demand | 18 winterize | 69 chars | OK 1; FAQPage | OK |
| `/page180_dryer-dryer-repairs-near-me` | 200 | 180 dryer dryer repairs near me \| Knox Demand | 180 dryer dryer repairs near me | 124 chars | OK 1; Article | OK |
| `/page180_fabric-fabric-repairs` | 200 | 180 fabric fabric repairs \| Knox Demand | 180 fabric fabric repairs | 118 chars | OK 1; Article | OK |
| `/page180_help-help-repairs` | 200 | 180 help help repairs \| Knox Demand | 180 help help repairs | 114 chars | OK 1; Article | OK |
| `/page180_local-home-repairs-local-home-repair-tips` | 200 | 180 local home repairs local home repair tips \| Knox Demand | 180 local home repairs local home repair tips | 126 chars | OK 1; Article | OK |
| `/page180_maintenance-maintenance-services` | 200 | 180 maintenance maintenance services \| Knox Demand | 180 maintenance maintenance services | 117 chars | OK 1; Article | OK |
| `/page180_watch-watch-repair-services` | 200 | 180 watch watch repair services \| Knox Demand | 180 watch watch repair services | 124 chars | OK 1; Article | OK |
| `/page181_home-improvement-home-improvement-checklist` | 200 | 181 home improvement home improvement checklist \| Knox Demand | 181 home improvement home improvement checklist | 128 chars | OK 1; Article | title 61>60 |
| `/page182_fabric-fabric-repair-checklist` | 200 | 182 fabric fabric repair checklist \| Knox Demand | 182 fabric fabric repair checklist | 127 chars | OK 1; Article | OK |
| `/page182_help-help-repair-checklist` | 200 | 182 help help repair checklist \| Knox Demand | 182 help help repair checklist | 123 chars | OK 1; Article | OK |
| `/page182_local-home-repairs-local-home-repairs` | 200 | 182 local home repairs local home repairs \| Knox Demand | 182 local home repairs local home repairs | 122 chars | OK 1; Article | OK |
| `/page182_maintenance-maintenance-checklist` | 200 | 182 maintenance maintenance checklist \| Knox Demand | 182 maintenance maintenance checklist | 118 chars | OK 1; Article | OK |
| `/page182_refrigerator-refrigerator-repair` | 200 | 182 refrigerator refrigerator repair \| Knox Demand | 182 refrigerator refrigerator repair | 129 chars | OK 1; Article | OK |
| `/page182_watch-watch-repairs-near-me` | 200 | 182 watch watch repairs near me \| Knox Demand | 182 watch watch repairs near me | 124 chars | OK 1; Article | OK |
| `/page183_home-improvement-home-improvement-home` | 200 | 183 home improvement home improvement home \| Knox Demand | 183 home improvement home improvement home | 123 chars | OK 1; Article | OK |
| `/page184_fabric-fabric-home-repair` | 200 | 184 fabric fabric home repair \| Knox Demand | 184 fabric fabric home repair | 122 chars | OK 1; Article | OK |
| `/page184_help-help-home-repair` | 200 | 184 help help home repair \| Knox Demand | 184 help help home repair | 118 chars | OK 1; Article | OK |
| `/page184_local-home-repairs-local-home-repair-checklist` | 200 | 184 local home repairs local home repair checklist \| Knox Demand | 184 local home repairs local home repair checklist | 131 chars | OK 1; Article | title 64>60 |
| `/page184_maintenance-maintenance-home` | 200 | 184 maintenance maintenance home \| Knox Demand | 184 maintenance maintenance home | 113 chars | OK 1; Article | OK |
| `/page184_optical-optical-repair` | 200 | 184 optical optical repair \| Knox Demand | 184 optical optical repair | 119 chars | OK 1; Article | OK |
| `/page184_refrigerator-refrigerator-repair-near-me` | 200 | 184 refrigerator refrigerator repair near me \| Knox Demand | 184 refrigerator refrigerator repair near me | 137 chars | OK 1; Article | OK |
| `/page185_home-improvement-home-improvement-guide` | 200 | 185 home improvement home improvement guide \| Knox Demand | 185 home improvement home improvement guide | 124 chars | OK 1; Article | OK |
| `/page186_fabric-fabric-repair-guide` | 200 | 186 fabric fabric repair guide \| Knox Demand | 186 fabric fabric repair guide | 123 chars | OK 1; Article | OK |
| `/page186_help-help-repair-guide` | 200 | 186 help help repair guide \| Knox Demand | 186 help help repair guide | 119 chars | OK 1; Article | OK |
| `/page186_local-home-repairs-local-home-home-repair` | 200 | 186 local home repairs local home home repair \| Knox Demand | 186 local home repairs local home home repair | 126 chars | OK 1; Article | OK |
| `/page186_maintenance-maintenance-guide` | 200 | 186 maintenance maintenance guide \| Knox Demand | 186 maintenance maintenance guide | 114 chars | OK 1; Article | OK |
| `/page186_optical-optical-repair-near-me` | 200 | 186 optical optical repair near me \| Knox Demand | 186 optical optical repair near me | 127 chars | OK 1; Article | OK |
| `/page186_refrigerator-refrigerator-repair-tips` | 200 | 186 refrigerator refrigerator repair tips \| Knox Demand | 186 refrigerator refrigerator repair tips | 134 chars | OK 1; Article | OK |
| `/page187_home-improvement-home-improvement-cost` | 200 | 187 home improvement home improvement cost \| Knox Demand | 187 home improvement home improvement cost | 123 chars | OK 1; Article | OK |
| `/page188_fabric-fabric-repair-cost` | 200 | 188 fabric fabric repair cost \| Knox Demand | 188 fabric fabric repair cost | 122 chars | OK 1; Article | OK |
| `/page188_help-help-repair-cost` | 200 | 188 help help repair cost \| Knox Demand | 188 help help repair cost | 118 chars | OK 1; Article | OK |
| `/page188_local-home-repairs-local-home-repair-guide` | 200 | 188 local home repairs local home repair guide \| Knox Demand | 188 local home repairs local home repair guide | 127 chars | OK 1; Article | OK |
| `/page188_maintenance-maintenance-cost` | 200 | 188 maintenance maintenance cost \| Knox Demand | 188 maintenance maintenance cost | 113 chars | OK 1; Article | OK |
| `/page188_optical-optical-repair-tips` | 200 | 188 optical optical repair tips \| Knox Demand | 188 optical optical repair tips | 124 chars | OK 1; Article | OK |
| `/page188_refrigerator-refrigerator-repairs` | 200 | 188 refrigerator refrigerator repairs \| Knox Demand | 188 refrigerator refrigerator repairs | 130 chars | OK 1; Article | OK |
| `/page189_home-improvement-home-improvement-services` | 200 | 189 home improvement home improvement services \| Knox Demand | 189 home improvement home improvement services | 127 chars | OK 1; Article | OK |
| `/page19-bed-bug-bites` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 \| Knox Demand | How to Get Rid of Bed Bugs — Complete Guide 2026 | 156 chars | OK 1; Article | title 62>60 |
| `/page19-garden-bed` | 200 | 19 garden bed \| Knox Demand | 19 garden bed | 132 chars | OK 1; Article | OK |
| `/page190_fabric-fabric-repair-services` | 200 | 190 fabric fabric repair services \| Knox Demand | 190 fabric fabric repair services | 126 chars | OK 1; Article | OK |
| `/page190_help-help-repair-services` | 200 | 190 help help repair services \| Knox Demand | 190 help help repair services | 122 chars | OK 1; Article | OK |
| `/page190_local-home-repairs-local-home-repair-cost` | 200 | 190 local home repairs local home repair cost \| Knox Demand | 190 local home repairs local home repair cost | 126 chars | OK 1; Article | OK |
| `/page190_maintenance-maintenance-providers` | 200 | 190 maintenance maintenance providers \| Knox Demand | 190 maintenance maintenance providers | 118 chars | OK 1; Article | OK |
| `/page190_optical-optical-repairs` | 200 | 190 optical optical repairs \| Knox Demand | 190 optical optical repairs | 120 chars | OK 1; Article | OK |
| `/page190_refrigerator-refrigerator-repair-checklist` | 200 | 190 refrigerator refrigerator repair checklist \| Knox Demand | 190 refrigerator refrigerator repair checklist | 139 chars | OK 1; Article | OK |
| `/page191_home-improvement-home-improvements-near-me` | 200 | 191 home improvement home improvements near me \| Knox Demand | 191 home improvement home improvements near me | 127 chars | OK 1; Article | OK |
| `/page192_fabric-fabric-repairs-near-me` | 200 | 192 fabric fabric repairs near me \| Knox Demand | 192 fabric fabric repairs near me | 126 chars | OK 1; Article | OK |
| `/page192_help-help-repairs-near-me` | 200 | 192 help help repairs near me \| Knox Demand | 192 help help repairs near me | 122 chars | OK 1; Article | OK |
| `/page192_local-home-repairs-local-home-repair-services` | 200 | 192 local home repairs local home repair services \| Knox Demand | 192 local home repairs local home repair services | 130 chars | OK 1; Article | title 63>60 |
| `/page192_maintenance-maintenance-near-me` | 200 | 192 maintenance maintenance near me \| Knox Demand | 192 maintenance maintenance near me | 116 chars | OK 1; Article | OK |
| `/page192_optical-optical-repair-checklist` | 200 | 192 optical optical repair checklist \| Knox Demand | 192 optical optical repair checklist | 129 chars | OK 1; Article | OK |
| `/page192_refrigerator-refrigerator-home-repair` | 200 | 192 refrigerator refrigerator home repair \| Knox Demand | 192 refrigerator refrigerator home repair | 134 chars | OK 1; Article | OK |
| `/page193_home-repair-home-repair` | 200 | 193 home repair home repair \| Knox Demand | 193 home repair home repair | 108 chars | OK 1; Article | OK |
| `/page194_fix-fix-repair` | 200 | 194 fix fix repair \| Knox Demand | 194 fix fix repair | 111 chars | OK 1; Article | OK |
| `/page194_handyman-handyman` | 200 | 194 handyman handyman \| Knox Demand | 194 handyman handyman | 102 chars | OK 1; Article | OK |
| `/page194_local-home-repairs-local-home-repairs-near-me` | 200 | 194 local home repairs local home repairs near me \| Knox Demand | 194 local home repairs local home repairs near me | 130 chars | OK 1; Article | title 63>60 |
| `/page194_optical-optical-home-repair` | 200 | 194 optical optical home repair \| Knox Demand | 194 optical optical home repair | 124 chars | OK 1; Article | OK |
| `/page194_refrigerator-refrigerator-repair-guide` | 200 | 194 refrigerator refrigerator repair guide \| Knox Demand | 194 refrigerator refrigerator repair guide | 135 chars | OK 1; Article | OK |
| `/page195_home-repair-home-repair-near-me` | 200 | 195 home repair home repair near me \| Knox Demand | 195 home repair home repair near me | 116 chars | OK 1; Article | OK |
| `/page196_fix-fix-repair-near-me` | 200 | 196 fix fix repair near me \| Knox Demand | 196 fix fix repair near me | 119 chars | OK 1; Article | OK |
| `/page196_handyman-handyman-near-me` | 200 | 196 handyman handyman near me \| Knox Demand | 196 handyman handyman near me | 110 chars | OK 1; Article | OK |
| `/page196_optical-optical-repair-guide` | 200 | 196 optical optical repair guide \| Knox Demand | 196 optical optical repair guide | 125 chars | OK 1; Article | OK |
| `/page196_refrigerator-refrigerator-repair-cost` | 200 | 196 refrigerator refrigerator repair cost \| Knox Demand | 196 refrigerator refrigerator repair cost | 134 chars | OK 1; Article | OK |
| `/page197_home-repair-home-repair-tips` | 200 | 197 home repair home repair tips \| Knox Demand | 197 home repair home repair tips | 113 chars | OK 1; Article | OK |
| `/page198_fix-fix-repair-tips` | 200 | 198 fix fix repair tips \| Knox Demand | 198 fix fix repair tips | 116 chars | OK 1; Article | OK |
| `/page198_handyman-handyman-tips` | 200 | 198 handyman handyman tips \| Knox Demand | 198 handyman handyman tips | 107 chars | OK 1; Article | OK |
| `/page198_optical-optical-repair-cost` | 200 | 198 optical optical repair cost \| Knox Demand | 198 optical optical repair cost | 124 chars | OK 1; Article | OK |
| `/page198_refrigerator-refrigerator-repair-services` | 200 | 198 refrigerator refrigerator repair services \| Knox Demand | 198 refrigerator refrigerator repair services | 138 chars | OK 1; Article | OK |
| `/page199_home-repair-home-repairs` | 200 | 199 home repair home repairs \| Knox Demand | 199 home repair home repairs | 109 chars | OK 1; Article | OK |
| `/page20-toddler-bed` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 154 chars | OK 1; Article | title 61>60 |
| `/page200_fix-fix-repairs` | 200 | 200 fix fix repairs \| Knox Demand | 200 fix fix repairs | 112 chars | OK 1; Article | OK |
| `/page200_handyman-handymen` | 200 | 200 handyman handymen \| Knox Demand | 200 handyman handymen | 102 chars | OK 1; Article | OK |
| `/page200_optical-optical-repair-services` | 200 | 200 optical optical repair services \| Knox Demand | 200 optical optical repair services | 128 chars | OK 1; Article | OK |
| `/page200_refrigerator-refrigerator-repairs-near-me` | 200 | 200 refrigerator refrigerator repairs near me \| Knox Demand | 200 refrigerator refrigerator repairs near me | 138 chars | OK 1; Article | OK |
| `/page201_home-repair-home-repair-checklist` | 200 | 201 home repair home repair checklist \| Knox Demand | 201 home repair home repair checklist | 118 chars | OK 1; Article | OK |
| `/page202_fix-fix-repair-checklist` | 200 | 202 fix fix repair checklist \| Knox Demand | 202 fix fix repair checklist | 121 chars | OK 1; Article | OK |
| `/page202_handyman-handyman-checklist` | 200 | 202 handyman handyman checklist \| Knox Demand | 202 handyman handyman checklist | 112 chars | OK 1; Article | OK |
| `/page202_optical-optical-repairs-near-me` | 200 | 202 optical optical repairs near me \| Knox Demand | 202 optical optical repairs near me | 128 chars | OK 1; Article | OK |
| `/page202_oven-oven-repair` | 200 | 202 oven oven repair \| Knox Demand | 202 oven oven repair | 113 chars | OK 1; Article | OK |
| `/page203_home-repair-home-home-repair` | 200 | 203 home repair home home repair \| Knox Demand | 203 home repair home home repair | 113 chars | OK 1; Article | OK |
| `/page204_fix-fix-home-repair` | 200 | 204 fix fix home repair \| Knox Demand | 204 fix fix home repair | 116 chars | OK 1; Article | OK |
| `/page204_handyman-handyman-home` | 200 | 204 handyman handyman home \| Knox Demand | 204 handyman handyman home | 107 chars | OK 1; Article | OK |
| `/page204_jewelry-jewelry-repair` | 200 | 204 jewelry jewelry repair \| Knox Demand | 204 jewelry jewelry repair | 119 chars | OK 1; Article | OK |
| `/page204_oven-oven-repair-near-me` | 200 | 204 oven oven repair near me \| Knox Demand | 204 oven oven repair near me | 121 chars | OK 1; Article | OK |
| `/page205_home-repair-home-repair-guide` | 200 | 205 home repair home repair guide \| Knox Demand | 205 home repair home repair guide | 114 chars | OK 1; Article | OK |
| `/page206_fix-fix-repair-guide` | 200 | 206 fix fix repair guide \| Knox Demand | 206 fix fix repair guide | 117 chars | OK 1; Article | OK |
| `/page206_handyman-handyman-guide` | 200 | 206 handyman handyman guide \| Knox Demand | 206 handyman handyman guide | 108 chars | OK 1; Article | OK |
| `/page206_jewelry-jewelry-repair-near-me` | 200 | 206 jewelry jewelry repair near me \| Knox Demand | 206 jewelry jewelry repair near me | 127 chars | OK 1; Article | OK |
| `/page206_oven-oven-repair-tips` | 200 | 206 oven oven repair tips \| Knox Demand | 206 oven oven repair tips | 118 chars | OK 1; Article | OK |
| `/page207_home-repair-home-repair-cost` | 200 | 207 home repair home repair cost \| Knox Demand | 207 home repair home repair cost | 113 chars | OK 1; Article | OK |
| `/page208_fix-fix-repair-cost` | 200 | 208 fix fix repair cost \| Knox Demand | 208 fix fix repair cost | 116 chars | OK 1; Article | OK |
| `/page208_handyman-handyman-cost` | 200 | 208 handyman handyman cost \| Knox Demand | 208 handyman handyman cost | 107 chars | OK 1; Article | OK |
| `/page208_jewelry-jewelry-repair-tips` | 200 | 208 jewelry jewelry repair tips \| Knox Demand | 208 jewelry jewelry repair tips | 124 chars | OK 1; Article | OK |
| `/page208_oven-oven-repairs` | 200 | 208 oven oven repairs \| Knox Demand | 208 oven oven repairs | 114 chars | OK 1; Article | OK |
| `/page209_home-repair-home-repair-services` | 200 | 209 home repair home repair services \| Knox Demand | 209 home repair home repair services | 117 chars | OK 1; Article | OK |
| `/page21-mattress` | 200 | 21 mattress \| Knox Demand | 21 mattress | 150 chars | OK 1; Article | OK |
| `/page210_fix-fix-repair-services` | 200 | 210 fix fix repair services \| Knox Demand | 210 fix fix repair services | 120 chars | OK 1; Article | OK |
| `/page210_handyman-handyman-services` | 200 | 210 handyman handyman services \| Knox Demand | 210 handyman handyman services | 111 chars | OK 1; Article | OK |
| `/page210_jewelry-jewelry-repairs` | 200 | 210 jewelry jewelry repairs \| Knox Demand | 210 jewelry jewelry repairs | 120 chars | OK 1; Article | OK |
| `/page210_oven-oven-repair-checklist` | 200 | 210 oven oven repair checklist \| Knox Demand | 210 oven oven repair checklist | 123 chars | OK 1; Article | OK |
| `/page211_home-repair-home-repairs-near-me` | 200 | 211 home repair home repairs near me \| Knox Demand | 211 home repair home repairs near me | 117 chars | OK 1; Article | OK |
| `/page212_fix-fix-repairs-near-me` | 200 | 212 fix fix repairs near me \| Knox Demand | 212 fix fix repairs near me | 120 chars | OK 1; Article | OK |
| `/page212_handyman-handymen-near-me` | 200 | 212 handyman handymen near me \| Knox Demand | 212 handyman handymen near me | 110 chars | OK 1; Article | OK |
| `/page212_jewelry-jewelry-repair-checklist` | 200 | 212 jewelry jewelry repair checklist \| Knox Demand | 212 jewelry jewelry repair checklist | 129 chars | OK 1; Article | OK |
| `/page212_oven-oven-home-repair` | 200 | 212 oven oven home repair \| Knox Demand | 212 oven oven home repair | 118 chars | OK 1; Article | OK |
| `/page214_DIY-diy` | 200 | 214 DIY diy \| Knox Demand | 214 DIY diy | 92 chars | OK 1; Article | OK |
| `/page214_jewelry-jewelry-home-repair` | 200 | 214 jewelry jewelry home repair \| Knox Demand | 214 jewelry jewelry home repair | 124 chars | OK 1; Article | OK |
| `/page214_oven-oven-repair-guide` | 200 | 214 oven oven repair guide \| Knox Demand | 214 oven oven repair guide | 119 chars | OK 1; Article | OK |
| `/page216_DIY-diy-near-me` | 200 | 216 DIY diy near me \| Knox Demand | 216 DIY diy near me | 100 chars | OK 1; Article | OK |
| `/page216_jewelry-jewelry-repair-guide` | 200 | 216 jewelry jewelry repair guide \| Knox Demand | 216 jewelry jewelry repair guide | 125 chars | OK 1; Article | OK |
| `/page216_oven-oven-repair-cost` | 200 | 216 oven oven repair cost \| Knox Demand | 216 oven oven repair cost | 118 chars | OK 1; Article | OK |
| `/page218_DIY-diy-tips` | 200 | 218 DIY diy tips \| Knox Demand | 218 DIY diy tips | 97 chars | OK 1; Article | OK |
| `/page218_jewelry-jewelry-repair-cost` | 200 | 218 jewelry jewelry repair cost \| Knox Demand | 218 jewelry jewelry repair cost | 124 chars | OK 1; Article | OK |
| `/page218_oven-oven-repair-services` | 200 | 218 oven oven repair services \| Knox Demand | 218 oven oven repair services | 122 chars | OK 1; Article | OK |
| `/page220_DIY-diys` | 200 | 220 DIY diys \| Knox Demand | 220 DIY diys | 93 chars | OK 1; Article | OK |
| `/page220_jewelry-jewelry-repair-services` | 200 | 220 jewelry jewelry repair services \| Knox Demand | 220 jewelry jewelry repair services | 128 chars | OK 1; Article | OK |
| `/page220_oven-oven-repairs-near-me` | 200 | 220 oven oven repairs near me \| Knox Demand | 220 oven oven repairs near me | 122 chars | OK 1; Article | OK |
| `/page222_DIY-diy-checklist` | 200 | 222 DIY diy checklist \| Knox Demand | 222 DIY diy checklist | 102 chars | OK 1; Article | OK |
| `/page222_jewelry-jewelry-repairs-near-me` | 200 | 222 jewelry jewelry repairs near me \| Knox Demand | 222 jewelry jewelry repairs near me | 128 chars | OK 1; Article | OK |
| `/page222_sink-sink-repair` | 200 | 222 sink sink repair \| Knox Demand | 222 sink sink repair | 113 chars | OK 1; Article | OK |
| `/page224_DIY-diy-home` | 200 | 224 DIY diy home \| Knox Demand | 224 DIY diy home | 97 chars | OK 1; Article | OK |
| `/page224_electronics-electronics-repair` | 200 | 224 electronics electronics repair \| Knox Demand | 224 electronics electronics repair | 127 chars | OK 1; Article | OK |
| `/page224_sink-sink-repair-near-me` | 200 | 224 sink sink repair near me \| Knox Demand | 224 sink sink repair near me | 121 chars | OK 1; Article | OK |
| `/page226_DIY-diy-guide` | 200 | 226 DIY diy guide \| Knox Demand | 226 DIY diy guide | 98 chars | OK 1; Article | OK |
| `/page226_electronics-electronics-repair-near-me` | 200 | 226 electronics electronics repair near me \| Knox Demand | 226 electronics electronics repair near me | 135 chars | OK 1; Article | OK |
| `/page226_sink-sink-repair-tips` | 200 | 226 sink sink repair tips \| Knox Demand | 226 sink sink repair tips | 118 chars | OK 1; Article | OK |
| `/page228_DIY-diy-cost` | 200 | 228 DIY diy cost \| Knox Demand | 228 DIY diy cost | 97 chars | OK 1; Article | OK |
| `/page228_electronics-electronics-repair-tips` | 200 | 228 electronics electronics repair tips \| Knox Demand | 228 electronics electronics repair tips | 132 chars | OK 1; Article | OK |
| `/page228_sink-sink-repairs` | 200 | 228 sink sink repairs \| Knox Demand | 228 sink sink repairs | 114 chars | OK 1; Article | OK |
| `/page230_DIY-diy-services` | 200 | 230 DIY diy services \| Knox Demand | 230 DIY diy services | 101 chars | OK 1; Article | OK |
| `/page230_electronics-electronics-repairs` | 200 | 230 electronics electronics repairs \| Knox Demand | 230 electronics electronics repairs | 128 chars | OK 1; Article | OK |
| `/page230_sink-sink-repair-checklist` | 200 | 230 sink sink repair checklist \| Knox Demand | 230 sink sink repair checklist | 123 chars | OK 1; Article | OK |
| `/page232_DIY-diys-near-me` | 200 | 232 DIY diys near me \| Knox Demand | 232 DIY diys near me | 101 chars | OK 1; Article | OK |
| `/page232_electronics-electronics-repair-checklist` | 200 | 232 electronics electronics repair checklist \| Knox Demand | 232 electronics electronics repair checklist | 137 chars | OK 1; Article | OK |
| `/page232_sink-sink-home-repair` | 200 | 232 sink sink home repair \| Knox Demand | 232 sink sink home repair | 118 chars | OK 1; Article | OK |
| `/page234_electronics-electronics-home-repair` | 200 | 234 electronics electronics home repair \| Knox Demand | 234 electronics electronics home repair | 132 chars | OK 1; Article | OK |
| `/page234_home-improvement-home-improvement` | 200 | 234 home improvement home improvement \| Knox Demand | 234 home improvement home improvement | 118 chars | OK 1; Article | OK |
| `/page234_sink-sink-repair-guide` | 200 | 234 sink sink repair guide \| Knox Demand | 234 sink sink repair guide | 119 chars | OK 1; Article | OK |
| `/page236_electronics-electronics-repair-guide` | 200 | 236 electronics electronics repair guide \| Knox Demand | 236 electronics electronics repair guide | 133 chars | OK 1; Article | OK |
| `/page236_home-improvement-home-improvement-near-me` | 200 | 236 home improvement home improvement near me \| Knox Demand | 236 home improvement home improvement near me | 126 chars | OK 1; Article | OK |
| `/page236_sink-sink-repair-cost` | 200 | 236 sink sink repair cost \| Knox Demand | 236 sink sink repair cost | 118 chars | OK 1; Article | OK |
| `/page238_electronics-electronics-repair-cost` | 200 | 238 electronics electronics repair cost \| Knox Demand | 238 electronics electronics repair cost | 132 chars | OK 1; Article | OK |
| `/page238_home-improvement-home-improvement-tips` | 200 | 238 home improvement home improvement tips \| Knox Demand | 238 home improvement home improvement tips | 123 chars | OK 1; Article | OK |
| `/page238_sink-sink-repair-services` | 200 | 238 sink sink repair services \| Knox Demand | 238 sink sink repair services | 122 chars | OK 1; Article | OK |
| `/page23_hvac-furnace-repair` | 200 | 23 hvac furnace repair \| Knox Demand | 23 hvac furnace repair | 116 chars | OK 1; Article | OK |
| `/page240_electronics-electronics-repair-services` | 200 | 240 electronics electronics repair services \| Knox Demand | 240 electronics electronics repair services | 136 chars | OK 1; Article | OK |
| `/page240_home-improvement-home-improvements` | 200 | 240 home improvement home improvements \| Knox Demand | 240 home improvement home improvements | 119 chars | OK 1; Article | OK |
| `/page240_sink-sink-repairs-near-me` | 200 | 240 sink sink repairs near me \| Knox Demand | 240 sink sink repairs near me | 122 chars | OK 1; Article | OK |
| `/page242_electronics-electronics-repairs-near-me` | 200 | 242 electronics electronics repairs near me \| Knox Demand | 242 electronics electronics repairs near me | 136 chars | OK 1; Article | OK |
| `/page242_home-improvement-home-improvement-checklist` | 200 | 242 home improvement home improvement checklist \| Knox Demand | 242 home improvement home improvement checklist | 128 chars | OK 1; Article | title 61>60 |
| `/page242_toilet-toilet-repair` | 200 | 242 toilet toilet repair \| Knox Demand | 242 toilet toilet repair | 117 chars | OK 1; Article | OK |
| `/page244_computer-computer-repair` | 200 | 244 computer computer repair \| Knox Demand | 244 computer computer repair | 121 chars | OK 1; Article | OK |
| `/page244_home-improvement-home-improvement-home` | 200 | 244 home improvement home improvement home \| Knox Demand | 244 home improvement home improvement home | 123 chars | OK 1; Article | OK |
| `/page244_toilet-toilet-repair-near-me` | 200 | 244 toilet toilet repair near me \| Knox Demand | 244 toilet toilet repair near me | 125 chars | OK 1; Article | OK |
| `/page246_computer-computer-repair-near-me` | 200 | 246 computer computer repair near me \| Knox Demand | 246 computer computer repair near me | 129 chars | OK 1; Article | OK |
| `/page246_home-improvement-home-improvement-guide` | 200 | 246 home improvement home improvement guide \| Knox Demand | 246 home improvement home improvement guide | 124 chars | OK 1; Article | OK |
| `/page246_toilet-toilet-repair-tips` | 200 | 246 toilet toilet repair tips \| Knox Demand | 246 toilet toilet repair tips | 122 chars | OK 1; Article | OK |
| `/page248_computer-computer-repair-tips` | 200 | 248 computer computer repair tips \| Knox Demand | 248 computer computer repair tips | 126 chars | OK 1; Article | OK |
| `/page248_home-improvement-home-improvement-cost` | 200 | 248 home improvement home improvement cost \| Knox Demand | 248 home improvement home improvement cost | 123 chars | OK 1; Article | OK |
| `/page248_toilet-toilet-repairs` | 200 | 248 toilet toilet repairs \| Knox Demand | 248 toilet toilet repairs | 118 chars | OK 1; Article | OK |
| `/page250_computer-computer-repairs` | 200 | 250 computer computer repairs \| Knox Demand | 250 computer computer repairs | 122 chars | OK 1; Article | OK |
| `/page250_home-improvement-home-improvement-services` | 200 | 250 home improvement home improvement services \| Knox Demand | 250 home improvement home improvement services | 127 chars | OK 1; Article | OK |
| `/page250_toilet-toilet-repair-checklist` | 200 | 250 toilet toilet repair checklist \| Knox Demand | 250 toilet toilet repair checklist | 127 chars | OK 1; Article | OK |
| `/page252_computer-computer-repair-checklist` | 200 | 252 computer computer repair checklist \| Knox Demand | 252 computer computer repair checklist | 131 chars | OK 1; Article | OK |
| `/page252_home-improvement-home-improvements-near-me` | 200 | 252 home improvement home improvements near me \| Knox Demand | 252 home improvement home improvements near me | 127 chars | OK 1; Article | OK |
| `/page252_toilet-toilet-home-repair` | 200 | 252 toilet toilet home repair \| Knox Demand | 252 toilet toilet home repair | 122 chars | OK 1; Article | OK |
| `/page254_computer-computer-home-repair` | 200 | 254 computer computer home repair \| Knox Demand | 254 computer computer home repair | 126 chars | OK 1; Article | OK |
| `/page254_toilet-toilet-repair-guide` | 200 | 254 toilet toilet repair guide \| Knox Demand | 254 toilet toilet repair guide | 123 chars | OK 1; Article | OK |
| `/page256_computer-computer-repair-guide` | 200 | 256 computer computer repair guide \| Knox Demand | 256 computer computer repair guide | 127 chars | OK 1; Article | OK |
| `/page256_toilet-toilet-repair-cost` | 200 | 256 toilet toilet repair cost \| Knox Demand | 256 toilet toilet repair cost | 122 chars | OK 1; Article | OK |
| `/page258_computer-computer-repair-cost` | 200 | 258 computer computer repair cost \| Knox Demand | 258 computer computer repair cost | 126 chars | OK 1; Article | OK |
| `/page258_toilet-toilet-repair-services` | 200 | 258 toilet toilet repair services \| Knox Demand | 258 toilet toilet repair services | 126 chars | OK 1; Article | OK |
| `/page25_hvac-boiler-repair` | 200 | 25 hvac boiler repair \| Knox Demand | 25 hvac boiler repair | 115 chars | OK 1; Article | OK |
| `/page260_computer-computer-repair-services` | 200 | 260 computer computer repair services \| Knox Demand | 260 computer computer repair services | 130 chars | OK 1; Article | OK |
| `/page260_toilet-toilet-repairs-near-me` | 200 | 260 toilet toilet repairs near me \| Knox Demand | 260 toilet toilet repairs near me | 126 chars | OK 1; Article | OK |
| `/page262_carpet-carpet-repair` | 200 | 262 carpet carpet repair \| Knox Demand | 262 carpet carpet repair | 117 chars | OK 1; Article | OK |
| `/page262_computer-computer-repairs-near-me` | 200 | 262 computer computer repairs near me \| Knox Demand | 262 computer computer repairs near me | 130 chars | OK 1; Article | OK |
| `/page264_carpet-carpet-repair-near-me` | 200 | 264 carpet carpet repair near me \| Knox Demand | 264 carpet carpet repair near me | 125 chars | OK 1; Article | OK |
| `/page264_mobile-mobile-repair` | 200 | 264 mobile mobile repair \| Knox Demand | 264 mobile mobile repair | 117 chars | OK 1; Article | OK |
| `/page266_carpet-carpet-repair-tips` | 200 | 266 carpet carpet repair tips \| Knox Demand | 266 carpet carpet repair tips | 122 chars | OK 1; Article | OK |
| `/page266_mobile-mobile-repair-near-me` | 200 | 266 mobile mobile repair near me \| Knox Demand | 266 mobile mobile repair near me | 125 chars | OK 1; Article | OK |
| `/page268_carpet-carpet-repairs` | 200 | 268 carpet carpet repairs \| Knox Demand | 268 carpet carpet repairs | 118 chars | OK 1; Article | OK |
| `/page268_mobile-mobile-repair-tips` | 200 | 268 mobile mobile repair tips \| Knox Demand | 268 mobile mobile repair tips | 122 chars | OK 1; Article | OK |
| `/page270_carpet-carpet-repair-checklist` | 200 | 270 carpet carpet repair checklist \| Knox Demand | 270 carpet carpet repair checklist | 127 chars | OK 1; Article | OK |
| `/page270_mobile-mobile-repairs` | 200 | 270 mobile mobile repairs \| Knox Demand | 270 mobile mobile repairs | 118 chars | OK 1; Article | OK |
| `/page272_carpet-carpet-home-repair` | 200 | 272 carpet carpet home repair \| Knox Demand | 272 carpet carpet home repair | 122 chars | OK 1; Article | OK |
| `/page272_mobile-mobile-repair-checklist` | 200 | 272 mobile mobile repair checklist \| Knox Demand | 272 mobile mobile repair checklist | 127 chars | OK 1; Article | OK |
| `/page274_carpet-carpet-repair-guide` | 200 | 274 carpet carpet repair guide \| Knox Demand | 274 carpet carpet repair guide | 123 chars | OK 1; Article | OK |
| `/page274_mobile-mobile-home-repair` | 200 | 274 mobile mobile home repair \| Knox Demand | 274 mobile mobile home repair | 122 chars | OK 1; Article | OK |
| `/page276_carpet-carpet-repair-cost` | 200 | 276 carpet carpet repair cost \| Knox Demand | 276 carpet carpet repair cost | 122 chars | OK 1; Article | OK |
| `/page276_mobile-mobile-repair-guide` | 200 | 276 mobile mobile repair guide \| Knox Demand | 276 mobile mobile repair guide | 123 chars | OK 1; Article | OK |
| `/page278_carpet-carpet-repair-services` | 200 | 278 carpet carpet repair services \| Knox Demand | 278 carpet carpet repair services | 126 chars | OK 1; Article | OK |
| `/page278_mobile-mobile-repair-cost` | 200 | 278 mobile mobile repair cost \| Knox Demand | 278 mobile mobile repair cost | 122 chars | OK 1; Article | OK |
| `/page27_hvac-ac-repair` | 200 | 27 hvac ac repair \| Knox Demand | 27 hvac ac repair | 111 chars | OK 1; Article | OK |
| `/page280_carpet-carpet-repairs-near-me` | 200 | 280 carpet carpet repairs near me \| Knox Demand | 280 carpet carpet repairs near me | 126 chars | OK 1; Article | OK |
| `/page280_mobile-mobile-repair-services` | 200 | 280 mobile mobile repair services \| Knox Demand | 280 mobile mobile repair services | 126 chars | OK 1; Article | OK |
| `/page282_flooring-flooring-repair` | 200 | 282 flooring flooring repair \| Knox Demand | 282 flooring flooring repair | 121 chars | OK 1; Article | OK |
| `/page282_mobile-mobile-repairs-near-me` | 200 | 282 mobile mobile repairs near me \| Knox Demand | 282 mobile mobile repairs near me | 126 chars | OK 1; Article | OK |
| `/page284_flooring-flooring-repair-near-me` | 200 | 284 flooring flooring repair near me \| Knox Demand | 284 flooring flooring repair near me | 129 chars | OK 1; Article | OK |
| `/page284_phone-phone-repair` | 200 | 284 phone phone repair \| Knox Demand | 284 phone phone repair | 115 chars | OK 1; Article | OK |
| `/page286_flooring-flooring-repair-tips` | 200 | 286 flooring flooring repair tips \| Knox Demand | 286 flooring flooring repair tips | 126 chars | OK 1; Article | OK |
| `/page286_phone-phone-repair-near-me` | 200 | 286 phone phone repair near me \| Knox Demand | 286 phone phone repair near me | 123 chars | OK 1; Article | OK |
| `/page288_flooring-flooring-repairs` | 200 | 288 flooring flooring repairs \| Knox Demand | 288 flooring flooring repairs | 122 chars | OK 1; Article | OK |
| `/page288_phone-phone-repair-tips` | 200 | 288 phone phone repair tips \| Knox Demand | 288 phone phone repair tips | 120 chars | OK 1; Article | OK |
| `/page290_flooring-flooring-repair-checklist` | 200 | 290 flooring flooring repair checklist \| Knox Demand | 290 flooring flooring repair checklist | 131 chars | OK 1; Article | OK |
| `/page290_phone-phone-repairs` | 200 | 290 phone phone repairs \| Knox Demand | 290 phone phone repairs | 116 chars | OK 1; Article | OK |
| `/page292_flooring-flooring-home-repair` | 200 | 292 flooring flooring home repair \| Knox Demand | 292 flooring flooring home repair | 126 chars | OK 1; Article | OK |
| `/page292_phone-phone-repair-checklist` | 200 | 292 phone phone repair checklist \| Knox Demand | 292 phone phone repair checklist | 125 chars | OK 1; Article | OK |
| `/page294_flooring-flooring-repair-guide` | 200 | 294 flooring flooring repair guide \| Knox Demand | 294 flooring flooring repair guide | 127 chars | OK 1; Article | OK |
| `/page294_phone-phone-home-repair` | 200 | 294 phone phone home repair \| Knox Demand | 294 phone phone home repair | 120 chars | OK 1; Article | OK |
| `/page296_flooring-flooring-repair-cost` | 200 | 296 flooring flooring repair cost \| Knox Demand | 296 flooring flooring repair cost | 126 chars | OK 1; Article | OK |
| `/page296_phone-phone-repair-guide` | 200 | 296 phone phone repair guide \| Knox Demand | 296 phone phone repair guide | 121 chars | OK 1; Article | OK |
| `/page298_flooring-flooring-repair-services` | 200 | 298 flooring flooring repair services \| Knox Demand | 298 flooring flooring repair services | 130 chars | OK 1; Article | OK |
| `/page298_phone-phone-repair-cost` | 200 | 298 phone phone repair cost \| Knox Demand | 298 phone phone repair cost | 120 chars | OK 1; Article | OK |
| `/page29_hvac-hvac-maintenance` | 200 | 29 hvac hvac maintenance \| Knox Demand | 29 hvac hvac maintenance | 118 chars | OK 1; Article | OK |
| `/page300_flooring-flooring-repairs-near-me` | 200 | 300 flooring flooring repairs near me \| Knox Demand | 300 flooring flooring repairs near me | 130 chars | OK 1; Article | OK |
| `/page300_phone-phone-repair-services` | 200 | 300 phone phone repair services \| Knox Demand | 300 phone phone repair services | 124 chars | OK 1; Article | OK |
| `/page302_chimney-chimney-repair` | 200 | 302 chimney chimney repair \| Knox Demand | 302 chimney chimney repair | 119 chars | OK 1; Article | OK |
| `/page302_phone-phone-repairs-near-me` | 200 | 302 phone phone repairs near me \| Knox Demand | 302 phone phone repairs near me | 124 chars | OK 1; Article | OK |
| `/page304_camera-camera-repair` | 200 | 304 camera camera repair \| Knox Demand | 304 camera camera repair | 117 chars | OK 1; Article | OK |
| `/page304_chimney-chimney-repair-near-me` | 200 | 304 chimney chimney repair near me \| Knox Demand | 304 chimney chimney repair near me | 127 chars | OK 1; Article | OK |
| `/page306_camera-camera-repair-near-me` | 200 | 306 camera camera repair near me \| Knox Demand | 306 camera camera repair near me | 125 chars | OK 1; Article | OK |
| `/page306_chimney-chimney-repair-tips` | 200 | 306 chimney chimney repair tips \| Knox Demand | 306 chimney chimney repair tips | 124 chars | OK 1; Article | OK |
| `/page308_camera-camera-repair-tips` | 200 | 308 camera camera repair tips \| Knox Demand | 308 camera camera repair tips | 122 chars | OK 1; Article | OK |
| `/page308_chimney-chimney-repairs` | 200 | 308 chimney chimney repairs \| Knox Demand | 308 chimney chimney repairs | 120 chars | OK 1; Article | OK |
| `/page310_camera-camera-repairs` | 200 | 310 camera camera repairs \| Knox Demand | 310 camera camera repairs | 118 chars | OK 1; Article | OK |
| `/page310_chimney-chimney-repair-checklist` | 200 | 310 chimney chimney repair checklist \| Knox Demand | 310 chimney chimney repair checklist | 129 chars | OK 1; Article | OK |
| `/page312_camera-camera-repair-checklist` | 200 | 312 camera camera repair checklist \| Knox Demand | 312 camera camera repair checklist | 127 chars | OK 1; Article | OK |
| `/page312_chimney-chimney-home-repair` | 200 | 312 chimney chimney home repair \| Knox Demand | 312 chimney chimney home repair | 124 chars | OK 1; Article | OK |
| `/page314_camera-camera-home-repair` | 200 | 314 camera camera home repair \| Knox Demand | 314 camera camera home repair | 122 chars | OK 1; Article | OK |
| `/page314_chimney-chimney-repair-guide` | 200 | 314 chimney chimney repair guide \| Knox Demand | 314 chimney chimney repair guide | 125 chars | OK 1; Article | OK |
| `/page316_camera-camera-repair-guide` | 200 | 316 camera camera repair guide \| Knox Demand | 316 camera camera repair guide | 123 chars | OK 1; Article | OK |
| `/page316_chimney-chimney-repair-cost` | 200 | 316 chimney chimney repair cost \| Knox Demand | 316 chimney chimney repair cost | 124 chars | OK 1; Article | OK |
| `/page318_camera-camera-repair-cost` | 200 | 318 camera camera repair cost \| Knox Demand | 318 camera camera repair cost | 122 chars | OK 1; Article | OK |
| `/page318_chimney-chimney-repair-services` | 200 | 318 chimney chimney repair services \| Knox Demand | 318 chimney chimney repair services | 128 chars | OK 1; Article | OK |
| `/page31_hvac-heat-pump-repair` | 200 | 31 hvac heat pump repair \| Knox Demand | 31 hvac heat pump repair | 118 chars | OK 1; Article | OK |
| `/page320_camera-camera-repair-services` | 200 | 320 camera camera repair services \| Knox Demand | 320 camera camera repair services | 126 chars | OK 1; Article | OK |
| `/page320_chimney-chimney-repairs-near-me` | 200 | 320 chimney chimney repairs near me \| Knox Demand | 320 chimney chimney repairs near me | 128 chars | OK 1; Article | OK |
| `/page322_camera-camera-repairs-near-me` | 200 | 322 camera camera repairs near me \| Knox Demand | 322 camera camera repairs near me | 126 chars | OK 1; Article | OK |
| `/page322_garbage-garbage-repair` | 200 | 322 garbage garbage repair \| Knox Demand | 322 garbage garbage repair | 119 chars | OK 1; Article | OK |
| `/page324_garbage-garbage-repair-near-me` | 200 | 324 garbage garbage repair near me \| Knox Demand | 324 garbage garbage repair near me | 127 chars | OK 1; Article | OK |
| `/page326_garbage-garbage-repair-tips` | 200 | 326 garbage garbage repair tips \| Knox Demand | 326 garbage garbage repair tips | 124 chars | OK 1; Article | OK |
| `/page328_garbage-garbage-repairs` | 200 | 328 garbage garbage repairs \| Knox Demand | 328 garbage garbage repairs | 120 chars | OK 1; Article | OK |
| `/page330_garbage-garbage-repair-checklist` | 200 | 330 garbage garbage repair checklist \| Knox Demand | 330 garbage garbage repair checklist | 129 chars | OK 1; Article | OK |
| `/page332_garbage-garbage-home-repair` | 200 | 332 garbage garbage home repair \| Knox Demand | 332 garbage garbage home repair | 124 chars | OK 1; Article | OK |
| `/page334_garbage-garbage-repair-guide` | 200 | 334 garbage garbage repair guide \| Knox Demand | 334 garbage garbage repair guide | 125 chars | OK 1; Article | OK |
| `/page336_garbage-garbage-repair-cost` | 200 | 336 garbage garbage repair cost \| Knox Demand | 336 garbage garbage repair cost | 124 chars | OK 1; Article | OK |
| `/page338_garbage-garbage-repair-services` | 200 | 338 garbage garbage repair services \| Knox Demand | 338 garbage garbage repair services | 128 chars | OK 1; Article | OK |
| `/page33_hvac-duct-repair` | 200 | 33 hvac duct repair \| Knox Demand | 33 hvac duct repair | 113 chars | OK 1; Article | OK |
| `/page34_fireplace-fireplace-repair` | 200 | 34 fireplace fireplace repair \| Knox Demand | 34 fireplace fireplace repair | 123 chars | OK 1; Article | OK |
| `/page35_hvac-thermostat-installation` | 200 | 35 hvac thermostat installation \| Knox Demand | 35 hvac thermostat installation | 125 chars | OK 1; Article | OK |
| `/page36_fireplace-fireplace-repair-near-me` | 200 | 36 fireplace fireplace repair near me \| Knox Demand | 36 fireplace fireplace repair near me | 131 chars | OK 1; Article | OK |
| `/page36_hvac-furnace-repair` | 200 | 36 hvac furnace repair \| Knox Demand | 36 hvac furnace repair | 116 chars | OK 1; Article | OK |
| `/page37_hvac-air-filter-replacement` | 200 | 37 hvac air filter replacement \| Knox Demand | 37 hvac air filter replacement | 124 chars | OK 1; Article | OK |
| `/page38_fireplace-fireplace-repair-tips` | 200 | 38 fireplace fireplace repair tips \| Knox Demand | 38 fireplace fireplace repair tips | 128 chars | OK 1; Article | OK |
| `/page38_hvac-boiler-repair` | 200 | 38 hvac boiler repair \| Knox Demand | 38 hvac boiler repair | 115 chars | OK 1; Article | OK |
| `/page39_hvac-vent-cleaning` | 200 | 39 hvac vent cleaning \| Knox Demand | 39 hvac vent cleaning | 115 chars | OK 1; Article | OK |
| `/page40_fireplace-fireplace-repairs` | 200 | 40 fireplace fireplace repairs \| Knox Demand | 40 fireplace fireplace repairs | 124 chars | OK 1; Article | OK |
| `/page40_hvac-ac-repair` | 200 | 40 hvac ac repair \| Knox Demand | 40 hvac ac repair | 111 chars | OK 1; Article | OK |
| `/page41_hvac-furnace-repair` | 200 | 41 hvac furnace repair \| Knox Demand | 41 hvac furnace repair | 116 chars | OK 1; Article | OK |
| `/page41_hvac-heat-recovery-ventilator` | 200 | 41 hvac heat recovery ventilator \| Knox Demand | 41 hvac heat recovery ventilator | 126 chars | OK 1; Article | OK |
| `/page42_fireplace-fireplace-repair-checklist` | 200 | 42 fireplace fireplace repair checklist \| Knox Demand | 42 fireplace fireplace repair checklist | 133 chars | OK 1; Article | OK |
| `/page42_hvac-hvac-maintenance` | 200 | 42 hvac hvac maintenance \| Knox Demand | 42 hvac hvac maintenance | 118 chars | OK 1; Article | OK |
| `/page43_hvac-boiler-repair` | 200 | 43 hvac boiler repair \| Knox Demand | 43 hvac boiler repair | 115 chars | OK 1; Article | OK |
| `/page44_fireplace-fireplace-home-repair` | 200 | 44 fireplace fireplace home repair \| Knox Demand | 44 fireplace fireplace home repair | 128 chars | OK 1; Article | OK |
| `/page44_hvac-heat-pump-repair` | 200 | 44 hvac heat pump repair \| Knox Demand | 44 hvac heat pump repair | 118 chars | OK 1; Article | OK |
| `/page45_hvac-ac-repair` | 200 | 45 hvac ac repair \| Knox Demand | 45 hvac ac repair | 111 chars | OK 1; Article | OK |
| `/page46_fireplace-fireplace-repair-guide` | 200 | 46 fireplace fireplace repair guide \| Knox Demand | 46 fireplace fireplace repair guide | 129 chars | OK 1; Article | OK |
| `/page46_hvac-duct-repair` | 200 | 46 hvac duct repair \| Knox Demand | 46 hvac duct repair | 113 chars | OK 1; Article | OK |
| `/page47_hvac-hvac-maintenance` | 200 | 47 hvac hvac maintenance \| Knox Demand | 47 hvac hvac maintenance | 118 chars | OK 1; Article | OK |
| `/page48_fireplace-fireplace-repair-cost` | 200 | 48 fireplace fireplace repair cost \| Knox Demand | 48 fireplace fireplace repair cost | 128 chars | OK 1; Article | OK |
| `/page48_hvac-thermostat-installation` | 200 | 48 hvac thermostat installation \| Knox Demand | 48 hvac thermostat installation | 125 chars | OK 1; Article | OK |
| `/page49_hvac-heat-pump-repair` | 200 | 49 hvac heat pump repair \| Knox Demand | 49 hvac heat pump repair | 118 chars | OK 1; Article | OK |
| `/page500-story-home-journey` | 200 | — (homepage) | — (homepage) | 169 chars | OK 2; Organization, FAQPage | title 63>60; meta 169>160; soft 404 (homepage body) |
| `/page501-story-home-fixes-planting` | 200 | — (homepage) | — (homepage) | 169 chars | OK 2; Organization, FAQPage | title 63>60; meta 169>160; soft 404 (homepage body) |
| `/page50_fireplace-fireplace-repair-services` | 200 | 50 fireplace fireplace repair services \| Knox Demand | 50 fireplace fireplace repair services | 132 chars | OK 1; Article | OK |
| `/page50_hvac-air-filter-replacement` | 200 | 50 hvac air filter replacement \| Knox Demand | 50 hvac air filter replacement | 124 chars | OK 1; Article | OK |
| `/page51_hvac-duct-repair` | 200 | 51 hvac duct repair \| Knox Demand | 51 hvac duct repair | 113 chars | OK 1; Article | OK |
| `/page52_fireplace-fireplace-repairs-near-me` | 200 | 52 fireplace fireplace repairs near me \| Knox Demand | 52 fireplace fireplace repairs near me | 132 chars | OK 1; Article | OK |
| `/page52_hvac-vent-cleaning` | 200 | 52 hvac vent cleaning \| Knox Demand | 52 hvac vent cleaning | 115 chars | OK 1; Article | OK |
| `/page53_hvac-thermostat-installation` | 200 | 53 hvac thermostat installation \| Knox Demand | 53 hvac thermostat installation | 125 chars | OK 1; Article | OK |
| `/page53_service-plumbing-service` | 200 | 53 service plumbing service \| Knox Demand | 53 service plumbing service | 109 chars | OK 1; Article | OK |
| `/page54_hvac-heat-recovery-ventilator` | 200 | 54 hvac heat recovery ventilator \| Knox Demand | 54 hvac heat recovery ventilator | 126 chars | OK 1; Article | OK |
| `/page54_pool-pool-repair` | 200 | 54 pool pool repair \| Knox Demand | 54 pool pool repair | 113 chars | OK 1; Article | OK |
| `/page55_hvac-air-filter-replacement` | 200 | 55 hvac air filter replacement \| Knox Demand | 55 hvac air filter replacement | 124 chars | OK 1; Article | OK |
| `/page55_service-plumbing-service-near-me` | 200 | 55 service plumbing service near me \| Knox Demand | 55 service plumbing service near me | 117 chars | OK 1; Article | OK |
| `/page56_hvac-water-heater-repair` | 200 | 56 hvac water heater repair \| Knox Demand | 56 hvac water heater repair | 121 chars | OK 1; Article | OK |
| `/page56_pool-pool-repair-near-me` | 200 | 56 pool pool repair near me \| Knox Demand | 56 pool pool repair near me | 121 chars | OK 1; Article | OK |
| `/page57_hvac-vent-cleaning` | 200 | 57 hvac vent cleaning \| Knox Demand | 57 hvac vent cleaning | 115 chars | OK 1; Article | OK |
| `/page57_service-plumbing-service-tips` | 200 | 57 service plumbing service tips \| Knox Demand | 57 service plumbing service tips | 114 chars | OK 1; Article | OK |
| `/page58_hvac-garage-repair` | 200 | 58 hvac garage repair \| Knox Demand | 58 hvac garage repair | 115 chars | OK 1; Article | OK |
| `/page58_pool-pool-repair-tips` | 200 | 58 pool pool repair tips \| Knox Demand | 58 pool pool repair tips | 118 chars | OK 1; Article | OK |
| `/page59_hvac-heat-recovery-ventilator` | 200 | 59 hvac heat recovery ventilator \| Knox Demand | 59 hvac heat recovery ventilator | 126 chars | OK 1; Article | OK |
| `/page59_service-plumbing-services` | 200 | 59 service plumbing services \| Knox Demand | 59 service plumbing services | 110 chars | OK 1; Article | OK |
| `/page60_hvac-security-system` | 200 | 60 hvac security system \| Knox Demand | 60 hvac security system | 117 chars | OK 1; Article | OK |
| `/page60_pool-pool-repairs` | 200 | 60 pool pool repairs \| Knox Demand | 60 pool pool repairs | 114 chars | OK 1; Article | OK |
| `/page61_hvac-water-heater-repair` | 200 | 61 hvac water heater repair \| Knox Demand | 61 hvac water heater repair | 121 chars | OK 1; Article | OK |
| `/page61_service-plumbing-service-checklist` | 200 | 61 service plumbing service checklist \| Knox Demand | 61 service plumbing service checklist | 119 chars | OK 1; Article | OK |
| `/page62_hvac-energy-repair` | 200 | 62 hvac energy repair \| Knox Demand | 62 hvac energy repair | 115 chars | OK 1; Article | OK |
| `/page62_lighting-lighting-repair` | 200 | 62 lighting lighting repair \| Knox Demand | 62 lighting lighting repair | 121 chars | OK 1; Article | OK |
| `/page62_pool-pool-repair-checklist` | 200 | 62 pool pool repair checklist \| Knox Demand | 62 pool pool repair checklist | 123 chars | OK 1; Article | OK |
| `/page62_windows-windows-repair` | 200 | 62 windows windows repair \| Knox Demand | 62 windows windows repair | 119 chars | OK 1; Article | OK |
| `/page63_hvac-garage-repair` | 200 | 63 hvac garage repair \| Knox Demand | 63 hvac garage repair | 115 chars | OK 1; Article | OK |
| `/page63_service-plumbing-home-service` | 200 | 63 service plumbing home service \| Knox Demand | 63 service plumbing home service | 114 chars | OK 1; Article | OK |
| `/page64_clothing-clothing-repair` | 200 | 64 clothing clothing repair \| Knox Demand | 64 clothing clothing repair | 121 chars | OK 1; Article | OK |
| `/page64_hvac-insulation-repair` | 200 | 64 hvac insulation repair \| Knox Demand | 64 hvac insulation repair | 119 chars | OK 1; Article | OK |
| `/page64_lighting-lighting-repair-near-me` | 200 | 64 lighting lighting repair near me \| Knox Demand | 64 lighting lighting repair near me | 129 chars | OK 1; Article | OK |
| `/page64_pool-pool-home-repair` | 200 | 64 pool pool home repair \| Knox Demand | 64 pool pool home repair | 118 chars | OK 1; Article | OK |
| `/page64_windows-windows-repair-near-me` | 200 | 64 windows windows repair near me \| Knox Demand | 64 windows windows repair near me | 127 chars | OK 1; Article | OK |
| `/page65_hvac-security-system` | 200 | 65 hvac security system \| Knox Demand | 65 hvac security system | 117 chars | OK 1; Article | OK |
| `/page65_service-plumbing-service-guide` | 200 | 65 service plumbing service guide \| Knox Demand | 65 service plumbing service guide | 115 chars | OK 1; Article | OK |
| `/page66_clothing-clothing-repair-near-me` | 200 | 66 clothing clothing repair near me \| Knox Demand | 66 clothing clothing repair near me | 129 chars | OK 1; Article | OK |
| `/page66_lighting-lighting-repair-tips` | 200 | 66 lighting lighting repair tips \| Knox Demand | 66 lighting lighting repair tips | 126 chars | OK 1; Article | OK |
| `/page66_pool-pool-repair-guide` | 200 | 66 pool pool repair guide \| Knox Demand | 66 pool pool repair guide | 119 chars | OK 1; Article | OK |
| `/page66_windows-windows-repair-tips` | 200 | 66 windows windows repair tips \| Knox Demand | 66 windows windows repair tips | 124 chars | OK 1; Article | OK |
| `/page67_hvac-energy-repair` | 200 | 67 hvac energy repair \| Knox Demand | 67 hvac energy repair | 115 chars | OK 1; Article | OK |
| `/page67_service-plumbing-service-cost` | 200 | 67 service plumbing service cost \| Knox Demand | 67 service plumbing service cost | 114 chars | OK 1; Article | OK |
| `/page68_clothing-clothing-repair-tips` | 200 | 68 clothing clothing repair tips \| Knox Demand | 68 clothing clothing repair tips | 126 chars | OK 1; Article | OK |
| `/page68_lighting-lighting-repairs` | 200 | 68 lighting lighting repairs \| Knox Demand | 68 lighting lighting repairs | 122 chars | OK 1; Article | OK |
| `/page68_pool-pool-repair-cost` | 200 | 68 pool pool repair cost \| Knox Demand | 68 pool pool repair cost | 118 chars | OK 1; Article | OK |
| `/page68_windows-windows-repairs` | 200 | 68 windows windows repairs \| Knox Demand | 68 windows windows repairs | 120 chars | OK 1; Article | OK |
| `/page69_hvac-insulation-repair` | 200 | 69 hvac insulation repair \| Knox Demand | 69 hvac insulation repair | 119 chars | OK 1; Article | OK |
| `/page69_service-plumbing-service-providers` | 200 | 69 service plumbing service providers \| Knox Demand | 69 service plumbing service providers | 119 chars | OK 1; Article | OK |
| `/page70_clothing-clothing-repairs` | 200 | 70 clothing clothing repairs \| Knox Demand | 70 clothing clothing repairs | 122 chars | OK 1; Article | OK |
| `/page70_lighting-lighting-repair-checklist` | 200 | 70 lighting lighting repair checklist \| Knox Demand | 70 lighting lighting repair checklist | 131 chars | OK 1; Article | OK |
| `/page70_pool-pool-repair-services` | 200 | 70 pool pool repair services \| Knox Demand | 70 pool pool repair services | 122 chars | OK 1; Article | OK |
| `/page70_windows-windows-repair-checklist` | 200 | 70 windows windows repair checklist \| Knox Demand | 70 windows windows repair checklist | 129 chars | OK 1; Article | OK |
| `/page71_service-plumbing-service-near-me` | 200 | 71 service plumbing service near me \| Knox Demand | 71 service plumbing service near me | 117 chars | OK 1; Article | OK |
| `/page72_clothing-clothing-repair-checklist` | 200 | 72 clothing clothing repair checklist \| Knox Demand | 72 clothing clothing repair checklist | 131 chars | OK 1; Article | OK |
| `/page72_lighting-lighting-home-repair` | 200 | 72 lighting lighting home repair \| Knox Demand | 72 lighting lighting home repair | 126 chars | OK 1; Article | OK |
| `/page72_pool-pool-repairs-near-me` | 200 | 72 pool pool repairs near me \| Knox Demand | 72 pool pool repairs near me | 122 chars | OK 1; Article | OK |
| `/page72_windows-windows-home-repair` | 200 | 72 windows windows home repair \| Knox Demand | 72 windows windows home repair | 124 chars | OK 1; Article | OK |
| `/page73_contractor-contractor` | 200 | 73 contractor contractor \| Knox Demand | 73 contractor contractor | 106 chars | OK 1; Article | OK |
| `/page74_clothing-clothing-home-repair` | 200 | 74 clothing clothing home repair \| Knox Demand | 74 clothing clothing home repair | 126 chars | OK 1; Article | OK |
| `/page74_lighting-lighting-repair-guide` | 200 | 74 lighting lighting repair guide \| Knox Demand | 74 lighting lighting repair guide | 127 chars | OK 1; Article | OK |
| `/page74_walking-walking-repair` | 200 | 74 walking walking repair \| Knox Demand | 74 walking walking repair | 119 chars | OK 1; Article | OK |
| `/page74_windows-windows-repair-guide` | 200 | 74 windows windows repair guide \| Knox Demand | 74 windows windows repair guide | 125 chars | OK 1; Article | OK |
| `/page75_contractor-contractor-near-me` | 200 | 75 contractor contractor near me \| Knox Demand | 75 contractor contractor near me | 114 chars | OK 1; Article | OK |
| `/page76_clothing-clothing-repair-guide` | 200 | 76 clothing clothing repair guide \| Knox Demand | 76 clothing clothing repair guide | 127 chars | OK 1; Article | OK |
| `/page76_lighting-lighting-repair-cost` | 200 | 76 lighting lighting repair cost \| Knox Demand | 76 lighting lighting repair cost | 126 chars | OK 1; Article | OK |
| `/page76_walking-walking-repair-near-me` | 200 | 76 walking walking repair near me \| Knox Demand | 76 walking walking repair near me | 127 chars | OK 1; Article | OK |
| `/page76_windows-windows-repair-cost` | 200 | 76 windows windows repair cost \| Knox Demand | 76 windows windows repair cost | 124 chars | OK 1; Article | OK |
| `/page77_contractor-contractor-tips` | 200 | 77 contractor contractor tips \| Knox Demand | 77 contractor contractor tips | 111 chars | OK 1; Article | OK |
| `/page78_clothing-clothing-repair-cost` | 200 | 78 clothing clothing repair cost \| Knox Demand | 78 clothing clothing repair cost | 126 chars | OK 1; Article | OK |
| `/page78_lighting-lighting-repair-services` | 200 | 78 lighting lighting repair services \| Knox Demand | 78 lighting lighting repair services | 130 chars | OK 1; Article | OK |
| `/page78_walking-walking-repair-tips` | 200 | 78 walking walking repair tips \| Knox Demand | 78 walking walking repair tips | 124 chars | OK 1; Article | OK |
| `/page78_windows-windows-repair-services` | 200 | 78 windows windows repair services \| Knox Demand | 78 windows windows repair services | 128 chars | OK 1; Article | OK |
| `/page79_contractor-contractors` | 200 | 79 contractor contractors \| Knox Demand | 79 contractor contractors | 107 chars | OK 1; Article | OK |
| `/page80_clothing-clothing-repair-services` | 200 | 80 clothing clothing repair services \| Knox Demand | 80 clothing clothing repair services | 130 chars | OK 1; Article | OK |
| `/page80_lighting-lighting-repairs-near-me` | 200 | 80 lighting lighting repairs near me \| Knox Demand | 80 lighting lighting repairs near me | 130 chars | OK 1; Article | OK |
| `/page80_walking-walking-repairs` | 200 | 80 walking walking repairs \| Knox Demand | 80 walking walking repairs | 120 chars | OK 1; Article | OK |
| `/page80_windows-windows-repairs-near-me` | 200 | 80 windows windows repairs near me \| Knox Demand | 80 windows windows repairs near me | 128 chars | OK 1; Article | OK |
| `/page81_contractor-contractor-checklist` | 200 | 81 contractor contractor checklist \| Knox Demand | 81 contractor contractor checklist | 116 chars | OK 1; Article | OK |
| `/page82_appliances-appliance-repair` | 200 | 82 appliances appliance repair \| Knox Demand | 82 appliances appliance repair | 124 chars | OK 1; Article | OK |
| `/page82_clothing-clothing-repairs-near-me` | 200 | 82 clothing clothing repairs near me \| Knox Demand | 82 clothing clothing repairs near me | 130 chars | OK 1; Article | OK |
| `/page82_doors-doors-repair` | 200 | 82 doors doors repair \| Knox Demand | 82 doors doors repair | 115 chars | OK 1; Article | OK |
| `/page82_walking-walking-repair-checklist` | 200 | 82 walking walking repair checklist \| Knox Demand | 82 walking walking repair checklist | 129 chars | OK 1; Article | OK |
| `/page83_contractor-contractor-home` | 200 | 83 contractor contractor home \| Knox Demand | 83 contractor contractor home | 111 chars | OK 1; Article | OK |
| `/page84_appliances-appliance-repair-near-me` | 200 | 84 appliances appliance repair near me \| Knox Demand | 84 appliances appliance repair near me | 132 chars | OK 1; Article | OK |
| `/page84_doors-doors-repair-near-me` | 200 | 84 doors doors repair near me \| Knox Demand | 84 doors doors repair near me | 123 chars | OK 1; Article | OK |
| `/page84_fabric-fabric-repair` | 200 | 84 fabric fabric repair \| Knox Demand | 84 fabric fabric repair | 117 chars | OK 1; Article | OK |
| `/page84_walking-walking-home-repair` | 200 | 84 walking walking home repair \| Knox Demand | 84 walking walking home repair | 124 chars | OK 1; Article | OK |
| `/page85_contractor-contractor-guide` | 200 | 85 contractor contractor guide \| Knox Demand | 85 contractor contractor guide | 112 chars | OK 1; Article | OK |
| `/page86_appliances-appliance-repair-tips` | 200 | 86 appliances appliance repair tips \| Knox Demand | 86 appliances appliance repair tips | 129 chars | OK 1; Article | OK |
| `/page86_doors-doors-repair-tips` | 200 | 86 doors doors repair tips \| Knox Demand | 86 doors doors repair tips | 120 chars | OK 1; Article | OK |
| `/page86_fabric-fabric-repair-near-me` | 200 | 86 fabric fabric repair near me \| Knox Demand | 86 fabric fabric repair near me | 125 chars | OK 1; Article | OK |
| `/page86_walking-walking-repair-guide` | 200 | 86 walking walking repair guide \| Knox Demand | 86 walking walking repair guide | 125 chars | OK 1; Article | OK |
| `/page87_contractor-contractor-cost` | 200 | 87 contractor contractor cost \| Knox Demand | 87 contractor contractor cost | 111 chars | OK 1; Article | OK |
| `/page88_appliances-appliance-repairs` | 200 | 88 appliances appliance repairs \| Knox Demand | 88 appliances appliance repairs | 125 chars | OK 1; Article | OK |
| `/page88_doors-doors-repairs` | 200 | 88 doors doors repairs \| Knox Demand | 88 doors doors repairs | 116 chars | OK 1; Article | OK |
| `/page88_fabric-fabric-repair-tips` | 200 | 88 fabric fabric repair tips \| Knox Demand | 88 fabric fabric repair tips | 122 chars | OK 1; Article | OK |
| `/page88_walking-walking-repair-cost` | 200 | 88 walking walking repair cost \| Knox Demand | 88 walking walking repair cost | 124 chars | OK 1; Article | OK |
| `/page89_contractor-contractor-services` | 200 | 89 contractor contractor services \| Knox Demand | 89 contractor contractor services | 115 chars | OK 1; Article | OK |
| `/page90_appliances-appliance-repair-checklist` | 200 | 90 appliances appliance repair checklist \| Knox Demand | 90 appliances appliance repair checklist | 134 chars | OK 1; Article | OK |
| `/page90_doors-doors-repair-checklist` | 200 | 90 doors doors repair checklist \| Knox Demand | 90 doors doors repair checklist | 125 chars | OK 1; Article | OK |
| `/page90_fabric-fabric-repairs` | 200 | 90 fabric fabric repairs \| Knox Demand | 90 fabric fabric repairs | 118 chars | OK 1; Article | OK |
| `/page90_walking-walking-repair-services` | 200 | 90 walking walking repair services \| Knox Demand | 90 walking walking repair services | 128 chars | OK 1; Article | OK |
| `/page91_contractor-contractors-near-me` | 200 | 91 contractor contractors near me \| Knox Demand | 91 contractor contractors near me | 115 chars | OK 1; Article | OK |
| `/page92_appliances-appliance-home-repair` | 200 | 92 appliances appliance home repair \| Knox Demand | 92 appliances appliance home repair | 129 chars | OK 1; Article | OK |
| `/page92_doors-doors-home-repair` | 200 | 92 doors doors home repair \| Knox Demand | 92 doors doors home repair | 120 chars | OK 1; Article | OK |
| `/page92_fabric-fabric-repair-checklist` | 200 | 92 fabric fabric repair checklist \| Knox Demand | 92 fabric fabric repair checklist | 127 chars | OK 1; Article | OK |
| `/page92_walking-walking-repairs-near-me` | 200 | 92 walking walking repairs near me \| Knox Demand | 92 walking walking repairs near me | 128 chars | OK 1; Article | OK |
| `/page93_repair-service-repair-service` | 200 | 93 repair service repair service \| Knox Demand | 93 repair service repair service | 114 chars | OK 1; Article | OK |
| `/page94_appliances-appliance-repair-guide` | 200 | 94 appliances appliance repair guide \| Knox Demand | 94 appliances appliance repair guide | 130 chars | OK 1; Article | OK |
| `/page94_doors-doors-repair-guide` | 200 | 94 doors doors repair guide \| Knox Demand | 94 doors doors repair guide | 121 chars | OK 1; Article | OK |
| `/page94_fabric-fabric-home-repair` | 200 | 94 fabric fabric home repair \| Knox Demand | 94 fabric fabric home repair | 122 chars | OK 1; Article | OK |
| `/page94_home-repair-home-repair` | 200 | 94 home repair home repair \| Knox Demand | 94 home repair home repair | 108 chars | OK 1; Article | OK |
| `/page94_stairs-stairs-repair` | 200 | 94 stairs stairs repair \| Knox Demand | 94 stairs stairs repair | 117 chars | OK 1; Article | OK |
| `/page95_repair-service-repair-service-near-me` | 200 | 95 repair service repair service near me \| Knox Demand | 95 repair service repair service near me | 122 chars | OK 1; Article | OK |
| `/page96_appliances-appliance-repair-cost` | 200 | 96 appliances appliance repair cost \| Knox Demand | 96 appliances appliance repair cost | 129 chars | OK 1; Article | OK |
| `/page96_doors-doors-repair-cost` | 200 | 96 doors doors repair cost \| Knox Demand | 96 doors doors repair cost | 120 chars | OK 1; Article | OK |
| `/page96_fabric-fabric-repair-guide` | 200 | 96 fabric fabric repair guide \| Knox Demand | 96 fabric fabric repair guide | 123 chars | OK 1; Article | OK |
| `/page96_home-repair-home-repair-near-me` | 200 | 96 home repair home repair near me \| Knox Demand | 96 home repair home repair near me | 116 chars | OK 1; Article | OK |
| `/page96_stairs-stairs-repair-near-me` | 200 | 96 stairs stairs repair near me \| Knox Demand | 96 stairs stairs repair near me | 125 chars | OK 1; Article | OK |
| `/page97_repair-service-repair-service-tips` | 200 | 97 repair service repair service tips \| Knox Demand | 97 repair service repair service tips | 119 chars | OK 1; Article | OK |
| `/page98_appliances-appliance-repair-services` | 200 | 98 appliances appliance repair services \| Knox Demand | 98 appliances appliance repair services | 133 chars | OK 1; Article | OK |
| `/page98_doors-doors-repair-services` | 200 | 98 doors doors repair services \| Knox Demand | 98 doors doors repair services | 124 chars | OK 1; Article | OK |
| `/page98_fabric-fabric-repair-cost` | 200 | 98 fabric fabric repair cost \| Knox Demand | 98 fabric fabric repair cost | 122 chars | OK 1; Article | OK |
| `/page98_home-repair-home-repair-tips` | 200 | 98 home repair home repair tips \| Knox Demand | 98 home repair home repair tips | 113 chars | OK 1; Article | OK |
| `/page98_stairs-stairs-repair-tips` | 200 | 98 stairs stairs repair tips \| Knox Demand | 98 stairs stairs repair tips | 122 chars | OK 1; Article | OK |
| `/page99_repair-service-repair-services` | 200 | 99 repair service repair services \| Knox Demand | 99 repair service repair services | 115 chars | OK 1; Article | OK |
| `/privacy` | 200 | — (homepage) | — (homepage) | 169 chars | OK 2; Organization, FAQPage | title 63>60; meta 169>160; soft 404 (homepage body) |
| `/search` | 200 | Search — Knox Demand | Knox Demand | 84 chars | OK 1; SearchPage | 2 H1s |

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

**Full data:** `_audit_apex_fresh_202612052345.csv` (700 rows, columns: path, url, http, title, h1, meta, schema, canonical, status, issues).

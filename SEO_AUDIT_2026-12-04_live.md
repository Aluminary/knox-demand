# Knox Demand — Live SEO Audit (2026-12-04)

Site audited: `https://5cd66aa1.knox-demand.pages.dev`  
Method: crawl of all 692 search-index slugs + about/glossary/search, HTTP status, `<title>`, meta description, H1 count/text, JSON-LD parse and URL checks, and search-index slug coverage.

**Pages crawled: 695 — all HTTP 200.**

## Summary

| Check | Result |
|---|---|
| HTTP 200 | 695/695 |
| Unique titles | 76 of 695 |
| Duplicate title groups | 54 groups covering 673 pages |
| Meta description valid | 680/695 |
| Meta description malformed | 15/695 |
| Meta 150–160 chars | 3/695 |
| Meta <120 chars | 266/695 |
| Exactly one H1 | 694/695 |
| JSON-LD present | 695/695 |
| JSON-LD invalid JSON | 0/695 |
| JSON-LD broken URL | 20/695 |
| Articles with datePublished | 7/677 |
| Search-index entries | 692 |
| Pages missing from search index | 3 (about, glossary, search) |
| Search-index entries w/o description | 671/692 |

## Pages with issues

Status covers meta/H1/schema/search-index only. Duplicate titles are separate: 673 pages share one of 54 titles (see below).

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `about.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL, not-in-SI |
| `glossary.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL, not-in-SI |
| `index.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL |
| `page01-afford.html` | 200 | How Much House Can I Afford? \| Knox Demand | 1 — How Much House Can I Afford? | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page02-preapproval.html` | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | 1 — What Is Mortgage Pre-Approval? | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page03-leaky-faucet.html` | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | 1 — How to Fix a Leaky Kitchen Faucet | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page05-unclog-sink.html` | 200 | How to Unclog a Kitchen Sink \| Knox Demand | 1 — How to Unclog a Kitchen Sink | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page06-electrical.html` | 200 | How to Fix a Tripped Breaker \| Knox Demand | 1 — How to Fix a Tripped Breaker | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page07-toilet.html` | 200 | How to Fix a Running Toilet \| Knox Demand | 1 — How to Fix a Running Toilet | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page09-hvac-system.html` | 200 | How to Maintain Your HVAC System \| Knox Demand | 1 — How to Maintain Your HVAC System | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page10-roof-gut.html` | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | 1 — How to Inspect Your Roof & Gutters | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page11-lawn.html` | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | 1 — How to Maintain Your Lawn & Yard | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page12-pests.html` | 200 | How to Handle Pests & Animals \| Knox Demand | 1 — How to Handle Pests & Animals | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page13-safety.html` | 200 | How to Check Smoke & CO Detectors \| Knox Demand | 1 — How to Check Smoke & CO Detectors | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page14-paint.html` | 200 | How to Refresh a Room with Paint \| Knox Demand | 1 — How to Refresh a Room with Paint | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page15-checklist.html` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | 1 — How to Build a Home Maintenance Checklist | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page16-pipe.html` | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | 1 — How to Fix a Leaky Pipe Under the Sink | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page17-bathroom-sink.html` | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | 1 — How to Fix a Clogged Bathroom Sink | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page18-winterize.html` | 200 | How to Winterize Your Home \| Knox Demand | 1 — How to Winterize Your Home | short (119) | **URL BUG** (FAQPage) | ISSUES: schema-URL |
| `page19-bed-bug-bites.html` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | 1 — How to Get Rid of Bed Bugs — Complete Guide 2026 | ok (156) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page19-garden-bed.html` | 200 | How to Build a Raised Garden Bed — DIY Guide | 1 — How to Build a Raised Garden Bed | ok (132) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page20-toddler-bed.html` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 1 — How to Choose the Right Bed Frame & Toddler Bed | ok (154) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page21-mattress.html` | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | 1 — How to Choose the Right Mattress & Sizes | ok (150) | **URL BUG** (Article) | ISSUES: schema-URL |
| `search.html` | 200 | Search — Knox Demand | 0 — **none** | short (84) | **URL BUG** (SearchPage) | ISSUES: schema-URL, h1, not-in-SI |

## Duplicate title groups (54 groups / 673 pages)

| Pages | Title | Example slugs |
|---|---|---|
| 40 | Home Hvac Repair — Knox Demand Guide | `page23_hvac-furnace-repair.html`, `page25_hvac-boiler-repair.html`, `page27_hvac-ac-repair.html` … |
| 30 | Home Home Repair — Knox Demand Guide | `page100_home-repair-home-repairs.html`, `page102_home-repair-home-repair-checklist.html`, `page104_home-repair-home-home-repair.html` … |
| 30 | Home Home Improvement — Knox Demand Guide | `page134_home-improvement-home-improvement.html`, `page136_home-improvement-home-improvement-near-me.html`, `page138_home-improvement-home-improvement-tips.html` … |
| 20 | Home Appliances Repair — Knox Demand Guide | `page100_appliances-appliance-repairs-near-me.html`, `page134_appliances-appliance-repair.html`, `page136_appliances-appliance-repair-near-me.html` … |
| 20 | Home Fabric Repair — Knox Demand Guide | `page100_fabric-fabric-repair-services.html`, `page102_fabric-fabric-repairs-near-me.html`, `page174_fabric-fabric-repair.html` … |
| 20 | Home Repair Service — Knox Demand Guide | `page101_repair-service-repair-service-checklist.html`, `page103_repair-service-repair-home-service.html`, `page105_repair-service-repair-service-guide.html` … |
| 20 | Home Maintenance — Knox Demand Guide | `page113_maintenance-maintenance.html`, `page115_maintenance-maintenance-near-me.html`, `page117_maintenance-maintenance-tips.html` … |
| 20 | Home Handyman — Knox Demand Guide | `page133_handyman-handyman.html`, `page135_handyman-handyman-near-me.html`, `page137_handyman-handyman-tips.html` … |
| 20 | Home Diy — Knox Demand Guide | `page153_DIY-diy.html`, `page155_DIY-diy-near-me.html`, `page157_DIY-diy-tips.html` … |
| 20 | Home Clothing Repair — Knox Demand Guide | `page154_clothing-clothing-repair.html`, `page156_clothing-clothing-repair-near-me.html`, `page158_clothing-clothing-repair-tips.html` … |
| 11 | Home Home Repair Services — Knox Demand Guide | `page154_home-repair-services-home-repair-services.html`, `page156_home-repair-services-home-repair-services-near-me.html`, `page158_home-repair-services-home-repair-services-tips.html` … |
| 10 | Home Doors Repair — Knox Demand Guide | `page100_doors-doors-repairs-near-me.html`, `page82_doors-doors-repair.html`, `page84_doors-doors-repair-near-me.html` … |
| 10 | Home Stairs Repair — Knox Demand Guide | `page100_stairs-stairs-repairs.html`, `page102_stairs-stairs-repair-checklist.html`, `page104_stairs-stairs-home-repair.html` … |
| 10 | Home Plumbing Repair Repair — Knox Demand Guide | `page102_plumbing-repair-plumbing-repair.html`, `page104_plumbing-repair-plumbing-repair-near-me.html`, `page106_plumbing-repair-plumbing-repair-tips.html` … |
| 10 | Home Siding Repair — Knox Demand Guide | `page102_siding-siding-repair.html`, `page104_siding-siding-repair-near-me.html`, `page106_siding-siding-repair-tips.html` … |
| 10 | Home Dry Cleaning Repair — Knox Demand Guide | `page104_dry-cleaning-dry-cleaning.html`, `page106_dry-cleaning-dry-cleaning-near-me.html`, `page108_dry-cleaning-dry-cleaning-tips.html` … |
| 10 | Home Handyman Services — Knox Demand Guide | `page114_handyman-services-handyman.html`, `page116_handyman-services-handyman-near-me.html`, `page118_handyman-services-handyman-tips.html` … |
| 10 | Home Railing Repair — Knox Demand Guide | `page114_railing-railing-repair.html`, `page116_railing-railing-repair-near-me.html`, `page118_railing-railing-repair-tips.html` … |
| 10 | Home Services — Knox Demand Guide | `page114_services-service.html`, `page116_services-service-near-me.html`, `page118_services-service-tips.html` … |
| 10 | Home Upholstery Repair — Knox Demand Guide | `page114_upholstery-upholstery-repair.html`, `page116_upholstery-upholstery-repair-near-me.html`, `page118_upholstery-upholstery-repair-tips.html` … |
| 10 | Home Deck Repair — Knox Demand Guide | `page122_deck-deck-repair.html`, `page124_deck-deck-repair-near-me.html`, `page126_deck-deck-repair-tips.html` … |
| 10 | Home Hearing Repair — Knox Demand Guide | `page124_hearing-hearing-repair.html`, `page126_hearing-hearing-repair-near-me.html`, `page128_hearing-hearing-repair-tips.html` … |
| 10 | Home Contractors — Knox Demand Guide | `page134_contractors-contractor.html`, `page136_contractors-contractor-near-me.html`, `page138_contractors-contractor-tips.html` … |
| 10 | Home Storage Repair — Knox Demand Guide | `page134_storage-storage-repair.html`, `page136_storage-storage-repair-near-me.html`, `page138_storage-storage-repair-tips.html` … |
| 10 | Home Pest_Control Repair — Knox Demand Guide | `page142_pest_control-pest_control-repair.html`, `page144_pest_control-pest_control-repair-near-me.html`, `page146_pest_control-pest_control-repair-tips.html` … |
| 10 | Home Footwear Repair — Knox Demand Guide | `page144_footwear-footwear-repair.html`, `page146_footwear-footwear-repair-near-me.html`, `page148_footwear-footwear-repair-tips.html` … |
| 10 | Home Dryer Repair — Knox Demand Guide | `page162_dryer-dryer-repair.html`, `page164_dryer-dryer-repair-near-me.html`, `page166_dryer-dryer-repair-tips.html` … |
| 10 | Home Watch Repair — Knox Demand Guide | `page164_watch-watch-repair.html`, `page166_watch-watch-repair-near-me.html`, `page168_watch-watch-repair-tips.html` … |
| 10 | Home Help Repair — Knox Demand Guide | `page174_help-help-repair.html`, `page176_help-help-repair-near-me.html`, `page178_help-help-repair-tips.html` … |
| 10 | Home Local Home Repairs — Knox Demand Guide | `page176_local-home-repairs-local-home-repair.html`, `page178_local-home-repairs-local-home-repair-near-me.html`, `page180_local-home-repairs-local-home-repair-tips.html` … |
| 10 | Home Refrigerator Repair — Knox Demand Guide | `page182_refrigerator-refrigerator-repair.html`, `page184_refrigerator-refrigerator-repair-near-me.html`, `page186_refrigerator-refrigerator-repair-tips.html` … |
| 10 | Home Optical Repair — Knox Demand Guide | `page184_optical-optical-repair.html`, `page186_optical-optical-repair-near-me.html`, `page188_optical-optical-repair-tips.html` … |
| 10 | Home Fix Repair — Knox Demand Guide | `page194_fix-fix-repair.html`, `page196_fix-fix-repair-near-me.html`, `page198_fix-fix-repair-tips.html` … |
| 10 | Home Oven Repair — Knox Demand Guide | `page202_oven-oven-repair.html`, `page204_oven-oven-repair-near-me.html`, `page206_oven-oven-repair-tips.html` … |
| 10 | Home Jewelry Repair — Knox Demand Guide | `page204_jewelry-jewelry-repair.html`, `page206_jewelry-jewelry-repair-near-me.html`, `page208_jewelry-jewelry-repair-tips.html` … |
| 10 | Home Sink Repair — Knox Demand Guide | `page222_sink-sink-repair.html`, `page224_sink-sink-repair-near-me.html`, `page226_sink-sink-repair-tips.html` … |
| 10 | Home Electronics Repair — Knox Demand Guide | `page224_electronics-electronics-repair.html`, `page226_electronics-electronics-repair-near-me.html`, `page228_electronics-electronics-repair-tips.html` … |
| 10 | Home Toilet Repair — Knox Demand Guide | `page242_toilet-toilet-repair.html`, `page244_toilet-toilet-repair-near-me.html`, `page246_toilet-toilet-repair-tips.html` … |
| 10 | Home Computer Repair — Knox Demand Guide | `page244_computer-computer-repair.html`, `page246_computer-computer-repair-near-me.html`, `page248_computer-computer-repair-tips.html` … |
| 10 | Home Carpet Repair — Knox Demand Guide | `page262_carpet-carpet-repair.html`, `page264_carpet-carpet-repair-near-me.html`, `page266_carpet-carpet-repair-tips.html` … |
| 10 | Home Mobile Repair — Knox Demand Guide | `page264_mobile-mobile-repair.html`, `page266_mobile-mobile-repair-near-me.html`, `page268_mobile-mobile-repair-tips.html` … |
| 10 | Home Flooring Repair — Knox Demand Guide | `page282_flooring-flooring-repair.html`, `page284_flooring-flooring-repair-near-me.html`, `page286_flooring-flooring-repair-tips.html` … |
| 10 | Home Phone Repair — Knox Demand Guide | `page284_phone-phone-repair.html`, `page286_phone-phone-repair-near-me.html`, `page288_phone-phone-repair-tips.html` … |
| 10 | Home Chimney Repair — Knox Demand Guide | `page302_chimney-chimney-repair.html`, `page304_chimney-chimney-repair-near-me.html`, `page306_chimney-chimney-repair-tips.html` … |
| 10 | Home Camera Repair — Knox Demand Guide | `page304_camera-camera-repair.html`, `page306_camera-camera-repair-near-me.html`, `page308_camera-camera-repair-tips.html` … |
| 10 | Home Fireplace Repair — Knox Demand Guide | `page34_fireplace-fireplace-repair.html`, `page36_fireplace-fireplace-repair-near-me.html`, `page38_fireplace-fireplace-repair-tips.html` … |
| 10 | Home Service — Knox Demand Guide | `page53_service-plumbing-service.html`, `page55_service-plumbing-service-near-me.html`, `page57_service-plumbing-service-tips.html` … |
| 10 | Home Pool Repair — Knox Demand Guide | `page54_pool-pool-repair.html`, `page56_pool-pool-repair-near-me.html`, `page58_pool-pool-repair-tips.html` … |
| 10 | Home Lighting Repair — Knox Demand Guide | `page62_lighting-lighting-repair.html`, `page64_lighting-lighting-repair-near-me.html`, `page66_lighting-lighting-repair-tips.html` … |
| 10 | Home Windows Repair — Knox Demand Guide | `page62_windows-windows-repair.html`, `page64_windows-windows-repair-near-me.html`, `page66_windows-windows-repair-tips.html` … |
| 10 | Home Contractor — Knox Demand Guide | `page73_contractor-contractor.html`, `page75_contractor-contractor-near-me.html`, `page77_contractor-contractor-tips.html` … |
| 10 | Home Walking Repair — Knox Demand Guide | `page74_walking-walking-repair.html`, `page76_walking-walking-repair-near-me.html`, `page78_walking-walking-repair-tips.html` … |
| 9 | Home Garbage Repair — Knox Demand Guide | `page322_garbage-garbage-repair.html`, `page324_garbage-garbage-repair-near-me.html`, `page326_garbage-garbage-repair-tips.html` … |
| 3 | Knox Demand \| Every Homeowner Question, Answered | `about.html`, `glossary.html`, `index.html` |

## Full page table (all 695 pages)

Status here is structural only (meta/H1/schema/SI); pages with duplicate titles are still listed as OK where those checks pass.

| Page | HTTP | Title | H1 | Meta | Schema | Status |
|---|---|---|---|---|---|---|
| `about.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL, not-in-SI |
| `glossary.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL, not-in-SI |
| `index.html` | 200 | Knox Demand \| Every Homeowner Question, Answered | 1 — Every Homeowner Question,Answered — in Plain English. | ok (145) | **URL BUG** (Organization, Article) | ISSUES: schema-URL |
| `page01-afford.html` | 200 | How Much House Can I Afford? \| Knox Demand | 1 — How Much House Can I Afford? | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page02-preapproval.html` | 200 | What Is Mortgage Pre-Approval? \| Knox Demand | 1 — What Is Mortgage Pre-Approval? | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page03-leaky-faucet.html` | 200 | How to Fix a Leaky Kitchen Faucet \| Knox Demand | 1 — How to Fix a Leaky Kitchen Faucet | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page04-hvac-filter.html` | 200 | How to Change Your HVAC Air Filter \| Knox Demand | 1 — How to Change Your HVAC Air Filter | ok (134) | valid (FAQPage) | OK |
| `page05-unclog-sink.html` | 200 | How to Unclog a Kitchen Sink \| Knox Demand | 1 — How to Unclog a Kitchen Sink | **MALFORMED** (no `<meta` prefix) | valid (FAQPage) | ISSUES: meta |
| `page06-electrical.html` | 200 | How to Fix a Tripped Breaker \| Knox Demand | 1 — How to Fix a Tripped Breaker | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page07-toilet.html` | 200 | How to Fix a Running Toilet \| Knox Demand | 1 — How to Fix a Running Toilet | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page09-hvac-system.html` | 200 | How to Maintain Your HVAC System \| Knox Demand | 1 — How to Maintain Your HVAC System | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page10-roof-gut.html` | 200 | How to Inspect Your Roof & Gutters \| Knox Demand | 1 — How to Inspect Your Roof & Gutters | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page100_appliances-appliance-repairs-near-me.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page100_doors-doors-repairs-near-me.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page100_fabric-fabric-repair-services.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page100_home-repair-home-repairs.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (109) | valid (Article) | OK |
| `page100_stairs-stairs-repairs.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page101_repair-service-repair-service-checklist.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page102_fabric-fabric-repairs-near-me.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page102_home-repair-home-repair-checklist.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page102_plumbing-repair-plumbing-repair.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page102_siding-siding-repair.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page102_stairs-stairs-repair-checklist.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page103_repair-service-repair-home-service.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page104_dry-cleaning-dry-cleaning.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page104_home-repair-home-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page104_plumbing-repair-plumbing-repair-near-me.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (136) | valid (Article) | OK |
| `page104_siding-siding-repair-near-me.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page104_stairs-stairs-home-repair.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page105_repair-service-repair-service-guide.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page106_dry-cleaning-dry-cleaning-near-me.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page106_home-repair-home-repair-guide.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page106_plumbing-repair-plumbing-repair-tips.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page106_siding-siding-repair-tips.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page106_stairs-stairs-repair-guide.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page107_repair-service-repair-service-cost.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page108_dry-cleaning-dry-cleaning-tips.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page108_home-repair-home-repair-cost.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page108_plumbing-repair-plumbing-repairs.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page108_siding-siding-repairs.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page108_stairs-stairs-repair-cost.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page109_repair-service-repair-service-providers.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page11-lawn.html` | 200 | How to Maintain Your Lawn & Yard \| Knox Demand | 1 — How to Maintain Your Lawn & Yard | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page110_dry-cleaning-dry-cleanings.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page110_home-repair-home-repair-services.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page110_plumbing-repair-plumbing-repair-checklist.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page110_siding-siding-repair-checklist.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page110_stairs-stairs-repair-services.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page111_repair-service-repair-service-near-me.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page112_dry-cleaning-dry-cleaning-checklist.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page112_home-repair-home-repairs-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page112_plumbing-repair-plumbing-home-repair.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page112_siding-siding-home-repair.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page112_stairs-stairs-repairs-near-me.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page113_maintenance-maintenance.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page114_dry-cleaning-dry-cleaning-home-repair.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page114_handyman-services-handyman.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page114_plumbing-repair-plumbing-repair-guide.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page114_railing-railing-repair.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page114_services-service.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (101) | valid (Article) | OK |
| `page114_siding-siding-repair-guide.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page114_upholstery-upholstery-repair.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page115_maintenance-maintenance-near-me.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page116_dry-cleaning-dry-cleaning-guide.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page116_handyman-services-handyman-near-me.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page116_plumbing-repair-plumbing-repair-cost.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page116_railing-railing-repair-near-me.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page116_services-service-near-me.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (109) | valid (Article) | OK |
| `page116_siding-siding-repair-cost.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page116_upholstery-upholstery-repair-near-me.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page117_maintenance-maintenance-tips.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page118_dry-cleaning-dry-cleaning-cost.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page118_handyman-services-handyman-tips.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page118_plumbing-repair-plumbing-repair-services.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page118_railing-railing-repair-tips.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page118_services-service-tips.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (106) | valid (Article) | OK |
| `page118_siding-siding-repair-services.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page118_upholstery-upholstery-repair-tips.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page119_maintenance-maintenance-services.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page12-pests.html` | 200 | How to Handle Pests & Animals \| Knox Demand | 1 — How to Handle Pests & Animals | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page120_dry-cleaning-dry-cleaning-services.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page120_handyman-services-handymen.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page120_plumbing-repair-plumbing-repairs-near-me.html` | 200 | Home Plumbing Repair Repair — Knox Demand Guide | 1 — Home Plumbing Repair Repair — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page120_railing-railing-repairs.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page120_services-services.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page120_siding-siding-repairs-near-me.html` | 200 | Home Siding Repair — Knox Demand Guide | 1 — Home Siding Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page120_upholstery-upholstery-repairs.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page121_maintenance-maintenance-checklist.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page122_deck-deck-repair.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page122_dry-cleaning-dry-cleanings-near-me.html` | 200 | Home Dry Cleaning Repair — Knox Demand Guide | 1 — Home Dry Cleaning Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page122_handyman-services-handyman-checklist.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page122_railing-railing-repair-checklist.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page122_services-service-checklist.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page122_upholstery-upholstery-repair-checklist.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (135) | valid (Article) | OK |
| `page123_maintenance-maintenance-home.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page124_deck-deck-repair-near-me.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page124_handyman-services-handyman-home.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page124_hearing-hearing-repair.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page124_railing-railing-home-repair.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page124_services-service-home.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (106) | valid (Article) | OK |
| `page124_upholstery-upholstery-home-repair.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page125_maintenance-maintenance-guide.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page126_deck-deck-repair-tips.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page126_handyman-services-handyman-guide.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page126_hearing-hearing-repair-near-me.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page126_railing-railing-repair-guide.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page126_services-service-guide.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page126_upholstery-upholstery-repair-guide.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page127_maintenance-maintenance-cost.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page128_deck-deck-repairs.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page128_handyman-services-handyman-cost.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page128_hearing-hearing-repair-tips.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page128_railing-railing-repair-cost.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page128_services-service-cost.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (106) | valid (Article) | OK |
| `page128_upholstery-upholstery-repair-cost.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page129_maintenance-maintenance-providers.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page13-safety.html` | 200 | How to Check Smoke & CO Detectors \| Knox Demand | 1 — How to Check Smoke & CO Detectors | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page130_deck-deck-repair-checklist.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page130_handyman-services-handyman-services.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page130_hearing-hearing-repairs.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page130_railing-railing-repair-services.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page130_services-service-providers.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page130_upholstery-upholstery-repair-services.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page131_maintenance-maintenance-near-me.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page132_deck-deck-home-repair.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page132_handyman-services-handymen-near-me.html` | 200 | Home Handyman Services — Knox Demand Guide | 1 — Home Handyman Services — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page132_hearing-hearing-repair-checklist.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page132_railing-railing-repairs-near-me.html` | 200 | Home Railing Repair — Knox Demand Guide | 1 — Home Railing Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page132_services-service-near-me.html` | 200 | Home Services — Knox Demand Guide | 1 — Home Services — Knox Demand Guide | short (109) | valid (Article) | OK |
| `page132_upholstery-upholstery-repairs-near-me.html` | 200 | Home Upholstery Repair — Knox Demand Guide | 1 — Home Upholstery Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page133_handyman-handyman.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page134_appliances-appliance-repair.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page134_contractors-contractor.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page134_deck-deck-repair-guide.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page134_hearing-hearing-home-repair.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page134_home-improvement-home-improvement.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page134_storage-storage-repair.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page135_handyman-handyman-near-me.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (110) | valid (Article) | OK |
| `page136_appliances-appliance-repair-near-me.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page136_contractors-contractor-near-me.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page136_deck-deck-repair-cost.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page136_hearing-hearing-repair-guide.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page136_home-improvement-home-improvement-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page136_storage-storage-repair-near-me.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page137_handyman-handyman-tips.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page138_appliances-appliance-repair-tips.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page138_contractors-contractor-tips.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page138_deck-deck-repair-services.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page138_hearing-hearing-repair-cost.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page138_home-improvement-home-improvement-tips.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page138_storage-storage-repair-tips.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page139_handyman-handymen.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page14-paint.html` | 200 | How to Refresh a Room with Paint \| Knox Demand | 1 — How to Refresh a Room with Paint | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page140_appliances-appliance-repairs.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page140_contractors-contractors.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page140_deck-deck-repairs-near-me.html` | 200 | Home Deck Repair — Knox Demand Guide | 1 — Home Deck Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page140_hearing-hearing-repair-services.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page140_home-improvement-home-improvements.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page140_storage-storage-repairs.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page141_handyman-handyman-checklist.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page142_appliances-appliance-repair-checklist.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page142_contractors-contractor-checklist.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page142_hearing-hearing-repairs-near-me.html` | 200 | Home Hearing Repair — Knox Demand Guide | 1 — Home Hearing Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page142_home-improvement-home-improvement-checklist.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page142_pest_control-pest_control-repair.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page142_storage-storage-repair-checklist.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page143_handyman-handyman-home.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page144_appliances-appliance-home-repair.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page144_contractors-contractor-home.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page144_footwear-footwear-repair.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page144_home-improvement-home-improvement-home.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page144_pest_control-pest_control-repair-near-me.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page144_storage-storage-home-repair.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page145_handyman-handyman-guide.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page146_appliances-appliance-repair-guide.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page146_contractors-contractor-guide.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page146_footwear-footwear-repair-near-me.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page146_home-improvement-home-improvement-guide.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page146_pest_control-pest_control-repair-tips.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page146_storage-storage-repair-guide.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page147_handyman-handyman-cost.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page148_appliances-appliance-repair-cost.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page148_contractors-contractor-cost.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page148_footwear-footwear-repair-tips.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page148_home-improvement-home-improvement-cost.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page148_pest_control-pest_control-repairs.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page148_storage-storage-repair-cost.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page149_handyman-handyman-services.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page15-checklist.html` | 200 | How to Build a Home Maintenance Checklist \| Knox Demand | 1 — How to Build a Home Maintenance Checklist | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page150_appliances-appliance-repair-services.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page150_contractors-contractor-services.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page150_footwear-footwear-repairs.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page150_home-improvement-home-improvement-services.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page150_pest_control-pest_control-repair-checklist.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (139) | valid (Article) | OK |
| `page150_storage-storage-repair-services.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page151_handyman-handymen-near-me.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (110) | valid (Article) | OK |
| `page152_appliances-appliance-repairs-near-me.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page152_contractors-contractors-near-me.html` | 200 | Home Contractors — Knox Demand Guide | 1 — Home Contractors — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page152_footwear-footwear-repair-checklist.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page152_home-improvement-home-improvements-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page152_pest_control-pest_control-home-repair.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page152_storage-storage-repairs-near-me.html` | 200 | Home Storage Repair — Knox Demand Guide | 1 — Home Storage Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page153_DIY-diy.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (92) | valid (Article) | OK |
| `page154_clothing-clothing-repair.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page154_footwear-footwear-home-repair.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page154_home-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page154_home-repair-services-home-repair-services.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page154_pest_control-pest_control-repair-guide.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (135) | valid (Article) | OK |
| `page154_repair-service-repair-service.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page155_DIY-diy-near-me.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (100) | valid (Article) | OK |
| `page156_clothing-clothing-repair-near-me.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page156_footwear-footwear-repair-guide.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page156_home-home-repair-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page156_home-repair-services-home-repair-services-near-me.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page156_pest_control-pest_control-repair-cost.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page156_repair-service-repair-service-near-me.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page157_DIY-diy-tips.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page158_clothing-clothing-repair-tips.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page158_footwear-footwear-repair-cost.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page158_home-home-repair-tips.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page158_home-repair-services-home-repair-services-tips.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page158_pest_control-pest_control-repair-services.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page158_repair-service-repair-service-tips.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page159_DIY-diys.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (93) | valid (Article) | OK |
| `page16-pipe.html` | 200 | How to Fix a Leaky Pipe Under the Sink — Knox Demand | 1 — How to Fix a Leaky Pipe Under the Sink | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page160_clothing-clothing-repairs.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page160_footwear-footwear-repair-services.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page160_home-home-repairs.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page160_home-repair-services-home-repair-services-and-repairs.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page160_pest_control-pest_control-repairs-near-me.html` | 200 | Home Pest_Control Repair — Knox Demand Guide | 1 — Home Pest_Control Repair — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page160_repair-service-repair-services.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page161_DIY-diy-checklist.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page162_clothing-clothing-repair-checklist.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page162_dryer-dryer-repair.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page162_footwear-footwear-repairs-near-me.html` | 200 | Home Footwear Repair — Knox Demand Guide | 1 — Home Footwear Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page162_home-home-repair-checklist.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page162_home-repair-services-home-repair-services-near-me.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page162_repair-service-repair-service-checklist.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page163_DIY-diy-home.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page164_clothing-clothing-home-repair.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page164_dryer-dryer-repair-near-me.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page164_home-home-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page164_home-repair-services-home-repair-services-companies.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (136) | valid (Article) | OK |
| `page164_repair-service-repair-home-service.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page164_watch-watch-repair.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page165_DIY-diy-guide.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (98) | valid (Article) | OK |
| `page166_clothing-clothing-repair-guide.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page166_dryer-dryer-repair-tips.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page166_home-home-repair-guide.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page166_home-repair-services-home-repair-services-cities.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page166_repair-service-repair-service-guide.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page166_watch-watch-repair-near-me.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page167_DIY-diy-cost.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page168_clothing-clothing-repair-cost.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page168_dryer-dryer-repairs.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page168_home-home-repair-cost.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page168_home-repair-services-home-repair-services-providers.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (136) | valid (Article) | OK |
| `page168_repair-service-repair-service-cost.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page168_watch-watch-repair-tips.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page169_DIY-diy-services.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (101) | valid (Article) | OK |
| `page17-bathroom-sink.html` | 200 | How to Fix a Clogged Bathroom Sink \| Knox Demand | 1 — How to Fix a Clogged Bathroom Sink | **MALFORMED** (no `<meta` prefix) | **URL BUG** (FAQPage) | ISSUES: meta, schema-URL |
| `page170_clothing-clothing-repair-services.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page170_dryer-dryer-repair-checklist.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page170_home-home-repair-services.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page170_home-repair-services-home-repair-services-nationwide.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page170_repair-service-repair-service-providers.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page170_watch-watch-repairs.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page171_DIY-diys-near-me.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (101) | valid (Article) | OK |
| `page172_clothing-clothing-repairs-near-me.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page172_dryer-dryer-home-repair.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page172_home-home-repairs-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page172_home-repair-services-home-repair-services-by-city.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page172_repair-service-repair-service-near-me.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page172_watch-watch-repair-checklist.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page173_home-improvement-home-improvement.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page174_dryer-dryer-repair-guide.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page174_fabric-fabric-repair.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page174_help-help-repair.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page174_home-repair-services-home-repair-services-for-seniors.html` | 200 | Home Home Repair Services — Knox Demand Guide | 1 — Home Home Repair Services — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page174_maintenance-maintenance.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page174_watch-watch-home-repair.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page175_home-improvement-home-improvement-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page176_dryer-dryer-repair-cost.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page176_fabric-fabric-repair-near-me.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page176_help-help-repair-near-me.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page176_local-home-repairs-local-home-repair.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page176_maintenance-maintenance-near-me.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page176_watch-watch-repair-guide.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page177_home-improvement-home-improvement-tips.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page178_dryer-dryer-repair-services.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page178_fabric-fabric-repair-tips.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page178_help-help-repair-tips.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page178_local-home-repairs-local-home-repair-near-me.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page178_maintenance-maintenance-tips.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page178_watch-watch-repair-cost.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page179_home-improvement-home-improvements.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page18-winterize.html` | 200 | How to Winterize Your Home \| Knox Demand | 1 — How to Winterize Your Home | short (119) | **URL BUG** (FAQPage) | ISSUES: schema-URL |
| `page180_dryer-dryer-repairs-near-me.html` | 200 | Home Dryer Repair — Knox Demand Guide | 1 — Home Dryer Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page180_fabric-fabric-repairs.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page180_help-help-repairs.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page180_local-home-repairs-local-home-repair-tips.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page180_maintenance-maintenance-services.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page180_watch-watch-repair-services.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page181_home-improvement-home-improvement-checklist.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page182_fabric-fabric-repair-checklist.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page182_help-help-repair-checklist.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page182_local-home-repairs-local-home-repairs.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page182_maintenance-maintenance-checklist.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page182_refrigerator-refrigerator-repair.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page182_watch-watch-repairs-near-me.html` | 200 | Home Watch Repair — Knox Demand Guide | 1 — Home Watch Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page183_home-improvement-home-improvement-home.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page184_fabric-fabric-home-repair.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page184_help-help-home-repair.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page184_local-home-repairs-local-home-repair-checklist.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page184_maintenance-maintenance-home.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page184_optical-optical-repair.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page184_refrigerator-refrigerator-repair-near-me.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page185_home-improvement-home-improvement-guide.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page186_fabric-fabric-repair-guide.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page186_help-help-repair-guide.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page186_local-home-repairs-local-home-home-repair.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page186_maintenance-maintenance-guide.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page186_optical-optical-repair-near-me.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page186_refrigerator-refrigerator-repair-tips.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page187_home-improvement-home-improvement-cost.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page188_fabric-fabric-repair-cost.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page188_help-help-repair-cost.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page188_local-home-repairs-local-home-repair-guide.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page188_maintenance-maintenance-cost.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page188_optical-optical-repair-tips.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page188_refrigerator-refrigerator-repairs.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page189_home-improvement-home-improvement-services.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page19-bed-bug-bites.html` | 200 | How to Get Rid of Bed Bugs — Complete Guide 2026 | 1 — How to Get Rid of Bed Bugs — Complete Guide 2026 | ok (156) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page19-garden-bed.html` | 200 | How to Build a Raised Garden Bed — DIY Guide | 1 — How to Build a Raised Garden Bed | ok (132) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page190_fabric-fabric-repair-services.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page190_help-help-repair-services.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page190_local-home-repairs-local-home-repair-cost.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page190_maintenance-maintenance-providers.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page190_optical-optical-repairs.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page190_refrigerator-refrigerator-repair-checklist.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (139) | valid (Article) | OK |
| `page191_home-improvement-home-improvements-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page192_fabric-fabric-repairs-near-me.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page192_help-help-repairs-near-me.html` | 200 | Home Help Repair — Knox Demand Guide | 1 — Home Help Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page192_local-home-repairs-local-home-repair-services.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page192_maintenance-maintenance-near-me.html` | 200 | Home Maintenance — Knox Demand Guide | 1 — Home Maintenance — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page192_optical-optical-repair-checklist.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page192_refrigerator-refrigerator-home-repair.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page193_home-repair-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page194_fix-fix-repair.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page194_handyman-handyman.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page194_local-home-repairs-local-home-repairs-near-me.html` | 200 | Home Local Home Repairs — Knox Demand Guide | 1 — Home Local Home Repairs — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page194_optical-optical-home-repair.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page194_refrigerator-refrigerator-repair-guide.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (135) | valid (Article) | OK |
| `page195_home-repair-home-repair-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page196_fix-fix-repair-near-me.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page196_handyman-handyman-near-me.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (110) | valid (Article) | OK |
| `page196_optical-optical-repair-guide.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page196_refrigerator-refrigerator-repair-cost.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page197_home-repair-home-repair-tips.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page198_fix-fix-repair-tips.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page198_handyman-handyman-tips.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page198_optical-optical-repair-cost.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page198_refrigerator-refrigerator-repair-services.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page199_home-repair-home-repairs.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (109) | valid (Article) | OK |
| `page20-toddler-bed.html` | 200 | How to Choose the Right Bed Frame & Toddler Bed — Knox Demand | 1 — How to Choose the Right Bed Frame & Toddler Bed | ok (154) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page200_fix-fix-repairs.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page200_handyman-handymen.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page200_optical-optical-repair-services.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page200_refrigerator-refrigerator-repairs-near-me.html` | 200 | Home Refrigerator Repair — Knox Demand Guide | 1 — Home Refrigerator Repair — Knox Demand Guide | ok (138) | valid (Article) | OK |
| `page201_home-repair-home-repair-checklist.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page202_fix-fix-repair-checklist.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page202_handyman-handyman-checklist.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page202_optical-optical-repairs-near-me.html` | 200 | Home Optical Repair — Knox Demand Guide | 1 — Home Optical Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page202_oven-oven-repair.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page203_home-repair-home-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page204_fix-fix-home-repair.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page204_handyman-handyman-home.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page204_jewelry-jewelry-repair.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page204_oven-oven-repair-near-me.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page205_home-repair-home-repair-guide.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page206_fix-fix-repair-guide.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page206_handyman-handyman-guide.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page206_jewelry-jewelry-repair-near-me.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page206_oven-oven-repair-tips.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page207_home-repair-home-repair-cost.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page208_fix-fix-repair-cost.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page208_handyman-handyman-cost.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page208_jewelry-jewelry-repair-tips.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page208_oven-oven-repairs.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page209_home-repair-home-repair-services.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page21-mattress.html` | 200 | How to Choose the Right Mattress & Sizes — Knox Demand | 1 — How to Choose the Right Mattress & Sizes | ok (150) | **URL BUG** (Article) | ISSUES: schema-URL |
| `page210_fix-fix-repair-services.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page210_handyman-handyman-services.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page210_jewelry-jewelry-repairs.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page210_oven-oven-repair-checklist.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page211_home-repair-home-repairs-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page212_fix-fix-repairs-near-me.html` | 200 | Home Fix Repair — Knox Demand Guide | 1 — Home Fix Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page212_handyman-handymen-near-me.html` | 200 | Home Handyman — Knox Demand Guide | 1 — Home Handyman — Knox Demand Guide | short (110) | valid (Article) | OK |
| `page212_jewelry-jewelry-repair-checklist.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page212_oven-oven-home-repair.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page214_DIY-diy.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (92) | valid (Article) | OK |
| `page214_jewelry-jewelry-home-repair.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page214_oven-oven-repair-guide.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page216_DIY-diy-near-me.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (100) | valid (Article) | OK |
| `page216_jewelry-jewelry-repair-guide.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page216_oven-oven-repair-cost.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page218_DIY-diy-tips.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page218_jewelry-jewelry-repair-cost.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page218_oven-oven-repair-services.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page220_DIY-diys.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (93) | valid (Article) | OK |
| `page220_jewelry-jewelry-repair-services.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page220_oven-oven-repairs-near-me.html` | 200 | Home Oven Repair — Knox Demand Guide | 1 — Home Oven Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page222_DIY-diy-checklist.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (102) | valid (Article) | OK |
| `page222_jewelry-jewelry-repairs-near-me.html` | 200 | Home Jewelry Repair — Knox Demand Guide | 1 — Home Jewelry Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page222_sink-sink-repair.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page224_DIY-diy-home.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page224_electronics-electronics-repair.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page224_sink-sink-repair-near-me.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page226_DIY-diy-guide.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (98) | valid (Article) | OK |
| `page226_electronics-electronics-repair-near-me.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (135) | valid (Article) | OK |
| `page226_sink-sink-repair-tips.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page228_DIY-diy-cost.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (97) | valid (Article) | OK |
| `page228_electronics-electronics-repair-tips.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page228_sink-sink-repairs.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page230_DIY-diy-services.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (101) | valid (Article) | OK |
| `page230_electronics-electronics-repairs.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page230_sink-sink-repair-checklist.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page232_DIY-diys-near-me.html` | 200 | Home Diy — Knox Demand Guide | 1 — Home Diy — Knox Demand Guide | short (101) | valid (Article) | OK |
| `page232_electronics-electronics-repair-checklist.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (137) | valid (Article) | OK |
| `page232_sink-sink-home-repair.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page234_electronics-electronics-home-repair.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page234_home-improvement-home-improvement.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page234_sink-sink-repair-guide.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page236_electronics-electronics-repair-guide.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page236_home-improvement-home-improvement-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page236_sink-sink-repair-cost.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page238_electronics-electronics-repair-cost.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page238_home-improvement-home-improvement-tips.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page238_sink-sink-repair-services.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page23_hvac-furnace-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page240_electronics-electronics-repair-services.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (136) | valid (Article) | OK |
| `page240_home-improvement-home-improvements.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page240_sink-sink-repairs-near-me.html` | 200 | Home Sink Repair — Knox Demand Guide | 1 — Home Sink Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page242_electronics-electronics-repairs-near-me.html` | 200 | Home Electronics Repair — Knox Demand Guide | 1 — Home Electronics Repair — Knox Demand Guide | ok (136) | valid (Article) | OK |
| `page242_home-improvement-home-improvement-checklist.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page242_toilet-toilet-repair.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page244_computer-computer-repair.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page244_home-improvement-home-improvement-home.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page244_toilet-toilet-repair-near-me.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page246_computer-computer-repair-near-me.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page246_home-improvement-home-improvement-guide.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page246_toilet-toilet-repair-tips.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page248_computer-computer-repair-tips.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page248_home-improvement-home-improvement-cost.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page248_toilet-toilet-repairs.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page250_computer-computer-repairs.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page250_home-improvement-home-improvement-services.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page250_toilet-toilet-repair-checklist.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page252_computer-computer-repair-checklist.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page252_home-improvement-home-improvements-near-me.html` | 200 | Home Home Improvement — Knox Demand Guide | 1 — Home Home Improvement — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page252_toilet-toilet-home-repair.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page254_computer-computer-home-repair.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page254_toilet-toilet-repair-guide.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page256_computer-computer-repair-guide.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page256_toilet-toilet-repair-cost.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page258_computer-computer-repair-cost.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page258_toilet-toilet-repair-services.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page25_hvac-boiler-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page260_computer-computer-repair-services.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page260_toilet-toilet-repairs-near-me.html` | 200 | Home Toilet Repair — Knox Demand Guide | 1 — Home Toilet Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page262_carpet-carpet-repair.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page262_computer-computer-repairs-near-me.html` | 200 | Home Computer Repair — Knox Demand Guide | 1 — Home Computer Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page264_carpet-carpet-repair-near-me.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page264_mobile-mobile-repair.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page266_carpet-carpet-repair-tips.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page266_mobile-mobile-repair-near-me.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page268_carpet-carpet-repairs.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page268_mobile-mobile-repair-tips.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page270_carpet-carpet-repair-checklist.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page270_mobile-mobile-repairs.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page272_carpet-carpet-home-repair.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page272_mobile-mobile-repair-checklist.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page274_carpet-carpet-repair-guide.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page274_mobile-mobile-home-repair.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page276_carpet-carpet-repair-cost.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page276_mobile-mobile-repair-guide.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page278_carpet-carpet-repair-services.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page278_mobile-mobile-repair-cost.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page27_hvac-ac-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page280_carpet-carpet-repairs-near-me.html` | 200 | Home Carpet Repair — Knox Demand Guide | 1 — Home Carpet Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page280_mobile-mobile-repair-services.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page282_flooring-flooring-repair.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page282_mobile-mobile-repairs-near-me.html` | 200 | Home Mobile Repair — Knox Demand Guide | 1 — Home Mobile Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page284_flooring-flooring-repair-near-me.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page284_phone-phone-repair.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page286_flooring-flooring-repair-tips.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page286_phone-phone-repair-near-me.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page288_flooring-flooring-repairs.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page288_phone-phone-repair-tips.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page290_flooring-flooring-repair-checklist.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page290_phone-phone-repairs.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page292_flooring-flooring-home-repair.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page292_phone-phone-repair-checklist.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page294_flooring-flooring-repair-guide.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page294_phone-phone-home-repair.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page296_flooring-flooring-repair-cost.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page296_phone-phone-repair-guide.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page298_flooring-flooring-repair-services.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page298_phone-phone-repair-cost.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page29_hvac-hvac-maintenance.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page300_flooring-flooring-repairs-near-me.html` | 200 | Home Flooring Repair — Knox Demand Guide | 1 — Home Flooring Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page300_phone-phone-repair-services.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page302_chimney-chimney-repair.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page302_phone-phone-repairs-near-me.html` | 200 | Home Phone Repair — Knox Demand Guide | 1 — Home Phone Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page304_camera-camera-repair.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page304_chimney-chimney-repair-near-me.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page306_camera-camera-repair-near-me.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page306_chimney-chimney-repair-tips.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page308_camera-camera-repair-tips.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page308_chimney-chimney-repairs.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page310_camera-camera-repairs.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page310_chimney-chimney-repair-checklist.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page312_camera-camera-repair-checklist.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page312_chimney-chimney-home-repair.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page314_camera-camera-home-repair.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page314_chimney-chimney-repair-guide.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page316_camera-camera-repair-guide.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page316_chimney-chimney-repair-cost.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page318_camera-camera-repair-cost.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page318_chimney-chimney-repair-services.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page31_hvac-heat-pump-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page320_camera-camera-repair-services.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page320_chimney-chimney-repairs-near-me.html` | 200 | Home Chimney Repair — Knox Demand Guide | 1 — Home Chimney Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page322_camera-camera-repairs-near-me.html` | 200 | Home Camera Repair — Knox Demand Guide | 1 — Home Camera Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page322_garbage-garbage-repair.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page324_garbage-garbage-repair-near-me.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page326_garbage-garbage-repair-tips.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page328_garbage-garbage-repairs.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page330_garbage-garbage-repair-checklist.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page332_garbage-garbage-home-repair.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page334_garbage-garbage-repair-guide.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page336_garbage-garbage-repair-cost.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page338_garbage-garbage-repair-services.html` | 200 | Home Garbage Repair — Knox Demand Guide | 1 — Home Garbage Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page33_hvac-duct-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page34_fireplace-fireplace-repair.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page35_hvac-thermostat-installation.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page36_fireplace-fireplace-repair-near-me.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page36_hvac-furnace-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page37_hvac-air-filter-replacement.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page38_fireplace-fireplace-repair-tips.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page38_hvac-boiler-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page39_hvac-vent-cleaning.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page40_fireplace-fireplace-repairs.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page40_hvac-ac-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page41_hvac-furnace-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page41_hvac-heat-recovery-ventilator.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page42_fireplace-fireplace-repair-checklist.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page42_hvac-hvac-maintenance.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page43_hvac-boiler-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page44_fireplace-fireplace-home-repair.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page44_hvac-heat-pump-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page45_hvac-ac-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page46_fireplace-fireplace-repair-guide.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page46_hvac-duct-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page47_hvac-hvac-maintenance.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page48_fireplace-fireplace-repair-cost.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page48_hvac-thermostat-installation.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page49_hvac-heat-pump-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page50_fireplace-fireplace-repair-services.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page50_hvac-air-filter-replacement.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page51_hvac-duct-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page52_fireplace-fireplace-repairs-near-me.html` | 200 | Home Fireplace Repair — Knox Demand Guide | 1 — Home Fireplace Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page52_hvac-vent-cleaning.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page53_hvac-thermostat-installation.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page53_service-plumbing-service.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (109) | valid (Article) | OK |
| `page54_hvac-heat-recovery-ventilator.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page54_pool-pool-repair.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page55_hvac-air-filter-replacement.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page55_service-plumbing-service-near-me.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page56_hvac-water-heater-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page56_pool-pool-repair-near-me.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page57_hvac-vent-cleaning.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page57_service-plumbing-service-tips.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page58_hvac-garage-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page58_pool-pool-repair-tips.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page59_hvac-heat-recovery-ventilator.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page59_service-plumbing-services.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (110) | valid (Article) | OK |
| `page60_hvac-security-system.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page60_pool-pool-repairs.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page61_hvac-water-heater-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page61_service-plumbing-service-checklist.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page62_hvac-energy-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page62_lighting-lighting-repair.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page62_pool-pool-repair-checklist.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page62_windows-windows-repair.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page63_hvac-garage-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page63_service-plumbing-home-service.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page64_clothing-clothing-repair.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page64_hvac-insulation-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page64_lighting-lighting-repair-near-me.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page64_pool-pool-home-repair.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page64_windows-windows-repair-near-me.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page65_hvac-security-system.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page65_service-plumbing-service-guide.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page66_clothing-clothing-repair-near-me.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page66_lighting-lighting-repair-tips.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page66_pool-pool-repair-guide.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page66_windows-windows-repair-tips.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page67_hvac-energy-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page67_service-plumbing-service-cost.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page68_clothing-clothing-repair-tips.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page68_lighting-lighting-repairs.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page68_pool-pool-repair-cost.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page68_windows-windows-repairs.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page69_hvac-insulation-repair.html` | 200 | Home Hvac Repair — Knox Demand Guide | 1 — Home Hvac Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page69_service-plumbing-service-providers.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page70_clothing-clothing-repairs.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page70_lighting-lighting-repair-checklist.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page70_pool-pool-repair-services.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page70_windows-windows-repair-checklist.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page71_service-plumbing-service-near-me.html` | 200 | Home Service — Knox Demand Guide | 1 — Home Service — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page72_clothing-clothing-repair-checklist.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (131) | valid (Article) | OK |
| `page72_lighting-lighting-home-repair.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page72_pool-pool-repairs-near-me.html` | 200 | Home Pool Repair — Knox Demand Guide | 1 — Home Pool Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page72_windows-windows-home-repair.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page73_contractor-contractor.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (106) | valid (Article) | OK |
| `page74_clothing-clothing-home-repair.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page74_lighting-lighting-repair-guide.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page74_walking-walking-repair.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page74_windows-windows-repair-guide.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page75_contractor-contractor-near-me.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page76_clothing-clothing-repair-guide.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page76_lighting-lighting-repair-cost.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page76_walking-walking-repair-near-me.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page76_windows-windows-repair-cost.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page77_contractor-contractor-tips.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page78_clothing-clothing-repair-cost.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (126) | valid (Article) | OK |
| `page78_lighting-lighting-repair-services.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page78_walking-walking-repair-tips.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page78_windows-windows-repair-services.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page79_contractor-contractors.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (107) | valid (Article) | OK |
| `page80_clothing-clothing-repair-services.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page80_lighting-lighting-repairs-near-me.html` | 200 | Home Lighting Repair — Knox Demand Guide | 1 — Home Lighting Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page80_walking-walking-repairs.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page80_windows-windows-repairs-near-me.html` | 200 | Home Windows Repair — Knox Demand Guide | 1 — Home Windows Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page81_contractor-contractor-checklist.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page82_appliances-appliance-repair.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page82_clothing-clothing-repairs-near-me.html` | 200 | Home Clothing Repair — Knox Demand Guide | 1 — Home Clothing Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page82_doors-doors-repair.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page82_walking-walking-repair-checklist.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page83_contractor-contractor-home.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page84_appliances-appliance-repair-near-me.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (132) | valid (Article) | OK |
| `page84_doors-doors-repair-near-me.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page84_fabric-fabric-repair.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page84_walking-walking-home-repair.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page85_contractor-contractor-guide.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (112) | valid (Article) | OK |
| `page86_appliances-appliance-repair-tips.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page86_doors-doors-repair-tips.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page86_fabric-fabric-repair-near-me.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page86_walking-walking-repair-guide.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page87_contractor-contractor-cost.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (111) | valid (Article) | OK |
| `page88_appliances-appliance-repairs.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page88_doors-doors-repairs.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page88_fabric-fabric-repair-tips.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page88_walking-walking-repair-cost.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page89_contractor-contractor-services.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page90_appliances-appliance-repair-checklist.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (134) | valid (Article) | OK |
| `page90_doors-doors-repair-checklist.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page90_fabric-fabric-repairs.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | short (118) | valid (Article) | OK |
| `page90_walking-walking-repair-services.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page91_contractor-contractors-near-me.html` | 200 | Home Contractor — Knox Demand Guide | 1 — Home Contractor — Knox Demand Guide | short (115) | valid (Article) | OK |
| `page92_appliances-appliance-home-repair.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page92_doors-doors-home-repair.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page92_fabric-fabric-repair-checklist.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (127) | valid (Article) | OK |
| `page92_walking-walking-repairs-near-me.html` | 200 | Home Walking Repair — Knox Demand Guide | 1 — Home Walking Repair — Knox Demand Guide | ok (128) | valid (Article) | OK |
| `page93_repair-service-repair-service.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (114) | valid (Article) | OK |
| `page94_appliances-appliance-repair-guide.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (130) | valid (Article) | OK |
| `page94_doors-doors-repair-guide.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (121) | valid (Article) | OK |
| `page94_fabric-fabric-home-repair.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page94_home-repair-home-repair.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (108) | valid (Article) | OK |
| `page94_stairs-stairs-repair.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | short (117) | valid (Article) | OK |
| `page95_repair-service-repair-service-near-me.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page96_appliances-appliance-repair-cost.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (129) | valid (Article) | OK |
| `page96_doors-doors-repair-cost.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (120) | valid (Article) | OK |
| `page96_fabric-fabric-repair-guide.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (123) | valid (Article) | OK |
| `page96_home-repair-home-repair-near-me.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (116) | valid (Article) | OK |
| `page96_stairs-stairs-repair-near-me.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (125) | valid (Article) | OK |
| `page97_repair-service-repair-service-tips.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (119) | valid (Article) | OK |
| `page98_appliances-appliance-repair-services.html` | 200 | Home Appliances Repair — Knox Demand Guide | 1 — Home Appliances Repair — Knox Demand Guide | ok (133) | valid (Article) | OK |
| `page98_doors-doors-repair-services.html` | 200 | Home Doors Repair — Knox Demand Guide | 1 — Home Doors Repair — Knox Demand Guide | ok (124) | valid (Article) | OK |
| `page98_fabric-fabric-repair-cost.html` | 200 | Home Fabric Repair — Knox Demand Guide | 1 — Home Fabric Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page98_home-repair-home-repair-tips.html` | 200 | Home Home Repair — Knox Demand Guide | 1 — Home Home Repair — Knox Demand Guide | short (113) | valid (Article) | OK |
| `page98_stairs-stairs-repair-tips.html` | 200 | Home Stairs Repair — Knox Demand Guide | 1 — Home Stairs Repair — Knox Demand Guide | ok (122) | valid (Article) | OK |
| `page99_repair-service-repair-services.html` | 200 | Home Repair Service — Knox Demand Guide | 1 — Home Repair Service — Knox Demand Guide | short (115) | valid (Article) | OK |
| `search.html` | 200 | Search — Knox Demand | 0 — **none** | short (84) | **URL BUG** (SearchPage) | ISSUES: schema-URL, h1, not-in-SI |

## Search index

- Entries: 692 (slugs: `index.html` … `page99_repair-service-repair-services.html`).
- All 692 slugs return HTTP 200; 0 missing targets.
- Not indexed: `about.html`, `glossary.html`, `search.html` (3).
- Empty description in index: 671/692.
- Stale index titles vs live: `page19-bed-bug-bites.html`, `page19-garden-bed.html`.

## Other findings

- `sitemap.xml` and `robots.txt` both return the homepage HTML byte-for-byte (7,188 bytes, `text/html`) with HTTP 200 — there is no XML sitemap and no robots.txt. This is a hard blocker for crawling/indexing.
- No `<link rel="canonical">` on any of the 695 pages.
- No `noindex` directives; all pages are indexable.
- 670 of 677 Article blocks lack `datePublished` (7 have it); only 3 pages have Organization+Article together.

## Artifacts

- `_audit_run2/audit.csv` — full row-level data (status, title, H1, meta, JSON-LD types, URL-bug flag).
- `_audit_run2/audit.json` — same with parsed JSON-LD types.
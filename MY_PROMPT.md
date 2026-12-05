# KNOX DEMAND — MASTER TASK PROMPT (my own, for me to follow)

## GOAL
Make every page look like page03 (clean, useful, real content). Start at page 30.
Check each page first: if it's a stub (<1200 chars), rewrite it. If it's already good, skip.

## PRIORITY 1 — WORDING / CONTENT (MOST IMPORTANT)
- ORIGINAL, useful, real content per topic. NOT keyword repetition like "hvac hvac maintenance".
- Each page type gets genuinely different content:
  - repair = how-to fix guide (steps)
  - tips = practical advice / common mistakes
  - cost = price ranges, what affects cost
  - checklist = inspection / prep list
  - guide = overview explainer
  - near-me = local service / find a pro
  - services = what services offered
  - home = general home context
- Real homeowner language. Specific, actionable. 1200+ chars each.

## PRIORITY 2 — IMAGES (must MATCH subject)
- Image MUST be about the actual subject (fireplace page -> fireplace photo).
- Real photo, subject in focus, not a block/placeholder.
- Has SEO: descriptive filename (e.g. img-fireplace-repair.jpg), descriptive alt text.
- Download from Wikimedia Commons API (search by topic, filter real photos).
- Replace ALL blocky placeholders with correct matching image.

## PRIORITY 3 — SEO / META
- Unique <title> (50-60 chars) per page
- Meta description (150-160 chars)
- OG tags, canonical, JSON-LD schema
- Image alt text descriptive

## APPLY ORDER
1. Start at page 30
2. Check if stub first
3. If stub: write content + fix image + meta
4. If good: skip
5. Push to GitHub, deploy Cloudflare Pages
6. Report what's done

## WORKFLOW
1. Build content engine (real knowledge per topic)
2. Build image engine (download matching real photo per topic)
3. Apply to all stub pages 30+
4. Verify no stubs remain, no mismatched images
5. Deploy

## TOOLS NEEDED
- Python PIL (have it), requests (have it), Wikimedia API (works)
- wrangler / git (have it)

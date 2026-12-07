"""Batch 20: narrow-scope deck and hearing tips/checklist."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page126_deck-deck-repair-tips.html",
    "url": "page126_deck-deck-repair-tips.html",
    "title": "Deck Repair Tips: 10 Mistakes to Avoid | Knox Demand",
    "desc": "Ten deck repair mistakes: ignoring soft wood, skipping fasteners, over-tightening, not checking flashing, and more—plus how to avoid each.",
    "h1": "Deck Repair Tips: 10 Things Homeowners Get Wrong",
    "crumb": "Exterior",
    "img": "img-garden.png",
    "alt": "Deck",
    "answer": "Deck repairs go wrong when homeowners ignore soft wood, skip fastener checks, over-tighten, and ignore flashing. These ten tips target those mistakes.",
    "body": """
<h2>1. Ignoring soft wood</h2>
<p>Soft, spongy boards signal rot. Probe and replace before it spreads.</p>
<h2>2. Skipping the fastener check</h2>
<p>Loose or missing fasteners cause squeaks and boards that fall. Check and replace.</p>
<h2>3. Overtightening screws</h2>
<p>Over-torquing splits boards and strips screws. Snug is enough.</p>
<h2>4. Ignoring flashing</h2>
<p>Failed flashing at the ledger lets water into the house. Fix it, not just the board.</p>
<h2>5. Leaving a wobbly railing</h2>
<p>Railings are a safety item. Tighten/replace hardware or call a pro.</p>
<h2>6. Using the wrong fasteners</h2>
<p>Use corrosion-resistant screws for exterior pressure-treated wood.</p>
<h2>7. Not checking posts and footings</h2>
<p>Rotten posts or footing movement is structural, not a board swap.</p>
<h2>8. Sealing too early</h2>
<p>Wait until the wood is dry and repaired before sealing.</p>
<h2>9. Ignoring stair stringers</h2>
<p>Wobbly or rotted stringers are a fall risk.</p>
<h2>10. Not testing after repair</h2>
<p>Load-test railings and check for movement before using the deck heavily.</p>
""",
    "before": "If the structure is soft/rotten, railings move, or footings are involved, stop and use a professional.",
    "faqs": [
        ("What is the most common deck mistake?", "Ignoring soft wood and rot until it spreads."),
        ("Can a tip prevent a bigger repair?", "Yes—early rot/fastener fixes are cheaper than structural work."),
        ("Should I repair or replace?", "Repair local rot/hardware; replace structural sections or the whole deck if widespread."),
        ("How do I avoid the wrong fastener?", "Use corrosion-resistant screws rated for exterior/pressure-treated wood."),
    ],
    "cta_title": "Avoid deck mistakes",
    "cta_text": "Browse more exterior guides, or use these tips before your next deck repair.",
    "related": [("Browse all home guides", "browse.html"), ("Deck Repair Cost", "page136_deck-deck-repair-cost.html"), ("How to Repair a Deck", "page122_deck-deck-repair.html")],
})

PAGES.append({
    "file": "page130_deck-deck-repair-checklist.html",
    "url": "page130_deck-deck-repair-checklist.html",
    "title": "Deck Checklist: Inspect Before You Start | Knox Demand",
    "desc": "A pre-repair deck checklist: boards, fasteners, railings, posts, footings, flashing, stairs, and moisture/rot checks.",
    "h1": "Deck Checklist: What to Inspect Before You Start",
    "crumb": "Exterior",
    "img": "img-garden.png",
    "alt": "Deck",
    "answer": "Walk the deck before repair: probe boards for soft spots, check fasteners, test railings and stairs, inspect posts/footings and flashing, and look for moisture/rot.",
    "body": """
<h2>Surfaces and boards</h2>
<ul class="checklist">
<li>Probe boards for soft/spongy areas; note locations.</li>
<li>Check for cracked, split, or loose boards.</li>
<li>Look for splinters and protruding fasteners.</li>
</ul>

<h2>Structure and railings</h2>
<ul class="checklist">
<li>Test railings for movement; check brackets/hardware.</li>
<li>Inspect posts and connections for rot.</li>
<li>Check stairs, stringers, and handrails.</li>
</ul>

<h2>Water and flashing</h2>
<ul class="checklist">
<li>Look for water stains, mold, or damp underneath.</li>
<li>Check flashing at the ledger and joints.</li>
<li>Inspect footings for movement/cracks.</li>
</ul>
""",
    "before": "If the structure is rotten, railings move, or footings are involved, stop and use a professional.",
    "faqs": [
        ("What should I check first?", "Probe boards for soft spots and test railings for movement."),
        ("How often should I use this checklist?", "Before any deck repair, and seasonally."),
        ("What if I find rot?", "Replace affected wood and address the moisture source."),
        ("Does this replace a pro inspection?", "No—it is a homeowner walk-through."),
    ],
    "cta_title": "Inspect before you repair",
    "cta_text": "Browse more exterior guides, or run this checklist before your next deck job.",
    "related": [("Browse all home guides", "browse.html"), ("Deck Repair Tips", "page126_deck-deck-repair-tips.html"), ("How to Repair a Deck", "page122_deck-deck-repair.html")],
})

PAGES.append({
    "file": "page128_hearing-hearing-repair-tips.html",
    "url": "page128_hearing-hearing-repair-tips.html",
    "title": "Hearing Aid Tips: 10 Mistakes to Avoid | Knox Demand",
    "desc": "Ten hearing aid mistakes: ignoring wax, wrong battery, not drying, skipping cleaning, and more—plus how to avoid each.",
    "h1": "Hearing Aid Tips: 10 Things Homeowners Get Wrong",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "Hearing aid",
    "answer": "Hearing aid problems often come from wax, batteries, moisture, or skipping cleaning. These ten tips target those mistakes.",
    "body": """
<h2>1. Ignoring wax buildup</h2>
<p>Wax can muffle sound or block receivers. Get it cleaned professionally; don't dig.</p>
<h2>2. Using the wrong battery</h2>
<p>Match the battery size and orientation; wrong batteries damage contacts.</p>
<h2>3. Skipping cleaning</h2>
<p>Regular cleaning of mic/receiver openings keeps performance up.</p>
<h2>4. Wearing them wet</h2>
<p>Moisture damages devices; follow the maker's drying guidance.</p>
<h2>5. Not adjusting fit/volume</h2>
<p>Feedback or weak sound may be fit/volume; a professional can adjust.</p>
<h2>6. Ignoring sudden changes</h2>
<p>Sudden hearing loss or one-sided loss needs medical care, not a device tweak.</p>
<h2>7. Charging/ storing incorrectly</h2>
<p>Follow the maker's charging/storage rules to avoid damage.</p>
<h2>8. Not pairing/resetting</h2>
<p>Phone/app issues are often pairing, not the device; re-pair if needed.</p>
<h2>9. Using the wrong program</h2>
<p>Wrong program/settings can make sound unclear; check the mode.</p>
<h2>10. Delaying replacement/repair</h2>
<p>Persistent issues after basic checks deserve a professional evaluation.</p>
""",
    "before": "Sudden hearing loss, ear pain, or drainage needs medical care. Device repairs/fitting need a hearing professional.",
    "faqs": [
        ("What is the most common hearing aid mistake?", "Ignoring wax/moisture and skipping cleaning."),
        ("Can a tip prevent device damage?", "Yes—proper batteries, drying, and cleaning extend life."),
        ("Should I repair it myself?", "Internal work/fitting needs a hearing professional."),
        ("When is replacement better?", "When repair costs approach a new device or the device is failed."),
    ],
    "cta_title": "Avoid hearing aid mistakes",
    "cta_text": "Browse more health/home guides, or use these tips before your next device issue.",
    "related": [("Browse all home guides", "browse.html"), ("How to Repair a Hearing Aid", "page124_hearing-hearing-repair.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
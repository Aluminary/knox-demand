"""Batch 11: siding, storage, deck, and fireplace blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page102_siding-siding-repair.html",
    "url": "page102_siding-siding-repair.html",
    "title": "How to Repair Siding | Knox Demand",
    "desc": "Loose, cracked, or rotten siding? Work through the panel, fasteners, and caulk, and know when rot or a full re-side needs a pro.",
    "h1": "How to Repair Siding",
    "crumb": "Exterior",
    "img": "img-siding.jpg",
    "alt": "House siding",
    "answer": "Most siding problems are loose panels, cracked vinyl, caulk failure, or rot behind the panel. Repair the local area first; widespread rot or a full re-side needs a contractor.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Loose panels</strong> — fasteners or wind damage.</li>
<li><strong>Cracked/broken vinyl</strong> — impact or age.</li>
<li><strong>Rot or softness</strong> — water intrusion behind the wall.</li>
<li><strong>Gaps/drafts</strong> — caulk, weatherstripping, or panel joints.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Utility knife, pry bar, hammer, caulk, and replacement panels/trim.</li>
<li>Gloves and eye protection; siding can be sharp.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Identify the panel type and how it is fastened.</li>
<li>Loosen the fasteners and gently remove the damaged panel.</li>
<li>Check the sheathing/framing behind for rot; cut out and replace rotten wood.</li>
<li>Install the replacement panel/trim and fasten it per the manufacturer.</li>
<li>Caulk edges, repaint if needed, and check for leaks after a rain.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Panel/trim/caulk</td><td>$50–300</td></tr>
<tr><td>Rot repair</td><td>$200–800 depending on area</td></tr>
<tr><td>Full re-side</td><td>$5,000–15,000+ depending on size/material</td></tr>
</table>

<h2>When to call a pro</h2>
<ul class="plain">
<li>Rot is widespread or the structure is involved.</li>
<li>You need a full re-side or insurance-scale repair.</li>
<li>Siding is high or requires power washing/special tools.</li>
</ul>
""",
    "before": "There is soft, crumbling wood or visible water intrusion inside the wall. Stop patching and get it assessed — moisture will spread.",
    "faqs": [
        ("Why is my siding loose?", "Often failed fasteners or wind; reseal and re-secure, or replace the panel."),
        ("Can I patch vinyl siding myself?", "Yes for small cracks/panels with the right piece and adhesive; large sections may need a pro."),
        ("How do I know if it is rot?", "Soft, crumbly wood or a spongy feel behind the panel; probe carefully."),
        ("Should I re-side instead of repair?", "If damage is widespread or the old wall is failing, re-side may be cheaper long-term."),
    ],
    "cta_title": "Stop the water",
    "cta_text": "Browse more exterior and home maintenance guides, or fix the local panel and check for rot.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page134_storage-storage-repair.html",
    "url": "page134_storage-storage-repair.html",
    "title": "How to Repair Storage | Knox Demand",
    "desc": "Sagging shelves, a wobbly storage unit, or a damaged garage cabinet? Anchor it, replace hardware, and know when a unit needs replacing.",
    "h1": "How to Repair Storage",
    "crumb": "Storage",
    "img": "img-storage.jpg",
    "alt": "Storage shelves and cabinets",
    "answer": "Most storage problems are sagging shelves, loose hardware, or a unit not anchored to the wall. Fix the support and anchor it; replace badly damaged units.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Sagging shelves</strong> — span, load, or broken brackets.</li>
<li><strong>Wobbly unit</strong> — missing hardware or no wall anchor.</li>
<li><strong>Cracked shelves</strong> — thin particleboard or overload.</li>
<li><strong>Stuck drawers/cabinets</strong> — racking, hinges, or debris.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Screwdriver, level, brackets/pins, and anchors appropriate for the wall.</li>
<li>Replacement shelf board or cabinet hardware as needed.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Empty the shelf/unit and inspect the structure.</li>
<li>Replace sagging shelf boards with a correctly sized/thicker board or add a center support.</li>
<li>Tighten or replace loose screws/brackets; use the right screws for the material.</li>
<li>Anchor tall units to the wall with proper anchors to prevent tipping.</li>
<li>Test with light loads before putting heavy items back.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Hardware/anchors/shelf board</td><td>$20–100</td></tr>
<tr><td>Cabinet hinge/drawer repair</td><td>$50–200</td></tr>
<tr><td>Replacement unit (large/garage)</td><td>$150–800+</td></tr>
</table>

<h2>When to replace instead</h2>
<ul class="plain">
<li>The carcass is cracked or the unit is racked beyond repair.</li>
<li>The shelf span is too long for the board; a new design/support is needed.</li>
<li>The unit is unsafe to anchor (e.g., no studs/appropriate wall).</li>
</ul>
""",
    "before": "The unit is tipping, the wall is not suitable for anchors, or the carcass is cracked. Secure it or replace it before use.",
    "faqs": [
        ("Why do shelves sag?", "Span, load, or thin boards; add a support or a thicker/center-braced shelf."),
        ("How do I anchor a storage unit?", "Use studs or proper wall anchors and a bracket rated for the unit's height/weight."),
        ("Can I fix a wobbly cabinet?", "Yes — tighten hardware, replace worn hinges, and check for racking."),
        ("When should a unit be replaced?", "If the carcass is cracked or it cannot be safely anchored."),
    ],
    "cta_title": "Make storage steady",
    "cta_text": "Browse more home organization and maintenance guides, or anchor the unit and fix the shelves.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page122_deck-deck-repair.html",
    "url": "page122_deck-deck-repair.html",
    "title": "How to Repair a Deck | Knox Demand",
    "desc": "Loose boards, a wobbly railing, or rot on a deck? Check fasteners, joists, and flashing, and know when structural repair needs a pro.",
    "h1": "How to Repair a Deck",
    "crumb": "Exterior",
    "img": "img-garden.png",
    "alt": "Deck and outdoor living area",
    "answer": "Most deck issues are loose fasteners, rotted boards/railings, or failed flashing. Repair local rot and hardware first; structural or footing problems need a pro.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Loose/squeaky boards</strong> — fasteners or settling.</li>
<li><strong>Wobbly railing</strong> — loose posts or brackets.</li>
<li><strong>Rot/soft wood</strong> — moisture at ledges, stairs, or posts.</li>
<li><strong>Springy/bounce</strong> — joist or footing issues.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Screwdriver/drill, replacement boards/screws, wood preservative, and caulk/flashing sealant.</li>
<li>Locking pliers and a pry bar for old fasteners.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Inspect boards, railings, posts, and the ledger/joist connections.</li>
<li>Replace rotted boards/posts with treated lumber; pre-drill to avoid splitting.</li>
<li>Re-fasten or replace loose boards with corrosion-resistant screws.</li>
<li>Tighten/replace railing hardware and check the post connections.</li>
<li>Address flashing/water traps and reseal where needed; test for stability.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Boards/screws/sealant</td><td>$50–300</td></tr>
<tr><td>Railing/post repair</td><td>$200–800</td></tr>
<tr><td>Structural/joist/footing repair</td><td>$1,000–5,000+</td></tr>
</table>

<h2>When to call a pro</h2>
<ul class="plain">
<li>Sagging/rotted joists, posts, or footing issues.</li>
<li>Railings that fail a stability check or are high.</li>
<li>Permit/inspection work or a full rebuild.</li>
</ul>
""",
    "before": "The deck rocks, a railing is loose, or you see rot at the ledger/footing. Stop using it until it is stable — fall risk.",
    "faqs": [
        ("Why is my deck wobbly?", "Loose fasteners, rotted connections, or footing/judt issues; check the structure."),
        ("Can I replace a deck board myself?", "Yes, with the right board/screws and pre-drilling; replace neighboring boards if cracked."),
        ("How do I fix a loose railing?", "Tighten/replace brackets and post hardware; if the post is rotted, replace the post."),
        ("When is a deck unsafe?", "Soft/rotted structure, loose railings, or movement that does not stop with tightening."),
    ],
    "cta_title": "Make the deck solid",
    "cta_text": "Browse more exterior and home safety guides, or check fasteners and rot first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page34_fireplace-fireplace-repair.html",
    "url": "page34_fireplace-fireplace-repair.html",
    "title": "How to Repair a Fireplace | Knox Demand",
    "desc": "Fireplace smoking, weak draft, or a cracked firebox? Check the damper, cap, and clearance, and know when a mason or chimney pro is needed.",
    "h1": "How to Repair a Fireplace",
    "crumb": "Fireplace",
    "img": "img-fireplace.jpg",
    "alt": "Fireplace",
    "answer": "Most fireplace issues are draft, damper, cap, or debris. Clean and inspect first; cracked fireboxes, liners, or masonry need a professional.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Smoke into the room</strong> — draft, damper, cap, or blockage.</li>
<li><strong>Weak burn</strong> — air supply, wet wood, or a restricted flue.</li>
<li><strong>Cracked firebox/masonry</strong> — structural and safety issue.</li>
<li><strong>Debris/animals</strong> — nest or leaves in the flue.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Open the damper and confirm the fireplace is clean.</li>
<li>Check the cap and flue for obvious debris from a safe distance.</li>
<li>Use dry, seasoned wood; do not burn trash or treated wood.</li>
<li>Do not use a cracked firebox or a blocked flue.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Damper</strong> — lubricate/adjust or replace if stuck.</li>
<li><strong>Cap/rain cover</strong> — replace or repair.</li>
<li><strong>Firebox/masonry</strong> — repoint or patch by a mason; cracked units may need replacement.</li>
<li><strong>Liner/flue</strong> — inspection and repair/replacement by a chimney pro.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Damper/cap/sealant</td><td>$50–400</td></tr>
<tr><td>Firebox/masonry repair</td><td>$500–3,000+</td></tr>
<tr><td>Liner or full rebuild</td><td>$2,000–10,000+ depending on scope</td></tr>
</table>

<h2>When to call a professional</h2>
<ul class="plain">
<li>Cracked firebox/liner, masonry movement, or a chimney fire.</li>
<li>Persistent smoke/draft problems after cleaning.</li>
<li>Any gas or venting modification.</li>
</ul>
""",
    "before": "You see a cracked firebox, hear a chimney fire (popping/smoke), or smoke fills the room. Stop using it and get a pro.",
    "faqs": [
        ("Why does my fireplace smoke?", "Usually draft, damper, cap, or blockage; inspect and clear restrictions."),
        ("Can I fix a cracked firebox myself?", "Small mortar patches maybe; structural cracks need a mason/pro."),
        ("How often should a chimney be inspected?", "At least annually, and after any chimney fire or storm damage."),
        ("What causes a weak draft?", "Wet wood, a closed damper, a downdraft, or a restricted flue."),
    ],
    "cta_title": "Keep the fire safe",
    "cta_text": "Browse more home safety and fireplace guides, or schedule an inspection/sweep.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
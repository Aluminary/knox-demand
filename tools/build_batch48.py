"""Batch 48: finish three thin checklist blobs.

page130 deck, page132 hearing aid, page250 toilet. Each was a three-bullet stub
(~250-275 words) with a truncated meta description. These are three different
jobs, not variants of one, so they get real checklists, cost tables, and FAQs.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page130_deck-deck-repair-checklist.html",
    "url": "page130_deck-deck-repair-checklist.html",
    "title": "Deck Checklist: Inspect Before You Start | Knox Demand",
    "desc": "Walk your deck before repair: probe boards for rot, check posts, footings, railings, stairs, flashing, and fasteners, and know what needs a pro in Knoxville.",
    "h1": "Deck Checklist: What to Inspect Before You Start",
    "crumb": "Exterior",
    "img": "img-wooden-deck.jpg",
    "alt": "A wooden deck with visible boards and railings seen from the side in daylight",
    "answer": "Walk the deck before you cut, screw, or replace a board. This checklist covers the surface, the structure, the railings and stairs, the water paths, and the hardware that holds it together. Write down what you find before you fix it, because the cause matters more than the patch.",
    "body": """
<h2>Start with the boards</h2>
<p>Look at every visible surface, including the undersides you can reach. Press each board with a screwdriver or the handle of a tape measure. Soft, spongy, or punky wood is rot or long-term moisture, and a new board over it will fail. Check for cracks, splits, exposed ends, and boards that sit higher or lower than their neighbors. Note locations with a phone photo so you can track changes.</p>
<ul>
<li>Probe boards in a grid, not just the visible faces.</li>
<li>Press between boards and at the ends where water collects.</li>
<li>Look for dark stains, raised grain, or fungal growth.</li>
<li>Tap for hollow sounds that differ from the surrounding wood.</li>
</ul>

<h2>Structure: posts, beams, and footings</h2>
<p>The surface can look fine while the posts are soft at the base. Check post bases for moisture damage, especially where concrete meets wood. Look for cracks in beams and any sign the deck has settled. A string level shows slope, but movement after rain is more telling than a single reading.</p>
<ul>
<li>Check post bases and the wood-to-concrete connection.</li>
<li>Look for cracks, splits, or crushing in beams and joists.</li>
<li>Compare deck height against the house and the steps.</li>
<li>Check that the ledger is fastened and not pulling away.</li>
</ul>

<h2>Railings, guards, and stairs</h2>
<p>Railings are a safety item, not a cosmetic one. Push on each post and rail in several directions. A railing that moves under hand pressure is a code and injury issue. Check stair stringers, treads, and handrails for looseness, and confirm guards are tall enough with no opening a child can slip through.</p>
<ul>
<li>Test each railing post with a firm push and pull.</li>
<li>Check brackets, bolts, and connectors for rust or looseness.</li>
<li>Inspect stair stringers, treads, and handrail attachment.</li>
<li>Measure guard height and check gaps at the bottom.</li>
</ul>

<h2>Water, flashing, and the ledger</h2>
<p>Water damage usually starts where water cannot drain. Look at the junction where the deck meets the house, the flashing above the ledger, and the gaps at joints. Clogged weep holes, missing washers, and backed-up drainage paths all shorten the life of the structure. Fix the path of water before you finish the surface.</p>
<ul>
<li>Inspect the ledger board and flashing at the house.</li>
<li>Clear weep holes and drainage paths.</li>
<li>Check joints and end grain where water sits.</li>
<li>Look for stains or mold on the underside and on walls behind.</li>
</ul>

<h2>Fasteners and hardware</h2>
<p>Stainless or coated fasteners resist corrosion in outdoor wood. Replace rusted or missing fasteners as you repair, and check for protruding screws that snag shoes or thumbs. If the deck is older, confirm the fasteners match the wood and the coating.</p>

<h2>What you will spend</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Deck board replacement, per board</td><td>$8-$35</td></tr>
<tr><td>Railing post or bracket</td><td>$15-$60</td></tr>
<tr><td>Structural screw or lag</td><td>$0.50-$3 each</td></tr>
<tr><td>Flashing or z-flashing repair</td><td>$10-$60</td></tr>
<tr><td>Wood preservative treatment</td><td>$20-$80</td></tr>
<tr><td>Ledger board repair or replacement</td><td>$150-$600</td></tr>
<tr><td>Footing repair or replacement</td><td>$300-$1,200</td></tr>
<tr><td>Full railing rebuild</td><td>$250-$900</td></tr>
<tr><td>Rot repair or sistering a joist</td><td>$400-$1,500</td></tr>
<tr><td>Professional deck inspection</td><td>$150-$400</td></tr>
</tbody>
</table>
<p>These are ranges for a homeowner in Knoxville with ordinary access and no permit. The low end is materials and a Saturday. The high end usually means the cause was bigger than the visible damage. Use the table to plan, not to set a ceiling.</p>

<h2>When to stop and call a pro</h2>
<p>Stop if the ledger is pulling away, a post is soft where it meets concrete, a footing has moved or cracked, or a guard is loose enough to tip. Those are structure and safety issues, and a patch will not hold. Photograph the area, keep the deck out of use, and get an inspection before you buy materials.</p>
""",
    "before": "Do not cut, lift, or screw anything until the boards, posts, and railings have been checked. If the structure is soft, the ledger is loose, or a guard moves, stop and get an inspection before you buy materials.",
    "faqs": [
        ("How can I tell rot from ordinary moisture?", "Press the wood with a screwdriver. Soft or punky material that gives way is rot, especially if it is dark, stained, or smells musty. Wood that is damp but firm and dries back to normal is moisture, not rot, and it needs a drainage fix rather than a replacement."),
        ("Can I replace a deck board without fixing the joist?", "Only if the joist under it is sound. If the joist is soft, cracked, or rotted, a new board will just sit on a failed support. Sister or replace the joist first, then cut and fasten the new board with the correct screws."),
        ("How often should I inspect my deck?", "Once in spring and once in fall, after any storm that brings down limbs or drives rain into the house. Check it again before you paint or seal, since those jobs expose problems you would otherwise miss."),
        ("Does this checklist replace a structural inspection?", "No. It is a homeowner walk-through that finds obvious problems. If posts, footings, or the ledger are involved, or the deck feels wrong underfoot, get a professional to look at it."),
    ],
    "cta_title": "Inspect before you buy",
    "cta_text": "Run this deck checklist, write down the failures, and sort them into DIY and pro work before you spend money on boards or fasteners.",
    "related": [
        ("Deck Repair Tips: 10 Mistakes to Avoid", "page126_deck-deck-repair-tips.html"),
        ("How to Repair a Deck: A Step-by-Step Guide", "page122_deck-deck-repair.html"),
        ("How Much Does Deck Repair Cost in 2026?", "page136_deck-deck-repair-cost.html"),
        ("Deck Repair Guide: Materials, Tools, and Sequence", "page134_deck-deck-repair-guide.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page132_hearing-hearing-repair-checklist.html",
    "url": "page132_hearing-hearing-repair-checklist.html",
    "title": "Hearing Aid Checklist: Inspect Before Starting | Knox Demand",
    "desc": "Check the device and ears before service: battery, wax, mic and receiver openings, moisture, fit and feedback, and pairing. Know what you can fix yourself.",
    "h1": "Hearing Aid Checklist: What to Check Before You Start",
    "crumb": "Health and devices",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid and its small cleaning tool on a clean table",
    "answer": "Check the device and the ear before you book a repair. Most hearing aid problems are batteries, wax, moisture, fit, or pairing, and most of those you can check at home. Sudden hearing loss, ear pain, or drainage is medical care, not a device repair.",
    "body": """
<h2>Batteries and charging</h2>
<p>Open the battery door and look at the cell for corrosion, a bent contact, or the wrong size. Insert the battery with the flat side facing the way the markings show, then confirm the device powers on and switches programs. For a rechargeable model, charge it fully, wipe the contacts, and check that the charging indicator behaves the same way it did when the device was new.</p>
<ul>
<li>Check the battery size and the contacts for corrosion.</li>
<li>Confirm the device powers on and changes programs.</li>
<li>For rechargeables, clean contacts and check the indicator.</li>
</ul>

<h2>Wax, debris, and openings</h2>
<p>Wax is the most common cause of weak or muffled sound. Use the tool that came with the device, and work from the outside in so you do not push wax deeper into the microphone or receiver. Check the mic ports, the receiver opening, and the tube if the device has one. A clogged port that looks clean on the surface can still be blocked a millimeter inside.</p>
<ul>
<li>Inspect mic ports and the receiver opening.</li>
<li>Clean with the supplied tool, not a pin or a toothpick.</li>
<li>Check the tube for cracks, softening, or a blockage.</li>
</ul>

<h2>Fit, domes, and molds</h2>
<p>A dome that is cracked, plugged, or the wrong size causes weak high frequencies and feedback. Look for cracks and tears, wipe it gently with a dry cloth, and replace it if it is damaged. A custom mold that has loosened or changed shape usually needs a professional impression. Do not trim or heat a mold at home.</p>
<ul>
<li>Look for cracks, tears, or a plugged vent in the dome.</li>
<li>Confirm the dome is the size the device expects.</li>
<li>Note any looseness at the ear or a changing fit.</li>
</ul>

<h2>Sound, feedback, and programs</h2>
<p>Whistling usually means the device is sitting too loosely or something is near the microphone. Check placement, take out earrings, and try the program that matches the setting. Test the device in a quiet room and in a noisy one. If sound is unclear in only one ear, or if it changed suddenly, treat that as a medical question.</p>
<ul>
<li>Test in a quiet room and in background noise.</li>
<li>Try the program that matches your setting.</li>
<li>Note one-ear or sudden changes for a clinician.</li>
</ul>

<h2>Pairing and apps</h2>
<p>Re-pair with the phone or app if connections drop. Put the device in pairing mode, confirm the app sees it, and remove old or duplicate entries. An app update can reset settings, so note your preferred programs before you start. If the device pairs but sound is asymmetric, that points to the device or the ear, not the connection.</p>
<ul>
<li>Put the device in pairing mode and re-add it.</li>
<li>Remove old or duplicate paired devices.</li>
<li>Note settings before an app update resets them.</li>
</ul>

<h2>Moisture and cleaning</h2>
<p>Dry the device the way the manufacturer specifies, and use a provided dryer if there is one. Avoid a hair dryer or direct heat, which can damage the receiver. Store the device with the battery door open and the case dry. If moisture keeps returning, the cause may be sweat, rain, or a poorly sealed earmold.</p>
<ul>
<li>Dry per the maker's guidance, with no direct heat.</li>
<li>Store with the door open and the case dry.</li>
<li>Note recurring moisture and its source.</li>
</ul>

<h2>What you will spend</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Disposable battery, each</td><td>$1-$3</td></tr>
<tr><td>Rechargeable battery</td><td>$30-$80</td></tr>
<tr><td>Dome or tip set</td><td>$5-$20</td></tr>
<tr><td>Wax filter or guard</td><td>$2-$10</td></tr>
<tr><td>Tube or receiver replacement</td><td>$40-$120</td></tr>
<tr><td>Professional cleaning and check</td><td>$25-$60</td></tr>
<tr><td>Repair or adjustment visit</td><td>$75-$300</td></tr>
<tr><td>Mold or earmold replacement</td><td>$150-$400</td></tr>
<tr><td>Hearing evaluation and fitting</td><td>$50-$150</td></tr>
<tr><td>New hearing aid, pair</td><td>$1,000-$3,000+</td></tr>
</tbody>
</table>
<p>Prices assume a retail or insurance-supported device and a routine visit. A repair that opens the housing usually costs more than a new entry-level device, so ask for the number before you approve the work.</p>

<h2>When to stop and call a professional</h2>
<p>Stop if the device cracked, a component fell out, or the fitting has changed and the device no longer seals. Keep the old battery and note the programs you used. Sudden hearing loss, ear pain, drainage, or a device that stopped after a head injury needs a clinician, not a repair shop.</p>
""",
    "before": "Sudden hearing loss, ear pain, drainage, or a device that stopped after a head injury needs a doctor, not a screwdriver. Keep the old battery and note the programs and settings you were using.",
    "faqs": [
        ("What should I check first?", "The battery or charge, then wax at the microphone and receiver openings. Those two account for most complaints. If the device powers on and the openings look clean, move to fit and feedback."),
        ("How often should I use this checklist?", "Before any sound problem, and as routine care every few months. Clean the openings on the schedule the maker gives, and check the battery before a long day or trip."),
        ("What if I find moisture inside the device?", "Dry it per the manufacturer's guidance and use a provided dryer if you have one. If moisture keeps coming back, or the device still fails after drying, that needs service because the cause may be sweat or a sealed housing."),
        ("Does this checklist replace a professional fitting or repair?", "No. It finds the simple causes. A fitting change, a mold, or work inside the housing needs a hearing professional, and some symptoms need a medical provider first."),
    ],
    "cta_title": "Check the simple causes first",
    "cta_text": "Run through battery, wax, fit, and pairing, and note what changes. Bring the notes to your next appointment so the check takes less time.",
    "related": [
        ("Hearing Aid Tips: 10 Mistakes to Avoid", "page128_hearing-hearing-repair-tips.html"),
        ("How to Repair a Hearing Aid: What Is Safe to Do", "page124_hearing-hearing-repair.html"),
        ("Hearing Aid Services: What to Expect and What to Ask", "page140_hearing-hearing-repair-services.html"),
        ("Hearing Aid Home Repair: A Practical Guide", "page136_hearing-hearing-repair-guide.html"),
        ("How Much Does Hearing Aid Repair Cost in 2026?", "page138_hearing-hearing-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page250_toilet-toilet-repair-checklist.html",
    "url": "page250_toilet-toilet-repair-checklist.html",
    "title": "Toilet Checklist: What to Inspect Before You | Knox Demand",
    "desc": "Before any toilet repair, check the tank and base: flapper, chain, fill valve, water level, supply connections, tank bolts, base leaks, and how it flushes.",
    "h1": "Toilet Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-toilet.jpg",
    "alt": "A closed toilet in a bathroom with the lid up and the tank visible",
    "answer": "Check the tank and base before you buy a part. Most toilet problems are the flapper, the chain, the fill valve, or a loose connection, and a five-minute look tells you which. A cracked bowl, a leaking base, or a supply you cannot shut off is a plumber job.",
    "body": """
<h2>Tank components</h2>
<p>Lift the lid carefully and set it on a towel, not the floor. Look at the flapper first: it should sit flat over the valve, with the chain giving a little slack but not tangled. A warped, cracked, or mineral-crusted flapper leaks water into the bowl and keeps the fill valve running. Check the fill valve and the water level, which should sit below the overflow. Look for condensation on the tank and at the tank bolts.</p>
<ul>
<li>Check the flapper for wear, warping, or a poor seal.</li>
<li>Inspect the chain for length, slack, or entanglement.</li>
<li>Check the fill valve and the water level.</li>
<li>Look for condensation or leaks at the tank bolts.</li>
</ul>

<h2>Base and supply</h2>
<p>Water at the base usually means the wax ring or the bolts have failed, and that is not a part you can swap in a few minutes. Look for staining, softness in the flooring, or a toilet that rocks. Check the supply line for kinks, corrosion, or a tight connection, and confirm the shutoff valve actually turns. If the valve is seized, do not force it.</p>
<ul>
<li>Check the base for leaks, rocking, or soft flooring.</li>
<li>Inspect the supply line and its connection.</li>
<li>Confirm the shutoff valve turns and holds.</li>
<li>Check tank bolts for tightness and corrosion.</li>
</ul>

<h2>Performance</h2>
<p>Flush and watch how the bowl drains and refills. A weak flush, water that refluxes, or a double flush points to the flapper, the fill, or an obstructed rim. If water keeps running after the fill stops, the flapper is not sealing. For a slow leak, put a few drops of food coloring in the tank and wait without flushing; color in the bowl means water is past the flapper.</p>
<ul>
<li>Flush and note strength, reflux, or double flushing.</li>
<li>Watch for running water after the fill stops.</li>
<li>Try the dye test for a slow flapper leak.</li>
<li>Note the fill sound and how long refill takes.</li>
</ul>

<h2>What you will spend</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Flapper, each</td><td>$5-$25</td></tr>
<tr><td>Fill valve</td><td>$15-$60</td></tr>
<tr><td>Supply line</td><td>$8-$25</td></tr>
<tr><td>Wax ring</td><td>$10-$40</td></tr>
<tr><td>Tank bolts</td><td>$5-$15</td></tr>
<tr><td>Chain or flapper kit</td><td>$5-$15</td></tr>
<tr><td>Plumber service call</td><td>$100-$250</td></tr>
<tr><td>Toilet replacement</td><td>$200-$600+</td></tr>
<tr><td>Installation and hauling</td><td>$100-$300</td></tr>
<tr><td>Water damage cleanup, if it started early</td><td>$300-$1,000+</td></tr>
</tbody>
</table>
<p>The cheap parts are cheap until the water finds the ceiling. A flapper that weeps for months can stain a ceiling below, and that cost is the reason to fix a running toilet when you notice it.</p>

<h2>When to stop and call a plumber</h2>
<p>Stop if the bowl is cracked, the base is leaking, the toilet rocks after you tighten the bolts, or you cannot find a shutoff that works. If the supply line is frozen or the valve is seized, do not force it. Turn off the main if you can, and keep the area dry until someone looks at it.</p>
""",
    "before": "If the bowl is cracked, the base is leaking, the water will not stop, or you cannot find a working shutoff, stop and call a plumber. Turn off the main supply if the leak is active, and keep the area dry.",
    "faqs": [
        ("What should I check first?", "The flapper, the chain, and the fill valve in the tank. Those cover most running and weak-flush problems. If the base is wet or the toilet rocks, move to the base and the wax ring."),
        ("How often should I use this checklist?", "Before any toilet repair, and as a quick walk-through every few months. Check it before a trip or before guests arrive, since a running toilet is easy to miss and expensive to ignore."),
        ("What if I find a base leak?", "Treat it as a wax ring or bolt problem and call a plumber. Lifting the toilet to reseal it can work, but the floor may be soft and the old wax may not be reusable."),
        ("Does this checklist replace a plumber's inspection?", "No. It finds the common household causes. Cracked porcelain, repeated leaks, or a supply problem that will not shut off needs a professional."),
    ],
    "cta_title": "Look before you buy a part",
    "cta_text": "Check the tank and base, note which symptom you have, and buy only the part the symptom points to. Then test the repair before you call it done.",
    "related": [
        ("How to Repair a Toilet: A Step-by-Step Guide", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair Tips: 10 Mistakes to Avoid", "page246_toilet-toilet-repair-tips.html"),
        ("Toilet Repair Guide: Parts, Tools, and Sequence", "page254_toilet-toilet-repair-guide.html"),
        ("How Much Does Toilet Repair Cost in 2026?", "page256_toilet-toilet-repair-cost.html"),
        ("Plumbing Services: What to Expect and What to Ask", "page59_service-plumbing-services.html"),
    ],
})

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

redirect_sources = set()
for _line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    _line = _line.strip()
    if _line and not _line.startswith("#"):
        redirect_sources.add(_line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "\u2014" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u in os.listdir(CONTENT) and u not in redirect_sources, p["file"] + " related dead: " + u
    assert p["file"] not in rel, p["file"] + " self-linked"
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in redirect_sources, p["file"] + " is a redirect source"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words} tr={h.count('<tr>')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
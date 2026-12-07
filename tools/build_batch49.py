"""Batch 49: finish three thin template blobs.

page230 sink checklist (plumbing inspection), page136 deck repair cost
(exterior pricing), page128 hearing aid tips (device care). Three different
jobs, so each gets its own structure: inspection steps and parts for the
checklist, a priced scope for the cost page, and ten worked tips for the
tips page. No two pages share a job.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page230_sink-sink-repair-checklist.html",
    "url": "page230_sink-sink-repair-checklist.html",
    "title": "Sink Repair Checklist: What to Inspect First | Knox Demand",
    "desc": "Check a kitchen or bathroom sink before you repair it: supply lines, drain trap, faucet base, stopper, disposal, and the shutoffs, plus what needs a plumber.",
    "h1": "Sink Repair Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "A kitchen sink with a faucet and supply lines running under the counter",
    "answer": "Walk the sink before you turn a wrench. The supply side, the drain, and the fixture itself fail in different places, and a five-minute look tells you which one to buy. Cracked porcelain, soft cabinet flooring, or a shutoff that will not close is a plumber job.",
    "body": """
<h2>Know what kind of sink you have</h2>
<p>Start by identifying the fixture. A single-bowl kitchen sink, a double bowl, and a bathroom vanity each fail in different places, and a double bowl has a drain for each basin that has to line up with the trap. Note whether the sink is undermount or top-mount, because an undermount sink hangs on clips or a support bar and leaks at the rim when those let go. Look for a garbage disposal, an air gap, or a dishwasher branch. Each adds a connection that can weep, and each changes what you would replace.</p>
<p>Take photos before you shut anything off. The cabinet floor, the supply connections, and the drain path are easier to describe from a picture than from memory, and a plumber can quote the job from the same view.</p>

<h2>Shut the water off before you open the cabinet</h2>
<p>Two shutoffs usually sit under the sink, one on the hot line and one on the cold. Turn each clockwise until it stops, then open the faucet to confirm the pressure is gone. If the valve handle feels loose or the stem looks corroded, do not force it. A valve that breaks at the stem turns a slow drip into a flood, and the repair is bigger than the job you started.</p>
<p>If you cannot find a working shutoff, close the main supply and wait. If the main is in a basement or crawlspace you have not used before, find it before you need it, not during the repair.</p>

<h2>Check the supply lines and valves</h2>
<p>Braided steel supply lines are common, and they usually fail at the crimp or the end fitting rather than in the middle of the hose. Look for bulges, white or green mineral crust, and rust stains. A line that feels soft or spongy when you squeeze it gently is tired, even if it is not dripping. Replace a line that shows any of those signs before you use the fixture again, and replace the shutoff at the same time if the valve body is corroded.</p>
<ul>
<li>Check both lines, not just the one that looks wet.</li>
<li>Look at the connection under the valve, where fittings hide.</li>
<li>Note the age of the lines if you can find a date stamp.</li>
<li>Replace a corroded shutoff instead of turning it harder.</li>
</ul>

<h2>Check the drain and the trap</h2>
<p>Put a bucket under the trap and a towel on the cabinet floor. Loosen the slip nuts by hand or with a channel wrench, and expect a little water to come out. The P-trap holds water to block sewer gas, so it should be full when you finish. Hand-tighten plastic slip nuts. Overtightening cracks them, and a cracked trap leaks every time the sink runs. If the trap is cracked or a nut is stripped, replace the trap kit instead of reusing the old parts.</p>

<h2>Check the faucet and the base</h2>
<p>With the water off, look at the base of the faucet and the connections under the handle. A leak at the base often appears only when the water runs, so turn the water back on and watch with a dry paper towel under the cabinet. Remove the aerator to test flow, and check the cartridge or valve if the handle drips. On a top-mount sink, lift the faucet carefully and look under it for a loose mounting nut or a worn gasket.</p>

<h2>Check the stopper, overflow, and disposal</h2>
<p>A pop-up stopper that will not close or will not lift usually needs the lift rod adjusted, not replaced. Run water and watch the overflow hole. Water rising there means the drain is partly blocked, and clearing the drain is the fix, not a new stopper. If there is a disposal, check the mounting collar and the dishwasher connection for leaks. Never reach into a disposal while it is plugged in, and check the circuit if the unit trips.</p>

<h2>What you will spend</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Aerator replacement</td><td>$5-$15</td></tr>
<tr><td>Braided supply line, each</td><td>$8-$25</td></tr>
<tr><td>Shutoff valve replacement</td><td>$10-$40</td></tr>
<tr><td>P-trap or trap kit</td><td>$10-$30</td></tr>
<tr><td>Faucet cartridge or valve</td><td>$10-$40</td></tr>
<tr><td>Faucet replacement, supply included</td><td>$100-$400</td></tr>
<tr><td>Sink replacement and install</td><td>$200-$700</td></tr>
<tr><td>Drain snake or auger, rental or service</td><td>$0-$150</td></tr>
<tr><td>Plumber service call</td><td>$100-$250</td></tr>
<tr><td>Water damage repair, if a leak ran</td><td>$300-$1,000+</td></tr>
</tbody>
</table>
<p>These are ranges for a homeowner in Knoxville with ordinary access and no permit. The low end is a part and an afternoon. The high end usually means the leak ran for a while before anyone found it, which is the reason to look under the sink now instead of after a stain appears.</p>

<h2>When to stop and call a plumber</h2>
<p>Stop if water is actively running under the cabinet, the cabinet floor is soft or stained, you smell sewage, or the shutoff will not close. A supply line that fails while you are working can release water fast, so know where the main is before you start. If the drain is clogged below the trap, or the sink does not drain at all, that is a drain problem and the trap is only the top of it.</p>
""",
    "before": "Turn the water off and confirm it before you loosen a fitting. If water is already running, shut the main off and keep the area dry until someone looks at it. A valve that will not close is a reason to stop, not to force it.",
    "faqs": [
        ("What should I check first?", "The shutoffs, then the supply lines under the cabinet. If the water will not stop, nothing else matters. If the lines look dry, move to the drain and the trap."),
        ("How often should I check my sink?", "Before any repair, and as a quick look every six months. Check under the cabinet after a heavy use period or a holiday, when a slow leak has more time to show."),
        ("What if I find water under the cabinet?", "Shut the supply off and dry the area. Small spills can dry, but soft wood or a damp smell means the leak is still feeding somewhere. Take a photo and call a plumber if it returns."),
        ("Does this checklist replace a plumber's inspection?", "No. It finds the common household causes. A cracked drain below the trap, a failed shutoff, or a leak inside a wall needs professional equipment and a plumber."),
    ],
    "cta_title": "Inspect before you open the cabinet",
    "cta_text": "Work the checklist in order, note what you find, and buy only the part the symptom points to. Then test the repair before you call it done.",
    "related": [
        ("How to Repair a Sink Faucet: A Complete Guide", "page222_sink-sink-repair.html"),
        ("Sink Tips: 10 Things Homeowners Get Wrong", "page226_sink-sink-repair-tips.html"),
        ("How to Fix a Sink: Drains, P-Traps, Leaks, and Clogs", "page228_sink-sink-repairs.html"),
        ("How Much Does Sink Repair Cost in 2026?", "page236_sink-sink-repair-cost.html"),
        ("How to Unclog a Sink: A Complete Guide", "page05-unclog-sink.html"),
    ],
})

PAGES.append({
    "file": "page136_deck-deck-repair-cost.html",
    "url": "page136_deck-deck-repair-cost.html",
    "title": "Deck Repair Costs in 2026: Boards, Posts, and Railings",
    "desc": "Deck repair costs in 2026 for boards, railing, posts, footings, and rot repair, plus what drives the price in Knoxville and when repair is not worth it.",
    "h1": "How Much Does Deck Repair Cost in 2026?",
    "crumb": "Exterior",
    "img": "img-wooden-deck.jpg",
    "alt": "A wooden deck with visible boards, a railing, and posts seen from the side",
    "answer": "Deck repair ranges from a few hundred dollars for boards and fasteners to several thousand for structural work. The price depends on which part of the deck is failing, how much access the crew has, and whether hidden rot is found. A scope without those details is not a price.",
    "body": """
<h2>What a deck repair actually includes</h2>
<p>Deck work is not one job. Replacing five boards is a materials run. Replacing railing posts means cutting, fitting, and refastening framing. A deck with a rotted ledger or soft post bases needs structural work, and that is where the price jumps. Break the job into parts before you compare quotes, because a low bid that leaves the ledger or a post untouched is not cheaper. It is just a different scope.</p>

<h2>Typical deck repair costs</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Deck board replacement, per board</td><td>$8-$35</td></tr>
<tr><td>Railing post or bracket</td><td>$15-$60</td></tr>
<tr><td>Structural screw or lag, each</td><td>$0.50-$3</td></tr>
<tr><td>Ledger board repair or replacement</td><td>$150-$600</td></tr>
<tr><td>Post base or footing repair</td><td>$300-$1,200</td></tr>
<tr><td>Railing rebuild, about 10 linear feet</td><td>$250-$900</td></tr>
<tr><td>Rot repair or sistering a joist</td><td>$400-$1,500</td></tr>
<tr><td>Stair repair or a new stair</td><td>$150-$800</td></tr>
<tr><td>Professional deck inspection</td><td>$150-$400</td></tr>
<tr><td>Full deck replacement</td><td>$4,000-$15,000+</td></tr>
</tbody>
</table>
<p>These ranges assume a single-family home in Knoxville with ordinary access and no permit. They exclude demolition and hauling on the lower end, so ask. The low numbers are materials and a Saturday. The high numbers usually mean the cause was larger than the visible damage, or that the crew had to move furniture, soil, or a fence to reach the work.</p>

<h2>What moves the price</h2>
<p><strong>Scope first.</strong> Boards are the cheapest part of a deck. Railing, stairs, and structure cost more per hour and need more skill. A job that replaces a rail section on one side is not comparable to a job that rebuilds the whole guard.</p>
<p><strong>Material.</strong> Pressure-treated pine, cedar, and composite do not cost the same per board, and composite needs different fasteners and more care at the ends. If the quote swaps materials, the price changes even when the scope looks the same.</p>
<p><strong>Access and site conditions.</strong> A deck with room to lay boards and set a scaffold is cheaper than one boxed in by planting, a roof edge, or a finished wall. Small access raises labor more than it raises materials.</p>
<p><strong>Cause, not just damage.</strong> If the deck is wet because a gutter dumps on the ledger, replacing boards without fixing the water puts you back in the same spot. A fair quote names the moisture source and the repair that addresses it.</p>
<p><strong>Permits and disposal.</strong> Some structural work and most re-railing need a permit in Knoxville. Old deck boards and rail sections are bulky, and hauling is a line item that is often left off.</p>

<h2>Repair or replace</h2>
<p>Add up the repair, including the work that will be needed again, and compare it with replacement. If the repair comes to more than half of what a new deck costs for the same size, the arithmetic usually favors replacement. That is a starting point, not a rule. A small deck with one bad section is often worth fixing, and a large deck with a localized rail problem can be repaired without touching the structure.</p>
<p>Look at the age of the deck and the remaining life of the wood. A deck that is near the end of its service life, with several failing areas, is a candidate for replacement even if one section looks repairable. Ask for the repair in writing, including what happens if hidden rot is found once the boards come off.</p>

<h2>What a quote should include</h2>
<ul>
<li>Which boards, railing sections, and structural members are in scope.</li>
<li>Whether flashing, fasteners, and joist sistering are included.</li>
<li>Whether disposal and permit fees are in the price.</li>
<li>What the contractor will do if rot is found behind a board.</li>
<li>A start date and a payment schedule tied to the work, not the whole job up front.</li>
</ul>

<h2>When to stop and call a pro</h2>
<p>Stop if the ledger is pulling away from the house, a post is soft where it meets concrete, a footing has cracked or moved, or a guard is loose enough to tip. Those are structural and safety problems, and a patch will not hold. Keep the deck out of use and get an inspection before you buy materials.</p>
""",
    "before": "Do not start pulling boards until you know how much deck is affected. If the ledger, a post, or a footing is involved, stop and get an inspection. Keep the deck out of use if a guard moves.",
    "faqs": [
        ("What is the average deck repair cost?", "Local repairs often run $200-$2,500, with structural work at the top of that range. Full replacement is a separate number and usually starts around $4,000."),
        ("What is the cheapest repair I can do myself?", "Replacing loose boards, fasteners, and a railing bracket is the low end. It only makes sense if the boards and framing underneath are sound and the water source is fixed."),
        ("When is replacement better than repair?", "When the repair adds up to more than half of replacement cost, or when the ledger, posts, or footings are involved. Repeated repairs on an old deck usually cost more in total."),
        ("Does insurance cover deck rot?", "Insurers may cover sudden damage such as a storm or fire. Long-term rot and wear are usually treated as maintenance. Read the policy and ask the adjuster before you count on coverage."),
    ],
    "cta_title": "Price the scope before the deck",
    "cta_text": "Write down which parts are failing and get a written scope that names boards, railing, structure, and disposal. Compare like with like, not a total with a guess.",
    "related": [
        ("How to Repair a Deck: A Complete Guide", "page122_deck-deck-repair.html"),
        ("Deck Repair Tips: 10 Mistakes to Avoid", "page126_deck-deck-repair-tips.html"),
        ("Deck Checklist: What to Inspect Before You Start", "page130_deck-deck-repair-checklist.html"),
        ("Deck Repair Guide: Inspect, Plan, Fix It", "page134_deck-deck-repair-guide.html"),
        ("Deck Repair Services: How to Hire a Pro", "page138_deck-deck-repair-services.html"),
    ],
})

PAGES.append({
    "file": "page128_hearing-hearing-repair-tips.html",
    "url": "page128_hearing-hearing-repair-tips.html",
    "title": "Hearing Aid Mistakes: 10 Fixes to Try First | Knox Demand",
    "desc": "Ten common hearing aid mistakes and the simple checks that fix them: wax, batteries, moisture, fit, programs, pairing, and when to call a professional.",
    "h1": "Hearing Aid Mistakes: 10 Things to Fix First",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid and its cleaning tool on a clean table",
    "answer": "Most hearing aid complaints come back to wax, batteries, moisture, fit, or pairing, and most of those can be checked at home. Work through them in that order. Sudden hearing loss, ear pain, or drainage is medical care, not a device setting.",
    "body": """
<h2>1. Ignoring wax buildup</h2>
<p>Wax is the most common reason a device sounds thin or muffled. It collects at the microphone port and the receiver opening, and a blockage that looks clean from the outside can still be a millimeter deep. Use the cleaning tool that came with the device and work from the outside in. Do not use a pin, a toothpick, or a cotton swab, because each one can push wax farther into the port or scratch the opening.</p>
<p>If the device still sounds weak after a proper cleaning, the wax may be behind a filter or guard. Replace the filter if the maker sells one for your model, and if sound does not return, book a cleaning. Wax that keeps coming back quickly often means the device needs a professional cleaning rather than another home attempt.</p>

<h2>2. Using the wrong battery</h2>
<p>Batteries are sized by a code printed on the package, and the orientation matters as much as the size. A battery that goes in backward will not power the device, and one that is the wrong size can sit too deep or not seat at all. Check the contacts for white or green crust and clean them with a dry cloth. For rechargeable models, charge fully, wipe the contacts, and confirm the charging indicator behaves the same way it did when the device was new.</p>

<h2>3. Skipping cleaning</h2>
<p>A quick cleaning every week prevents most performance problems. Clean the microphone and receiver openings, wipe the outside of the device with a dry cloth, and check the tube or domes for cracks and buildup. Do this before you notice a change, not only when the sound drops. A device that is cleaned regularly also dries better, because there is less wax and moisture holding onto the surfaces.</p>

<h2>4. Wearing them wet or in the wrong conditions</h2>
<p>Sweat, rain, and hair product all shorten the life of a device. Follow the maker's drying routine, and use a provided dryer if you have one. Avoid a hair dryer or direct heat, which can damage the receiver. If you exercise or work outdoors, plan to dry the device when you take it off. Store it with the battery door open and the case dry, not in a damp bathroom drawer.</p>

<h2>5. Not adjusting the fit or the program</h2>
<p>Feedback, or whistling, usually means the device is sitting too loosely or something is close to the microphone. Check placement, take out earrings, and try the program that matches the setting. A cracked or plugged dome can cause weak high frequencies and whistle at the same time. A custom mold that has loosened or changed shape usually needs a professional impression. Do not trim or heat a mold at home.</p>

<h2>6. Ignoring sudden or one-sided changes</h2>
<p>Hearing that drops suddenly in one ear, or a device that stops working on one side only, needs a medical review, not a device reset. Sudden hearing loss is treated as time-sensitive, and the earlier it is evaluated, the better the usual outcome. The same goes for ear pain, drainage, dizziness, or a change that came with an ear infection. Note which ear and when it started, and bring that information to the visit.</p>

<h2>7. Charging and storing incorrectly</h2>
<p>Rechargeable devices depend on a clean charging contact and a consistent routine. Charge the device the way the maker specifies, and do not leave it on a charger that gets hot. If charging stops, clean the contacts and check the charging stand. For battery models, store the device with the door open so air moves, and remove the battery for long storage. A device stored damp will develop problems that look like a fault.</p>

<h2>8. Not pairing or resetting when the app drops out</h2>
<p>Connection problems are often pairing problems, not device problems. Put the device in pairing mode, confirm the phone or app sees it, and remove old or duplicate entries. An app update can reset settings, so note your preferred programs before you start. If the device pairs but the sound is still one-sided, that points to the device or the ear, not the connection.</p>

<h2>9. Using the wrong program or turning the volume up</h2>
<p>Programs are set for different listening situations, and the wrong one can make speech unclear even when the device is working. Try the program that matches the room before you assume the device needs service. Turning the volume up does not fix a blocked receiver or a weak battery, and it can make feedback worse. If one program is much weaker than another, note the difference and take it to your fitting appointment.</p>

<h2>10. Delaying repair until the device fails completely</h2>
<p>Small fixes are cheaper than a dead device, and a battery that drains fast can be a sign of a failing component rather than a new battery. Get an evaluation when a simple check does not solve the problem. Ask whether the repair is worth the cost before you approve it, and compare that number with the cost of a new entry-level device. Keep the old battery and note the programs and settings you were using.</p>

<h2>What the repair or replacement costs</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Disposable battery, each</td><td>$1-$3</td></tr>
<tr><td>Rechargeable battery</td><td>$30-$80</td></tr>
<tr><td>Cleaning tool or wax filter</td><td>$2-$10</td></tr>
<tr><td>Dome or tip set</td><td>$5-$20</td></tr>
<tr><td>Professional cleaning and check</td><td>$25-$60</td></tr>
<tr><td>Receiver or tube replacement</td><td>$40-$120</td></tr>
<tr><td>Repair or adjustment visit</td><td>$75-$300</td></tr>
<tr><td>Mold or earmold replacement</td><td>$150-$400</td></tr>
<tr><td>Hearing evaluation and fitting</td><td>$50-$150</td></tr>
<tr><td>New hearing aid, pair</td><td>$1,000-$3,000+</td></tr>
</tbody>
</table>
<p>Prices assume a retail or insurance-supported device and a routine visit. A repair that opens the housing usually costs more than a new entry-level device, so ask for the number before you approve the work.</p>

""",
    "before": "If hearing dropped suddenly in one ear, or you have pain, drainage, or dizziness, seek medical care the same day. Do not open the housing, and do not keep using a device that cracked or stopped charging.",
    "faqs": [
        ("What is the most common hearing aid mistake?", "Ignoring wax buildup and skipping cleaning. Those two account for most muffled-sound complaints, and both are checkable at home with the right tool."),
        ("Can these tips prevent device damage?", "They reduce the most common causes, especially moisture and wax. They do not replace a professional cleaning, a fitting, or service for a fault inside the housing."),
        ("Should I repair it myself?", "Only what the maker documents, like a battery, dome, or filter. Work inside the housing, a mold, or the wiring needs a hearing professional."),
        ("When is replacement better than repair?", "When the repair cost approaches the cost of a new device, or when the device has failed repeatedly. Ask for the repair quote before you decide."),
    ],
    "cta_title": "Try the simple fixes first",
    "cta_text": "Work through wax, batteries, moisture, fit, and pairing in order, and write down what changed. Bring the notes to your next appointment so the check takes less time.",
    "related": [
        ("How to Repair a Hearing Aid: A Complete Guide", "page124_hearing-hearing-repair.html"),
        ("Hearing Aid Checklist: What to Check Before You Start", "page132_hearing-hearing-repair-checklist.html"),
        ("Hearing Aid Repair Guide: From Symptom to Tested Fix", "page136_hearing-hearing-repair-guide.html"),
        ("Hearing Aid Repair Cost 2026: What to Expect", "page138_hearing-hearing-repair-cost.html"),
        ("Hearing Aid Repair Services: Choosing a Shop or Mail-In", "page140_hearing-hearing-repair-services.html"),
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
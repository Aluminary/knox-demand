"""Batch 51: finish three thin cost/tips pages with real job detail and cost tables."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page256_toilet-toilet-repair-cost.html",
    "url": "page256_toilet-toilet-repair-cost.html",
    "title": "Toilet Repair Cost in 2026: What Each Job Actually Runs",
    "desc": "What toilet repair costs in 2026: flappers, fill valves, wax rings, base leaks, replacement, and after-hours calls, plus the work that pushes a job past $800.",
    "h1": "How Much Does Toilet Repair Cost in 2026?",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "A plumber checking a toilet base for a leak around the wax ring",
    "answer": "Toilet repair usually runs $100–400 for parts and simple fixes. Base leaks and wax ring work run $200–800, and full replacement runs $300–1,500+. Access and water damage are what move a quote past the top of those ranges.",
    "body": """
<h2>Start with the symptom, because the price follows the diagnosis</h2>
<p>A toilet that runs, a toilet that clogs, a toilet that leaks at the base, and a toilet that will not fill are four different jobs. They share a fixture, not a price. Running is usually the cheapest repair because the part is small and the work is a swap. A base leak is the opposite: the wax ring costs little, but pulling the toilet, cleaning the flange, checking the floor, and leak testing is labor, and the floor may not be sound.</p>
<p>Weak flush sits in between. It can be a rim jet that is clogged, a partial drain clog, a fill valve that does not refill fast enough, or a tank that is simply low on water. Each has a different fix, and a plumber who treats all four as one "toilet job" may charge for the wrong one.</p>

<h2>Typical toilet repair costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th></tr></thead>
<tbody>
<tr><td>Flapper or chain adjustment</td><td>$50–250</td></tr>
<tr><td>Fill valve replacement</td><td>$100–350</td></tr>
<tr><td>Flapper and fill valve together</td><td>$120–400</td></tr>
<tr><td>Tank-to-bowl gasket or hardware</td><td>$150–500</td></tr>
<tr><td>Base leak or wax ring replacement</td><td>$200–800</td></tr>
<tr><td>Snaking a repeated clog</td><td>$150–400</td></tr>
<tr><td>Cracked bowl or tank replacement</td><td>$300–1,500+</td></tr>
<tr><td>Toilet replacement, supply and haul-away included</td><td>$300–1,500+</td></tr>
<tr><td>Water damage repair under the floor</td><td>$300–1,500+</td></tr>
<tr><td>Emergency or after-hours call</td><td>Adds $200–500+</td></tr>
</tbody>
</table>

<h2>What moves the price</h2>
<p><b>Access.</b> A toilet in a tight bathroom, on tile, or behind a shower can take more labor than the same job in an open hallway. <b>Type.</b> One-piece, two-piece, smart, and designer toilets differ in parts and in how much water they hold. A smart toilet may need a specific valve or board, and that part can cost more than the toilet. <b>Damage.</b> A cracked bowl means replacement. A soft floor or stained subfloor means the wax ring job turns into a floor job. <b>Removal and disposal.</b> Most quotes include hauling the old toilet, but not always; ask. <b>Age and rough-in.</b> An older house may have a flange that is not level or a closet flange that needs repair, which changes the scope.</p>

<h2>The wax ring job, without the sales talk</h2>
<p>The wax ring seals the toilet to the closet flange. The part is often under $30. The price is in the work: shut off the water, empty the tank, disconnect the supply, remove the nuts, lift the toilet, scrape the old ring, inspect the flange and the floor, set a new ring, and leak test. If the flange is broken or the floor is soft, the quote grows. If the toilet has to be repositioned or the floor patched, it grows again. This is why two quotes for the same words can differ by $400.</p>

<h2>Repair or replace, using numbers</h2>
<p>Compare the repair to half the cost of a new toilet, not to the full price. A $180 wax ring repair on a $450 toilet is easy to justify. A $700 repair on a $300 builder-grade toilet is not, especially if the tank is already leaking or the bowl is cracked. Age matters but is not the whole story: a well-maintained 15-year-old toilet with a working fill valve is often worth saving, while a 6-year-old toilet with a cracked base is not. Check the warranty; some parts carry a limited warranty even when the toilet does not.</p>

<h2>Getting a quote that holds up</h2>
<p>Ask for an itemized quote: diagnosis, parts, labor, removal and disposal, and tax. Ask whether the wax ring, the supply line, and the closet flange are included. Ask for part numbers before the work starts, and ask whether they will test the repair with water running and the toilet flushed. For anything over $400, get a second quote. A quote that is dramatically lower usually has a narrower scope, a cheaper part, or no leak test.</p>

<h2>What you can do yourself, and where that stops</h2>
<p>You can replace a flapper, adjust a chain, and often swap a fill valve if you shut off the angle stops, flush to empty the tank, and bucket the remaining water. You can also replace a supply line. Do not pull a toilet to replace the wax ring unless you have clamped it, cleaned the flange, and know what you are looking at. If the floor is soft, the flange is cracked, or water is coming through the ceiling below, stop. Those are plumber jobs, and a bad attempt can turn a $400 repair into a $2,000 one.</p>

<h2>When to stop and call someone</h2>
<p>Stop if the bowl is cracked, the base moves when you press it, the floor is soft or springy, water appears on the ceiling below, or the leak returns after one wax ring replacement. Also stop if the repair requires moving the main supply line or the drain. Those are not DIY projects, and a quick quote is cheaper than a remortgage.</p>
""",
    "faqs": [
        ("What is the average toilet repair cost?", "Most simple repairs run $100–400. Base leaks and wax ring work run $200–800, and full replacement runs $300–1,500+. Water damage repair is a separate line item."),
        ("Why is a wax ring replacement so expensive?", "The part is cheap, but the work is not: pulling the toilet, cleaning the flange, checking the floor and closet flange, setting a new ring, and leak testing. Access and floor damage drive the price."),
        ("Is it worth repairing a 15-year-old toilet?", "Often yes if the repair is under half the cost of a new toilet and the toilet is not cracked or leaking at the base. A running toilet or a fill valve is usually worth fixing; repeated base leaks usually are not."),
        ("What should I ask before approving a toilet repair?", "Ask for an itemized quote, whether removal, disposal, the wax ring, and the supply line are included, the part numbers, and a leak test before they leave."),
    ],
    "before": "Shut off the water at the angle stops under the toilet and flush to empty the tank before you work on it. If the base is leaking, put a bucket and towels under the bowl and do not use the toilet until it is dry. If the floor is soft or the leak is coming through the ceiling below, stop and call a plumber.",
    "cta_title": "Get the diagnosis first",
    "cta_text": "Ask for the part numbers, the itemized price, and a leak test before you approve the work. A written diagnosis is the difference between a $150 fix and a $900 surprise.",
    "related": [
        ("How to Fix a Toilet in 30 Minutes: A Quick DIY Triage", "page07-toilet.html"),
        ("Toilet Repair: Fix a Running Tank, Weak Flush, and Base Leak", "page260_toilet-toilet-repairs-near-me.html"),
        ("Toilet Repair Tips: Habits That Prevent Water Waste", "page246_toilet-toilet-repair-tips.html"),
        ("Toilet Checklist: What to Inspect Before You Start", "page250_toilet-toilet-repair-checklist.html"),
        ("Toilet Repair Guide: Diagnose Before You Shop", "page254_toilet-toilet-repair-guide.html"),
    ],
})

PAGES.append({
    "file": "page236_sink-sink-repair-cost.html",
    "url": "page236_sink-sink-repair-cost.html",
    "title": "Sink Repair Cost in 2026: Faucets, Drains, and Hidden Leaks",
    "desc": "Sink repair prices in 2026: faucet parts, drain clogs, P-trap work, supply lines, and replacement, plus access and water damage that pushes a quote past $600.",
    "h1": "How Much Does Sink Repair Cost in 2026?",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "A kitchen sink with the cabinet door open to show the drain and supply lines",
    "answer": "Sink repair usually runs $150–600. A faucet part is inexpensive, but drain work, hidden leaks, and full faucet or sink replacement push toward or above $600. Access, water damage, and whether the sink sits under a cabinet or in a slab are the main cost drivers.",
    "body": """
<h2>Start with where the water is</h2>
<p>A drip under the faucet, a drain that backs up, a leak at the base of the sink, and a supply line that weeps are four different jobs. The first is usually a cartridge or a washer. The second is a clog in the drain, or a vent problem that makes the drain slow. The third is often the P-trap, the drain tailpiece, or the sink flange. The fourth is a supply line, a shutoff valve, or a connection at the wall. Find the leak before you buy a faucet.</p>

<h2>Typical sink repair costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th></tr></thead>
<tbody>
<tr><td>Faucet cartridge or washer repair</td><td>$100–350</td></tr>
<tr><td>Faucet replacement, supply and install included</td><td>$200–800+</td></tr>
<tr><td>Drain clog clearing with an auger or snake</td><td>$150–400</td></tr>
<tr><td>P-trap or drain pipe repair</td><td>$150–450</td></tr>
<tr><td>Supply line or shutoff valve repair</td><td>$150–400</td></tr>
<tr><td>Leak under the sink with water damage</td><td>$400–2,000+</td></tr>
<tr><td>Full sink and faucet replacement</td><td>$400–1,500+</td></tr>
<tr><td>Garbage disposal replacement</td><td>$200–600</td></tr>
<tr><td>Countertop seam or chip repair</td><td>$150–600</td></tr>
<tr><td>Sink replacement with countertop included</td><td>$500–2,500+</td></tr>
<tr><td>Emergency or after-hours call</td><td>Adds $200–500+</td></tr>
</tbody>
</table>

<h2>What moves the price</h2>
<p><b>Access.</b> A sink under a full cabinet, behind a range, or on a pedestal takes more time than a sink with open space below. <b>Type.</b> Undermount and farmhouse faucets, and sinks with a divided sink or a stone counter, cost more than a basic top-mount set. <b>Damage.</b> A soft cabinet floor, a stained wall, or a swollen counter means the faucet or drain work turns into a water damage job. <b>Age and parts.</b> A cartridge that is no longer made can turn a $40 repair into a $300 faucet. <b>Pipe material.</b> Cast iron drains and old galvanized supply lines are harder to work on than PVC or copper.</p>

<h2>Faucet work versus drain work</h2>
<p>Faucet work is mostly parts and access. A cartridge is a few dollars to a few hundred, and the labor is shutting off the supply, disconnecting the lines, and swapping the part. It gets expensive when the body is corroded, the faucet is set into a stone counter, or the shutoff valves are stuck. Drain work is the pipe and the clog. A snaking job is cheap; a broken trap, a cracked tailpiece, or a leak at the flange is more. A leak under the sink is the expensive case because water finds the cabinet floor, the wall, and the subfloor, and those are not plumbing parts.</p>

<h2>Repair or replace, using numbers</h2>
<p>Compare the repair to half the cost of a new faucet or sink, not to the full price. A $150 cartridge on a $300 faucet is easy. A $600 repair on a $250 builder-grade faucet is not, especially if the body is pitted or the part is on back order. If the sink itself is fine and only the drain leaks, repair the drain and keep the sink. If the countertop is failing or the faucet is more than 15 years old and the body is corroded, replace the assembly. Check the warranty on the faucet; some parts carry coverage even when the fixture does not.</p>

<h2>Getting a quote that holds up</h2>
<p>Ask for an itemized quote with the parts, labor, and any water damage work listed separately. Ask whether the shutoff valves, the supply lines, and the disposal are included. Ask them to check the cabinet floor and the wall for soft spots before they give a final number. For anything over $400, get a second quote. A price that is much lower usually has a narrower scope or no water damage check.</p>

<h2>What you can do yourself, and where that stops</h2>
<p>You can replace a supply line, a P-trap, and often a faucet if you shut off the supply valves, open the faucet to release pressure, and work with a bucket and towels. Do not open a wall or a cabinet floor that is soft, and do not force a stuck shutoff. If water is inside the wall, the cabinet floor is rotten, or you cannot shut off the supply, stop and call a plumber. A leak that only appears under pressure usually means the fitting is not seated, which is a sign to inspect the whole run.</p>

<h2>When to stop and call someone</h2>
<p>Stop if water is inside the wall, the cabinet floor or counter is soft, the leak returns after a repair, or the job requires removing the countertop or opening a wall. Also stop if the leak is coming from the main supply line rather than a fixture. Those are not faucet jobs, and a quick quote is cheaper than a remortgage.</p>
""",
    "faqs": [
        ("What is the average sink repair cost?", "Most sink repairs run $150–600. Faucet replacement runs $200–800+, and a leak with water damage runs $400–2,000+."),
        ("Why did my sink repair cost more than the part?", "Access and water damage. The faucet may be inexpensive, but the shutoff, drain, or cabinet floor may need work, and those are often the bigger line items."),
        ("Should I repair or replace a leaking faucet?", "Repair the cartridge or valve if the body is sound and the part is available. Replace if the body is corroded, the part is unavailable, or the faucet is more than 15 years old."),
        ("What should I ask before approving a sink repair?", "Ask for an itemized quote, the part numbers, whether shutoffs and disposal are included, and whether they will check the cabinet floor and wall for damage."),
    ],
    "before": "Shut off the supply valves under the sink and open the faucet to release pressure. Put a bucket and towels under the cabinet and check the floor and the wall for soft spots. If you cannot shut off the water, stop and call a plumber before using the sink.",
    "cta_title": "Price the job, not the part",
    "cta_text": "Ask for an itemized quote with the parts, labor, and any water damage work listed separately. That is the only way to compare two quotes honestly.",
    "related": [
        ("How to Fix a Sink: Drains, P-Traps, Leaks, and Clogs", "page228_sink-sink-repairs.html"),
        ("Sink Repair Checklist: What to Inspect First", "page230_sink-sink-repair-checklist.html"),
        ("How to Fix a Bathroom Sink Leak (Step-by-Step)", "page17-bathroom-sink.html"),
        ("How to Repair a Sink Faucet: Complete Guide", "page222_sink-sink-repair.html"),
        ("Plumbing Services: What to Expect and How to Choose", "page59_service-plumbing-services.html"),
    ],
})

PAGES.append({
    "file": "page126_deck-deck-repair-tips.html",
    "url": "page126_deck-deck-repair-tips.html",
    "title": "Deck Repair Tips: 10 Mistakes That Cost More Than the Fix",
    "desc": "Ten deck repair mistakes that turn small fixes into big bills, with the checks that prevent each one, what later damage costs, and when to stop and call a pro.",
    "h1": "Deck Repair Tips: 10 Mistakes Homeowners Make",
    "crumb": "Exterior",
    "img": "img-wooden-deck.jpg",
    "alt": "A wooden deck board being probed for rot with a screwdriver",
    "answer": "Most deck repairs fail for the same reason: the visible board is replaced and the reason it failed is left in place. These ten mistakes turn a small fix into a bigger one, and the checks that prevent each one are quick.",
    "body": """
<h2>1. Ignoring soft wood</h2>
<p>Soft, spongy boards signal rot, and rot rarely stops where the board ends. Probe the board with a screwdriver, then check the rim, the joist above it, and the post or ledger behind it. Replace the board only after the member behind it is sound. If the rim or a joist is soft, the deck has a structural problem, not a cosmetic one.</p>

<h2>2. Skipping the fastener check</h2>
<p>Loose or missing fasteners cause squeaks and boards that shift. Before you add a new board, walk the existing run and check every fastener. A board that pulls through a stripped hole will do the same to the new board. Replace the screw, plug the hole, and check the blocking behind it.</p>

<h2>3. Overtightening screws</h2>
<p>Over-torquing splits boards, strips screws, and crushes shims. Snug is enough. Use a clutch setting, pilot holes in hard wood, and a washer under the head. If a screw will not seat, the hole is stripped or the board is moving; fix that before adding another fastener.</p>

<h2>4. Ignoring flashing</h2>
<p>Failed flashing at the ledger lets water into the house. The board may look fine while the wall behind it is wet. Check the top of the deck, the ledger line, and any uphill flashing. Fix the flashing before the board. A deck repair that ignores flashing usually repeats itself in a season.</p>

<h2>5. Leaving a wobbly railing</h2>
<p>Railings are a safety item, not a cosmetic one. Pull hard at the top and at the side. If the post or the ledger moves, the fix is blocking or fasteners, not a new cap. If the post moves at the base, the footing or the post is the problem. Call a pro if the movement is at the post base.</p>

<h2>6. Using the wrong fasteners</h2>
<p>Exterior work needs corrosion-resistant fasteners, usually hot-dip galvanized or stainless. Plain steel and some electro-galvanized screws rust and stain the wood. Use fasteners rated for exterior and pressure-treated wood, and keep dissimilar metals separated. Check the label on the package, not the color of the screw.</p>

<h2>7. Not checking posts and footings</h2>
<p>Rotten posts and moved footings are structural, not a board swap. Look at the post base, the concrete footing, and the joint between post and beam. Frost movement and poor drainage show up as a post that leans or a footing that has cracked. Replace the post and the footing if either is compromised.</p>

<h2>8. Sealing too early</h2>
<p>Wait until the wood is dry and the repair is done before you seal. Sealing over moisture traps water and speeds decay. New pressure-treated wood needs time to dry, and a repaired deck needs the new wood to dry too. Clean the surface, let it dry, and seal only when a water bead does not soak in.</p>

<h2>9. Ignoring stair stringers</h2>
<p>Wobbly or rotted stringers are a fall risk, and they are easy to miss because the treads look fine. Check the stringers, notches, and the connections to the landing. Replace a rotted stringer with a proper cut, and check the tread and riser spacing. Do not nail a new tread over a bad stringer.</p>

<h2>10. Not testing after repair</h2>
<p>Load the railings, walk the deck, and look for movement, water pooling, and loose fasteners. Re-check after the first rain, because a joint that looked tight can open once it settles. If a repair moves or leaks, the cause was missed, and the next step is to find it before the deck sees another season.</p>

<h2>A 20-minute inspection that catches most of these</h2>
<p>Probe every board you plan to touch, check every fastener, look at the ledger flashing, pull on the railing, inspect the posts and footings, and look at the stair stringers. Photograph what you find. A short list of soft spots and moving parts is easier to price than a guess, and it tells you whether the job is a board replacement or a structural repair.</p>

<h2>What each mistake costs later</h2>
<table>
<thead><tr><th>Mistake</th><th>What it can cost later</th></tr></thead>
<tbody>
<tr><td>Ignoring soft wood</td><td>$200–900 for board, rim, and joist work</td></tr>
<tr><td>Skipping the fastener check</td><td>$150–600 for new boards and fasteners, plus joist repair</td></tr>
<tr><td>Overtightening screws</td><td>$100–400 for splits, stripped holes, and board replacement</td></tr>
<tr><td>Ignoring flashing</td><td>$400–2,000 for interior water damage and framing</td></tr>
<tr><td>Leaving a wobbly railing</td><td>$250–1,000 for post, blocking, and code work</td></tr>
<tr><td>Using the wrong fasteners</td><td>$150–600 for rust removal, re-fastening, and board replacement</td></tr>
<tr><td>Not checking posts and footings</td><td>$500–3,000 for post, footing, and structural repair</td></tr>
<tr><td>Sealing too early</td><td>$200–700 for peeling, trapped moisture, and refinishing</td></tr>
<tr><td>Ignoring stair stringers</td><td>$400–1,500 for stringer and stair repair</td></tr>
<tr><td>Not testing after repair</td><td>$200–1,200 for fall repair, rework, and liability</td></tr>
</tbody>
</table>

<h2>When to stop and call someone</h2>
<p>Stop if the posts or footings are compromised, the railing moves at the post base, more than 30 percent of the boards are soft, water has damaged the interior, the stairs have notched stringers, or the deck is attached with failed flashing. Those are structural or safety issues. A quick assessment is cheaper than a fall, and it tells you whether to repair the deck or replace the section.</p>
""",
    "faqs": [
        ("What is the most common deck repair mistake?", "Replacing a soft board without finding why it failed, usually rot at the rim, joist, or post."),
        ("Can I fix a wobbly railing myself?", "Sometimes, if the post and blocking are sound. If the post moves at the base or the ledger is loose, the fix is structural and should be assessed by a pro."),
        ("How long can I leave a small deck repair?", "Small hardware and board fixes can wait for a dry season, but rot and loose railings should not wait for a storm. Fix them before the next freeze or heavy rain."),
        ("What fasteners should I use on a deck?", "Hot-dip galvanized or stainless steel rated for exterior and pressure-treated wood. Avoid plain steel and electro-galvanized screws, and keep dissimilar metals separated."),
    ],
    "before": "Clear the deck, take photos, and probe every board you plan to touch. Keep children and pets off the deck while you work. If you are cutting into the house or the deck is attached with flashing, stop and get it inspected.",
    "cta_title": "Fix the cause, not just the board",
    "cta_text": "If a repair needs a saw and a pry bar, check the framing before you buy lumber. A small fix done right is cheaper than a second repair in two years.",
    "related": [
        ("Deck Repair Guide: Inspect, Plan, Fix It", "page134_deck-deck-repair-guide.html"),
        ("How to Repair a Deck: Boards, Joists, and Loose Rails", "page128_deck-deck-repairs.html"),
        ("Deck Checklist: Inspect Before You Start", "page130_deck-deck-repair-checklist.html"),
        ("Deck Repair Costs in 2026: Boards, Posts, and Railings", "page136_deck-deck-repair-cost.html"),
        ("How to Repair a Deck: Complete Guide", "page122_deck-deck-repair.html"),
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

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words} ext_links={low.count('href=\"http')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
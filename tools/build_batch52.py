"""Batch 52: finish three thin pages with real job detail and check tables."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page226_sink-sink-repair-tips.html",
    "url": "page226_sink-sink-repair-tips.html",
    "title": "Sink Repair Tips: 10 Kitchen Habits That Cost You More",
    "desc": "Ten sink repair mistakes that turn small fixes into big bills, with the checks that prevent each one and what a missed drip or wrong part can cost later.",
    "h1": "Sink Repair Tips: 10 Mistakes Homeowners Make",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "A kitchen sink with the cabinet door open to show the drain and supply lines",
    "answer": "Most sink failures come from habits rather than bad parts. A drip left alone, a part guessed instead of matched, a shutoff skipped, and a connection over-tightened each turn a small fix into a bigger one. These ten habits are worth checking before your next sink job.",
    "body": """
<h2>1. Ignoring a slow drip under the sink</h2>
<p>A drip that fills a teaspoon every few minutes still adds up to a gallon or two a day, and it finds the cabinet floor first. Dry the area, then check the supply lines, the P-trap, and the drain tailpiece with a dry paper towel. If the towel darkens, you have found the leak. Fix it before the cabinet swells. Swollen particleboard does not dry out; it holds moisture and makes the next repair bigger.</p>

<h2>2. Guessing the faucet part</h2>
<p>Cartridges, valves, and aerators are not universal. A cartridge from one brand can fit another for a while and then fail. Before you buy, pull the old part, or look up the model number on the faucet body or the cartridge itself. If you have no number, take the old part to the store. Bring it, not a description.</p>

<h2>3. Skipping the shutoff</h2>
<p>Open the faucet and the water keeps coming. The supply valves under the sink are usually two small oval handles or lever handles. Turn them clockwise, then open the faucet to release pressure. If a valve will not turn or the handle snaps, stop. That valve is the leak now, and it needs a plumber.</p>

<h2>4. Overtightening the connections</h2>
<p>Plastic threads crack and metal threads strip when you keep turning after the part seats. Snug plus a quarter turn is usually the ceiling for a supply nut. Hold the fitting with a cloth while you wrench the other side. If a nut will not tighten without moving the pipe, the problem is the pipe, not the nut.</p>

<h2>5. Ignoring the P-trap</h2>
<p>The P-trap holds the water that keeps sewer gas out. It also collects hair, soap scum, and debris. Clean it every few months rather than waiting for a slow drain. Put a bucket under it, unscrew the slip nuts, and empty it. If the trap is cracked or a slip nut is stripped, replace the trap instead of cleaning it forever.</p>

<h2>6. Forgetting the supply lines</h2>
<p>Braided stainless lines look fine until they do not. Check the full length for bulges, cracks, and wet spots, and check the connections where they meet the valve and the faucet. A line under pressure for years can fail at a fitting you did not inspect. Replace a suspect line before it bursts, especially before a trip.</p>

<h2>7. Using the wrong sealant</h2>
<p>Pipe dope and thread sealant are not the same product, and neither is a kitchen caulk. Use the sealant the fitting manufacturer specifies. On plastic, follow the brand's rule for primer and solvent. On threaded metal, a small amount of sealant is enough; a thick layer can clog the threads. Wipe away excess before it hardens.</p>

<h2>8. Replacing the whole faucet too soon</h2>
<p>If the body is solid and the leak is at the cartridge, aerator, or supply connection, fix those first. Replace the aerator for low flow, the cartridge for a drip, and the supply lines for weeping. Save the full replacement for a corroded body, a bent spout, or a part that is no longer made. A new faucet in an old house is a bigger project than it looks.</p>

<h2>9. Ignoring water pressure</h2>
<p>High pressure shortens the life of hoses, fittings, and toilets. If the shower is strong and every tap in the house surges, pressure may be higher than it should be. A pressure gauge on an outdoor spigot tells you the number. If it is consistently high, a pressure-reducing valve is a plumbing job, not a part you bolt on at home.</p>

<h2>10. Not testing after reassembly</h2>
<p>Run hot and cold water at the fixture, then check every connection with a dry paper towel. Let it run for a few minutes, because some leaks show only under flow. Dry the cabinet floor before you close the door so you can see the next drip. A one-minute test catches most of the mistakes that would otherwise appear two weeks later.</p>

<h2>Check before you buy anything</h2>
<table>
<thead><tr><th>What you are fixing</th><th>Check first</th><th>When to stop</th></tr></thead>
<tbody>
<tr><td>Drip at the faucet</td><td>Cartridge, aerator, and supply connections</td><td>The body is corroded or the part is not made</td></tr>
<tr><td>Drain that runs slow</td><td>P-trap, tailpiece, and the line below the sink</td><td>The clog is below the wall or the line is cracked</td></tr>
<tr><td>Leak under the cabinet</td><td>Floor, wall, and every fitting with a dry towel</td><td>Water is inside the wall or the cabinet floor is soft</td></tr>
<tr><td>Running toilet</td><td>Flapper, fill valve, and the water level</td><td>The base leaks or the floor is soft</td></tr>
<tr><td>Weak shower or low flow</td><td>Aerator, cartridge, and house pressure</td><td>Pressure is high and the problem is everywhere</td></tr>
<tr><td>Sagging or cracked sink</td><td>Countertop seams and the mounting clips</td><td>The counter is failing or the clips are gone</td></tr>
<tr><td>Supply line leak</td><td>The line and both connections, with a dry towel</td><td>The valve or the pipe is the source</td></tr>
<tr><td>Slow drain with a smell</td><td>The trap and vent areas, and the fixtures above</td><td>Gurgling returns after cleaning the trap</td></tr>
<tr><td>Leak that returns after a repair</td><td>The original spot and the next joint upstream</td><td>The leak returns twice; stop guessing and get it seen</td></tr>
</tbody>
</table>

<h2>When to stop and call someone</h2>
<p>Stop if water is inside the wall, the cabinet floor or counter is soft, the leak returns after a repair, or the job needs the countertop, a wall, or the main supply line. Also stop if you cannot shut off the water. Those are not faucet jobs, and a quick quote is cheaper than a remortgage.</p>
""",
    "faqs": [
        ("What is the most common sink repair mistake?", "Ignoring a slow drip until the cabinet floor or the drain fitting is damaged. Small leaks are cheap to fix and expensive to leave."),
        ("Should I replace the faucet or repair it?", "Repair the cartridge, aerator, or supply lines if the body is sound. Replace the faucet if the body is corroded, the spout is bent, or the part is no longer made."),
        ("How do I avoid buying the wrong part?", "Match the old part or the model number before you order. Take the cartridge to the store if you do not have the number, and check the date code on the old part."),
        ("What should I check before I shut off the water?", "Locate the main shutoff and the fixture shutoffs, note how each one turns, and photograph the area before you dismantle anything."),
    ],
    "before": "Shut off the supply valves under the sink and open the faucet to release pressure. Put a bucket and towels under the cabinet and check the floor and the wall for soft spots. If you cannot shut off the water, stop and call a plumber before using the sink.",
    "cta_title": "Fix the cause, not just the drip",
    "cta_text": "Match the part, shut the water, and test every connection before you close the cabinet. A sink repair that holds is worth more than the cheapest one in the catalog.",
    "related": [
        ("Sink Repair Cost in 2026: Faucets, Drains, and Hidden Leaks", "page236_sink-sink-repair-cost.html"),
        ("How to Repair a Sink Faucet: Complete Guide", "page222_sink-sink-repair.html"),
        ("How to Fix a Sink: Drains, P-Traps, Leaks, and Clogs", "page228_sink-sink-repairs.html"),
        ("Sink Repair Checklist: What to Inspect First", "page230_sink-sink-repair-checklist.html"),
        ("How to Fix a Bathroom Sink Leak (Step-by-Step)", "page17-bathroom-sink.html"),
    ],
})

PAGES.append({
    "file": "page110_plumbing-repair-plumbing-repair-checklist.html",
    "url": "page110_plumbing-repair-plumbing-repair-checklist.html",
    "title": "Plumbing Repair Checklist: 12 Things to Inspect First",
    "desc": "A plumbing repair checklist to run before any job: main and fixture shutoffs, supply lines, drains, water heater, toilets, vents, and what to fix or call.",
    "h1": "Plumbing Repair Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "A plumber checking supply lines under a kitchen sink",
    "answer": "Run this walk-through before any plumbing repair. Find the shutoffs, look at the supply lines and under-sink areas, test the drains, check the water heater and appliances, and note toilet and vent problems. Most of it takes twenty minutes and saves a second trip.",
    "body": """
<h2>Before you start: find the shutoffs</h2>
<p>The first item is not a pipe. It is the ability to stop the water. Walk to the main shutoff and turn it, then check a tap. If it does not stop, the shutoff is stuck or the wrong valve, and you need to know that before a repair starts, not in the middle of it. Note where the fixture shutoffs are under each sink and behind each appliance. Photograph the area and the valve positions so you can put everything back the way you found it.</p>

<h2>Supply lines and fixtures</h2>
<ul>
<li>Check flexible hoses for bulging, corrosion, or kinks. A bulge is a weak point, not a style.</li>
<li>Look for moisture, staining, or paint bubbling under sinks. Paint that blisters often marks a leak that has been quiet for a while.</li>
<li>Test faucet shutoffs and note if they stick or take force. A stuck shutoff is a problem when you need it most.</li>
<li>Check supply line connections for dampness with a dry paper towel, not a guess by eye.</li>
<li>Look at the faucet base and the sink rim for gaps or movement. A loose base can hide a failed gasket.</li>
</ul>

<h2>Drains and waste</h2>
<ul>
<li>Run water in each fixture and watch how fast it drains. A slow drain is a clog, a vent problem, or a slope problem.</li>
<li>Check for gurgling, smells, or slow drains in more than one fixture. Two slow fixtures can point at a shared vent or a main line.</li>
<li>Inspect visible trap and drain connections for leaks, especially the slip nuts and the tailpiece.</li>
<li>Clean a trap that is easy to reach, but do not keep replacing a trap that clogs again in a week.</li>
</ul>

<h2>Water heater and appliances</h2>
<ul>
<li>Check the heater for moisture, corrosion, and error status. Water around the base or the fittings is a call, not a cleaning job.</li>
<li>Look at the inlet and outlet connections and the T&amp;P area. The T&amp;P valve is a safety device; do not cap or plug it.</li>
<li>Check washing machine and dishwasher supply lines, including the hoses behind the units where you cannot see them from the front.</li>
<li>Note the age of the heater and the model number. A heater near the end of its life is a planning item, not an emergency, unless it is leaking.</li>
</ul>

<h2>Toilets and vents</h2>
<ul>
<li>Check the base, tank, and supply for leaks, and press gently on the base to see if it moves.</li>
<li>Note running, weak flush, or a wobbling toilet. Each points to a different part: flapper, fill valve, or bolts.</li>
<li>Look for ventilation issues that cause odors or slow drains. A blocked vent can make every drain in the house run slow.</li>
<li>Check that the toilet is seated and the bolts are snug, but do not over-tighten a cracked base.</li>
</ul>

<h2>What to do with what you find</h2>
<table>
<thead><tr><th>What you find</th><th>What it often means</th><th>Do this or call</th></tr></thead>
<tbody>
<tr><td>Dampness under a sink</td><td>A supply, drain, or trap connection</td><td>Dry it, find the source, fix the fitting</td></tr>
<tr><td>Stained or bubbling paint</td><td>A slow leak that has been running</td><td>Find the source before repainting</td></tr>
<tr><td>Slow drain in one fixture</td><td>Hair, grease, or a partial clog</td><td>Clean the trap, then snake if it returns</td></tr>
<tr><td>Slow drains in several fixtures</td><td>A vent or main line issue</td><td>Call a plumber for the line or vent</td></tr>
<tr><td>Bulging supply hose</td><td>The hose is at the end of its life</td><td>Replace the hose before it fails</td></tr>
<tr><td>Water at the heater base</td><td>A tank or fitting leak</td><td>Turn off power and water, call a plumber</td></tr>
<tr><td>Running toilet</td><td>A flapper or fill valve problem</td><td>Replace the flapper or valve first</td></tr>
<tr><td>Base that moves when pressed</td><td>A loose or failing toilet seal</td><td>Stop using it and get it checked</td></tr>
<tr><td>Gurgling after draining</td><td>A vent or trap seal problem</td><td>Check the vent; call if it returns</td></tr>
<tr><td>Stuck shutoff valve</td><td>Seized or corroded valve</td><td>Stop and call a plumber</td></tr>
<tr><td>Water inside the wall</td><td>A supply or drain leak in the wall</td><td>Shut off the main and call</td></tr>
<tr><td>Old heater with a leaking T&amp;P</td><td>A failed safety valve or tank</td><td>Replace the valve or the heater, pro only</td></tr>
</tbody>
</table>

<h2>When to stop and call someone</h2>
<p>Stop the checklist and call if you find water inside a wall, sewage, gas, or a soft cabinet floor. Do not force a stuck shutoff, do not cap a T&amp;P valve, and do not open a line you cannot identify. A professional assessment is cheaper than a burst line or a damaged subfloor, and it tells you what is actually wrong instead of what you think you see.</p>
""",
    "faqs": [
        ("What should I check first on a plumbing repair?", "The main shutoff and the fixture shutoffs, then the supply lines and the connections under the sink. You cannot fix what you cannot stop."),
        ("How often should I run this plumbing checklist?", "Before any repair, and as a walk-through once or twice a year, especially before winter or a trip."),
        ("What if I find a leak during the checklist?", "Shut off the relevant water and dry the area. If it is active, hidden, or coming from a wall or the heater, call a plumber."),
        ("Does this checklist replace a professional inspection?", "No. It is a homeowner walk-through that finds obvious problems. Diagnosis and repair of hidden or structural issues are plumber work."),
    ],
    "before": "Turn off the water at the main before you test any shutoff or open a line. Keep a bucket and towels handy, and do not work under a cabinet that is wet or soft. If you cannot stop the water, stop the checklist.",
    "cta_title": "Inspect first, repair second",
    "cta_text": "Find the shutoffs and the problem areas before you buy parts. A twenty-minute walk-through usually decides whether the job is a cartridge or a call.",
    "related": [
        ("Plumbing Repair Tips: 10 Things Homeowners Get Wrong", "page106_plumbing-repair-plumbing-repair-tips.html"),
        ("How Much Does Plumbing Repair Cost in 2026?", "page116_plumbing-repair-plumbing-repair-cost.html"),
        ("How to Fix a Leaky Faucet in 30 Minutes (No Plumber Needed)", "page03-leaky-faucet.html"),
        ("How to Fix a Bathroom Sink Leak (Step-by-Step)", "page17-bathroom-sink.html"),
        ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html"),
    ],
})

PAGES.append({
    "file": "page501-story-home-fixes-planting.html",
    "url": "page501-story-home-fixes-planting.html",
    "title": "My Home Repair and Planting Journey: Fixes That Worked",
    "desc": "A homeowner's account of fixing leaks and drainage first, then planting a yard that holds up, with the order, the costs, and the mistakes that slowed it down.",
    "h1": "From Leaky Pipes to Lush Lawns: My Home Repair and Planting Journey",
    "crumb": "Stories",
    "img": "img-wooden-deck.jpg",
    "alt": "A maintained outdoor home space with a wooden deck and planting",
    "answer": "I started with a few leaky pipes and a yard that needed real work. Fixing the house first made the yard easier, and planting in stages kept the project from turning into a season of weekend stress.",
    "body": """
<h2>Why it happened</h2>
<p>The leaks were not dramatic at first. A slow drip under a sink, a toilet that ran after a refill, and a downspout that dumped water at the foundation were small enough to keep moving down the list. The yard was the opposite: a strip of dirt, a few shrubs that had been planted too close to the house, and a lawn that browned every August. I wanted a house that felt finished, and I thought a fresh lawn would do it. It did not. The ground was the problem before the plants were.</p>

<h2>What I fixed first</h2>
<p>I started with the water that was already in the house. I replaced the supply line under the kitchen sink, cleaned the P-trap under the bathroom sink, and replaced the flapper on a toilet that ran every few minutes. Then I fixed the downspout so it discharged away from the foundation instead of against it. None of that was expensive. The point was that the house was dry and the yard would have something stable to sit in.</p>

<h2>The planting part, in stages</h2>
<p>The first spring I planted a few shrubs along the front, spaced them properly, and put down mulch after they had settled. The next year I added a bed along the fence and filled it with plants that match the light there instead of the ones I wanted. The lawn stayed a lawn. I did not try to change the whole yard at once, because I learned that a bed planted in the wrong spot just becomes a watering project.</p>

<h2>What I learned the hard way</h2>
<p>Two mistakes cost me time. I planted one shrub too close to the house, and it will need to be moved or cut back as it grows. I also watered every day for the first few weeks, which encouraged shallow roots. Deep, less frequent watering is slower and better. The other lesson was to check the soil before buying more of it. A little compost in the right places did more than a thick layer over the whole bed.</p>

<h2>How I kept it going</h2>
<p>The project works because it is small and repeatable. Ten minutes in the morning, a walk around the yard after rain, and one bed or one repair per season. I keep a short list of what needs doing and do not add to it until the last item is handled. The house needs the same approach: fix the leak, then the next thing, instead of starting with the most visible problem and leaving the drip under the sink.</p>

<h2>The order that made it work</h2>
<table>
<thead><tr><th>Stage</th><th>What I did</th><th>Why it came first</th></tr></thead>
<tbody>
<tr><td>Stop the leaks</td><td>Supply line, P-trap, flapper, downspout</td><td>A dry house is the base for everything else</td></tr>
<tr><td>Fix the grading</td><td>Moved water away from the foundation</td><td>Yards fail where water collects at the house</td></tr>
<tr><td>Test the light and soil</td><td>Watched the bed for a week before planting</td><td>The wrong spot kills more plants than the wrong plant</td></tr>
<tr><td>Plant a few shrubs</td><td>Proper spacing, mulch after settling</td><td>A small bed that succeeds is a better start</td></tr>
<tr><td>Add one more bed</td><td>Same routine, different light</td><td>Repeat what worked instead of guessing again</td></tr>
<tr><td>Adjust watering</td><td>Less often, deeper, after checking the soil</td><td>Shallow daily watering wastes water and roots</td></tr>
<tr><td>Keep the list short</td><td>One job per season until the last is done</td><td>Momentum beats a long list you avoid</td></tr>
<tr><td>Recheck after a season</td><td>Look for movement, rot, and drainage issues</td><td>Fix the cause before adding more plants</td></tr>
</tbody>
</table>

<h2>What I would do differently</h2>
<p>I would spend less time on the lawn and more on the beds, and I would buy the plants after the soil and light are checked, not before. I would also start the leaks earlier. The house work was cheap when it was a drip and expensive when it became a swollen cabinet. The yard work is the same: fix the water, plant in the right place, and let the first season teach you what the second one should look like.</p>
""",
    "faqs": [
        ("How do I start fixing leaks and improving my yard together?", "Fix the leaks and drainage first so the house is stable, then plant in stages. A yard planted over a wet base is a watering project, not a garden."),
        ("What plants are easiest for beginners?", "Plants that match the light and soil at that spot, planted with proper spacing and mulch after they settle. Start with one bed and learn it before expanding."),
        ("How do I keep up maintenance on both the house and the yard?", "Use a short list and work in small, consistent sessions. One leak fixed and one bed improved per season beats a long list that never gets finished."),
        ("Should I fix the house before planting?", "Yes, if the problem is water, drainage, or grading. Fix what affects the base first, then spend the planting money where the ground is working."),
    ],
    "before": "Fix active leaks and drainage before you plant. Keep children and pets away from tools and fresh mulch, and do not plant over a spot where water pools after rain.",
    "cta_title": "Fix the house, then grow the yard",
    "cta_text": "Start with the leaks and the grading, then plant in stages. A stable house and a prepared bed do more than a big weekend of planting.",
    "related": [
        ("How to Fix a Leaky Faucet in 30 Minutes (No Plumber Needed)", "page03-leaky-faucet.html"),
        ("How Much House Can I Afford in Knoxville? (2026 Guide)", "page01-afford.html"),
        ("How to Build a Raised Garden Bed: Soil, Depth, and Layout", "page19-garden-bed.html"),
        ("How to Care for Your Lawn: Watering, Mowing, and Fertilizing", "page11-lawn.html"),
        ("How to Change Your HVAC Air Filter (Step-by-Step)", "page04-hvac-filter.html"),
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
    print(f"{p['file']}: title={len(t)} desc={len(d)}")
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
    assert "<table>" in h and h.count("<tr>") >= 9, p["file"] + " table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"  ok words={words} rows={h.count('<tr>')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
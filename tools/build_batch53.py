"""Batch 53: finish the three thinnest pages (page152, page15, page106)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page152_footwear-footwear-repair-checklist.html",
    "url": "page152_footwear-footwear-repair-checklist.html",
    "title": "Shoe Repair Checklist: 9 Checks to Do Before You Start",
    "desc": "A shoe repair checklist to find the failure, see whether the sole is stitched or glued, clean and dry before gluing, and know when a cobbler is the better call.",
    "h1": "Shoe Repair Checklist: What to Check Before You Start",
    "crumb": "Footwear",
    "img": "img-shoes.jpg",
    "alt": "Inspecting the sole and upper of a shoe before repair",
    "answer": "Walk the shoe from the outside in before you touch it. Find what separated, see how the sole is attached, confirm the materials, and get the area clean and dry. The order matters, because the first two checks decide whether the repair is worth doing at all.",
    "body": """
<h2>Find the failure before you buy anything</h2>
<p>Start with the shoe on and the laces out. Look at the sole edge in good light, then turn it over and check the bottom of the heel and the toe. A separation that starts at a stitch and travels along the sole is a different repair from a crack in the midsole itself. Write down where it begins, how far it runs, and whether the upper has pulled away from the sole. Those three details tell a cobbler more than a long description.</p>
<ul>
<li>Note whether the gap opens along a stitch line or in the middle of the sole.</li>
<li>Check both shoes and both heels. Wear that differs between sides points to how you walk or stand.</li>
<li>Look for cracked rubber, a torn seam, or a loose tap before you assume the problem is the glue.</li>
<li>Press the sole at the break with your thumb. A soft or spongy feel means the midsole is failing.</li>
</ul>

<h2>See how the sole is attached</h2>
<p>The attachment decides the method. A stitched or stitch-down sole has stitches through the upper and the sole, often with a welt. A cemented sole is bonded with adhesive and may also have tacks or staples. A molded shoe has no separate sole to replace at all. Tacks or staples around the perimeter are a strong sign of a stitched or welt construction, and they give a cobbler a route that a simple glue job does not. If the only fastener you can see is adhesive, the shoe is still repairable, but the work is closer to the edge.</p>

<h2>Check the material and the damage</h2>
<p>Leather, synthetic, and knit uppers do not respond to the same repair. Leather takes wax and edge dressing and forgives a good stitch. Synthetic holds adhesive well but can peel at the seam if it was never cleaned. Knit is the hardest to bond and the easiest to ruin, so treat it as a cobbler job unless the failure is a strap. The damage matters just as much as the material. A separation at the flex point of a sneaker is routine. The same separation through the heel counter of a dress shoe is a structural issue, because that area takes the whole weight of the step.</p>

<h2>Prepare the bond line</h2>
<p>Most failed shoe repairs fail in the preparation, not the adhesive. Clean the area with the cleaner the adhesive maker specifies, then let it dry completely. Oil, polish, and residual wax all weaken the bond, and a surface that feels dry can still be damp underneath. Sand or scuff the bonding area lightly so the adhesive has something to hold, then mask the surrounding leather or fabric. Test the fit on a hidden spot first when the shoe allows it.</p>
<ol>
<li>Clean the bonding area and remove oil, dirt, and old polish.</li>
<li>Dry fully, with no moisture at the bond line.</li>
<li>Scuff the surface and mask what should not be touched.</li>
<li>Test the fit on a scrap or hidden area when possible.</li>
<li>Use the adhesive, thread, or needle the material calls for, not a household substitute.</li>
</ol>

<h2>Repair it or take it in</h2>
<p>Small separations on a cemented sneaker, a loose tap, or a seam that opened at the edge can be a fair home repair if you have the right materials and a steady hand. A cracked midsole, a tear through the upper at the toe or heel, or a shoe that will not hold its shape is a stop point. The shoe may look fine and still fail the next time you step on it. That is not a repair, it is a gamble with your feet.</p>

<h2>Test and finish the repair</h2>
<p>Let the adhesive cure for the full time on the label, not the time that feels safe. Then check the repair under load: walk across a hard floor for a few minutes and press the seam with your thumb. A bond that feels solid at rest can still peel under shear. Clean off excess adhesive before it hardens, and finish the edge with the dressing that matches the shoe. If the repair fails within a few days, the cause was preparation or the wrong product, and repeating the same steps will not change the outcome.</p>

<h2>Match the fix to the failure</h2>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>First thing to check</th><th>DIY or cobbler</th></tr></thead>
<tbody>
<tr><td>Sole peeling at the toe</td><td>Adhesive failure at the bond line</td><td>Whether the upper has also pulled away</td><td>DIY if the upper is still attached</td></tr>
<tr><td>Sole peeling along the welt</td><td>Stitch or welt wear, not glue</td><td>Stitch condition along the seam</td><td>Cobbler</td></tr>
<tr><td>Cracked midsole</td><td>The foam or rubber has failed</td><td>Whether the crack runs through the full thickness</td><td>Cobbler</td></tr>
<tr><td>Torn upper at the toe</td><td>A seam or structural tear</td><td>Whether the tear reaches the lining</td><td>Cobbler if it is through the lining</td></tr>
<tr><td>Loose heel tap</td><td>Worn rivet or tack</td><td>Whether the tap or the nail is missing</td><td>DIY with the right kit</td></tr>
<tr><td>Separated strap</td><td>Failed stitch or rivet</td><td>Whether the strap or the eyelet gave way</td><td>DIY for a stitch, cobbler for a rivet</td></tr>
<tr><td>Cracked leather at a seam</td><td>The leather has dried or been stretched</td><td>Whether the seam is still sound</td><td>Cobbler for a large tear</td></tr>
<tr><td>Peeling synthetic upper</td><td>Adhesive or cleaning failure</td><td>Whether the surface was oiled or polished</td><td>DIY after proper cleaning</td></tr>
<tr><td>Knit upper separating</td><td>Adhesive will not hold knit well</td><td>Whether the knit is stretched at the break</td><td>Cobbler</td></tr>
<tr><td>Worn tread, no separation</td><td>Normal wear</td><td>Tread depth and the condition of the midsole</td><td>Replace the shoe, not repair it</td></tr>
</tbody>
</table>
""",
    "faqs": [
        ("What should I check first on a shoe?", "Where the failure is and whether the sole is stitched or glued. That single answer decides the repair route."),
        ("Can I use this checklist on boots too?", "Yes, the same checks apply, with extra attention to ankle support, welt stitching, and the boot shaft."),
        ("How clean is clean enough for glue?", "Clean and dry to the point where the adhesive can bond. Oil, polish, and moisture all weaken the bond."),
        ("Does a checklist replace a professional inspection?", "No. It is a homeowner walk-through to decide whether a DIY fix makes sense or a cobbler should take a look."),
    ],
    "before": "Shut the work area off from traffic, lay a cloth down, and keep the adhesive away from anything you cannot clean. If the midsole is crumbling, the upper is torn through at the toe or heel, or the shoe will not hold its shape, use a cobbler instead of starting.",
    "cta_title": "Check the shoe before the part",
    "cta_text": "Match the construction and the material before you buy adhesive or thread. A shoe repair that holds is worth more than the cheapest kit on the shelf.",
    "related": [
        ("Footwear Repair: What the Job Covers", "page144_footwear-footwear-repair.html"),
        ("Footwear Repair Tips: 10 Mistakes Homeowners Make", "page148_footwear-footwear-repair-tips.html"),
        ("Shoe and Boot Repair: What It Covers and What It Costs", "page150_footwear-footwear-repairs.html"),
        ("Footwear Repair Guide: Methods by Shoe Construction", "page156_footwear-footwear-repair-guide.html"),
        ("How Much Does Shoe Repair Cost?", "page158_footwear-footwear-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page15-checklist.html",
    "url": "page15-checklist.html",
    "title": "Home Maintenance Checklist: Monthly, Seasonal, Annual",
    "desc": "A home maintenance checklist by season: monthly tasks, what changes with the weather, and the annual jobs that keep water and heat from becoming repairs.",
    "h1": "Home Maintenance Checklist: Monthly, Seasonal, and Annual",
    "crumb": "Home maintenance",
    "img": "img-home-maintenance.jpg",
    "alt": "A homeowner checking a water heater and supply area in a maintenance room",
    "answer": "Most home maintenance is a short list done often. A few tasks every month, a weather-driven set each season, and a yearly walk-through cover most of what actually causes damage later. The point is not to do everything at once. It is to catch the small thing before it becomes the repair.",
    "body": """
<h2>Every month</h2>
<p>Monthly checks are quick and they catch the failures that move. Walk the house with a clipboard or a phone note and look at the same spots each time, so you notice a change instead of judging from memory. A drip that was a pinhole last month is a stream today, and a caulk line that was solid is now a gap.</p>
<ul>
<li>Check under every sink for dampness, staining, or a soft cabinet floor.</li>
<li>Look at the seals around the toilet, the tub, and the shower for cracks or lifting.</li>
<li>Test the GFCI outlets by pressing the test button and then reset them.</li>
<li>Check smoke and carbon monoxide detector batteries, and press the test button on each unit.</li>
<li>Look at the exterior for new cracks, loose siding, or water marks under the eaves.</li>
<li>Flush the water heater tank a few gallons if it is due, or at least check the temperature and the status lights.</li>
</ul>

<h2>Every season</h2>
<p>Seasonal work follows the weather. In cold months, the concern is freezing, drafts, and the water that sits in the house. In warm months, it is rain, insects, and the cooling side of the system. Split the list by what the season actually threatens rather than by calendar habit.</p>
<ul>
<li>Before the first freeze, disconnect and drain outdoor hoses, shut off and drain irrigation lines, and know where the main shutoff is.</li>
<li>Before spring, clear the eaves and downspouts, check the roof surface after the last storm, and look at the foundation for new cracks.</li>
<li>Before summer, test the cooling system, replace the filter, and check outdoor units for debris and shade.</li>
<li>Before fall, clean the gutters again, check the heating system, and seal gaps around doors and windows that let air in.</li>
<li>After any storm that moves across the area, walk the exterior the same day while the cause is still visible.</li>
</ul>

<h2>Every year</h2>
<p>Annual tasks are the ones that get skipped because nothing breaks yet. They are also the ones that carry the highest cost when they are ignored, usually because they involve the roof, the water heater, the heating system, or the main electrical panel.</p>
<ul>
<li>Have the heating and cooling systems serviced by someone who can check the parts you cannot see.</li>
<li>Inspect the roof from the ground with binoculars, then from the attic for stains or daylight.</li>
<li>Check the main shutoff, the panel for heat or burning smell, and any wiring that looks brittle.</li>
<li>Test the sump pump, or the backflow device, or the septic system, depending on what the house has.</li>
<li>Review the insurance and the inventory, and photograph the rooms for a claim record.</li>
</ul>

<h2>What to do when you find a problem</h2>
<p>A checklist is only useful if it ends in a decision. Find something and you have three choices: fix it now, book it, or watch it. Write down the item, the date, and what you decided. A list without notes turns into the same walk-through every few months and nothing changes.</p>
<table>
<thead><tr><th>What you find</th><th>When it matters</th><th>Do this or book it</th></tr></thead>
<tbody>
<tr><td>Damp cabinet under a sink</td><td>Now, before the floor swells</td><td>Dry it, find the source, fix the fitting</td></tr>
<tr><td>Cracked caulk at a tub or sink</td><td>Soon, before water reaches the wall</td><td>Clean, dry, and reseal or book it</td></tr>
<tr><td>Detector that fails its test</td><td>Now</td><td>Replace the battery or the unit, not just the chirp</td></tr>
<tr><td>Gutters full of leaves</td><td>Before heavy rain or snow</td><td>Clear them and check the downspout flow</td></tr>
<tr><td>New crack in the foundation</td><td>Get it looked at</td><td>Note the size and date, then get an opinion</td></tr>
<tr><td>Failing heating or cooling system</td><td>Before the season it is needed</td><td>Book service, replace a part, or plan a system</td></tr>
<tr><td>Water near the water heater</td><td>Now</td><td>Turn off power and water, call a plumber</td></tr>
<tr><td>Loose railing or stair part</td><td>Now, before use</td><td>Fix it or keep people off that area</td></tr>
<tr><td>Insect or rodent activity</td><td>Now, while the entry is small</td><td>Find the entry point and seal it</td></tr>
<tr><td>Roof stain from the attic</td><td>Before the next storm</td><td>Trace the source and get it inspected</td></tr>
<tr><td>Filter overdue on the system</td><td>At the next change</td><td>Replace it and set a reminder for the next one</td></tr>
<tr><td>Sump pump that does not run</td><td>Before the wet season</td><td>Test it with a hose and book a check</td></tr>
</tbody>
</table>

<h2>How to use this list</h2>
<p>Pick a small window, once a month, and work the list in the same order. Put the annual items in one season instead of spreading them across the year. When something is worth booking, book it the same week while the reason is clear. A checklist that takes ten minutes and gets used is worth more than a perfect one that lives in a drawer.</p>
""",
    "faqs": [
        ("How often should I run a home maintenance checklist?", "A short walk-through monthly, a seasonal set with the weather, and the deeper annual items once a year."),
        ("What is the most important thing to check monthly?", "Water. Check under sinks, around the toilet and tub, and the cabinet floors, because water damage is the failure that spreads fastest."),
        ("What do I do if I cannot complete the list?", "Do the items that protect the house first, then book the rest. An unfinished list is still a record of what needs attention."),
        ("Does this replace a professional inspection?", "No. It is a homeowner walk-through. Systems, the roof, and anything hidden need a professional."),
    ],
    "before": "Work in daylight and keep a phone or a notebook with you. Do not open panels or move equipment you cannot identify, and stop on anything that smells like burning or gas.",
    "cta_title": "Turn the list into a routine",
    "cta_text": "Choose a monthly window, keep the same order, and book the rest while the reason is clear. A small routine beats a big project every time.",
    "related": [
        ("What Does Home Repair Cost in 2026? A Room-by-Room Guide", "page01-afford.html"),
        ("How to Get a Home Loan Pre-Approved", "page02-preapproval.html"),
        ("How to Fix a Leaky Faucet in 30 Minutes", "page03-leaky-faucet.html"),
        ("How to Change an HVAC Filter and Know When It Is Due", "page04-hvac-filter.html"),
        ("What Does Home Repair Cover? A Plain Guide", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page106_plumbing-repair-plumbing-repair-tips.html",
    "url": "page106_plumbing-repair-plumbing-repair-tips.html",
    "title": "Plumbing Repair Tips: 10 Common Homeowner Mistakes",
    "desc": "Ten plumbing repair mistakes that turn small fixes into bigger bills, with the checks that prevent each one and what a missed leak or wrong part can cost later.",
    "h1": "Plumbing Repair Tips: 10 Mistakes Homeowners Make",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "A plumbing repair area with a bucket, towel, and shutoff valve",
    "answer": "Most plumbing failures come from habits rather than bad parts. A leak left alone, a part guessed instead of matched, a shutoff skipped, and a connection over-tightened each turn a small fix into a bigger one. These ten habits are worth checking before your next plumbing job.",
    "body": """
<h2>1. Ignoring a small leak</h2>
<p>A drip that fills a teaspoon every few minutes still adds up to a gallon or two a day, and it finds the cabinet floor first. Dry the area, then check the supply lines, the P-trap, and the drain tailpiece with a dry paper towel. If the towel darkens, you have found the leak. Fix it before the cabinet swells. Swollen particleboard does not dry out; it holds moisture and makes the next repair bigger.</p>

<h2>2. Forcing a shutoff valve</h2>
<p>Old valves seize, and the force that turns them can break the stem or the packing. Open the valve gently and give it a moment. If it will not turn, do not lean on it. A stuck shutoff is a plumbing call, and a broken one is a plumber with a bucket and a schedule. Know where the main shutoff is before you need it, and test it once a year while you are paying attention.</p>

<h2>3. Buying the part without matching it</h2>
<p>Cartridges, valves, and flappers are not universal. A cartridge from one brand can fit another for a while and then fail. Before you buy, pull the old part or look up the model number on the faucet body or the cartridge itself. If you have no number, take the old part to the store. Bring it, not a description. A part that fits loosely will weep, and a part that is slightly too tight will crack.</p>

<h2>4. Skipping the diagnostic</h2>
<p>Fixing the visible drip before you find the source is how a second leak appears a month later. Check every joint on the run, not just the one that is wet. Use a dry towel or a tissue at each connection and watch where it darkens first. On a drain, the leak often shows after water runs, not while it is still. Let the fixture run for a few minutes and check again.</p>

<h2>5. Using the wrong sealant</h2>
<p>Pipe dope and thread sealant are not the same product, and neither is a kitchen caulk. Use the sealant the fitting manufacturer specifies. On plastic, follow the brand's rule for primer and solvent. On threaded metal, a small amount is enough; a thick layer can clog the threads. Wipe away excess before it hardens. Caulk is for seams that stay open, not for threaded joints that need a tight fit.</p>

<h2>6. Over-tightening fittings</h2>
<p>Plastic threads crack and metal threads strip when you keep turning after the part seats. Snug plus a quarter turn is usually the ceiling for a supply nut. Hold the fitting with a cloth while you wrench the other side. If a nut will not tighten without moving the pipe, the problem is the pipe, not the nut. Stop there and reassess instead of adding torque.</p>

<h2>7. Ignoring water pressure</h2>
<p>High pressure shortens the life of hoses, fittings, and toilets. If the shower is strong and every tap in the house surges, pressure may be higher than it should be. A pressure gauge on an outdoor spigot tells you the number. If it is consistently high, a pressure-reducing valve is a plumbing job, not a part you bolt on at home. Low pressure has its own causes, and a clogged aerator is not the only one.</p>

<h2>8. Waiting for the second leak</h2>
<p>One leak often means a wear pattern, not a single bad fitting. If the same joint leaks twice, the material or the install is the problem. Check the joint upstream and the pipe or fitting behind the wall. A repair that holds until the next season is a reminder, not a fix. Write down the date and the location so the next visit starts with a fact instead of a guess.</p>

<h2>9. Mixing DIY and pro work without a plan</h2>
<p>You can do the simple part and call for the part you cannot. The mistake is doing the easy part badly and leaving the hard part in a worse state. If you open a wall, cap the lines, and leave it open for a week, you have turned a small repair into a water event. Decide the boundary before you start, and do not leave a system half-open.</p>

<h2>10. Not documenting the repair</h2>
<p>Photograph the area before you open it, the part you removed, and the connections when they are back together. Note the date, the product, and the size. If the leak returns in a year, that record tells a plumber where to look and what was already tried. It also helps you avoid buying the same wrong part twice.</p>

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
<tr><td>Stuck shutoff valve</td><td>The valve type and the water condition</td><td>The stem feels loose or the valve will not turn</td></tr>
<tr><td>Water at the water heater</td><td>The tank, fittings, and the T&amp;P area</td><td>Any water at the base; shut off power and water</td></tr>
<tr><td>Discharge or leak at a T&amp;P</td><td>The valve or the tank behind it</td><td>Do not cap or plug the valve; call a plumber</td></tr>
</tbody>
</table>

<h2>When to stop and call someone</h2>
<p>Stop if water is inside the wall, the cabinet floor or counter is soft, the leak returns after a repair, or the job needs the countertop, a wall, or the main supply line. Also stop if you cannot shut off the water. Those are not faucet jobs, and a quick quote is cheaper than a remortgage.</p>
""",
    "faqs": [
        ("What is the most common plumbing repair mistake?", "Ignoring a small drip until the cabinet floor or the drain fitting is damaged. Small leaks are cheap to fix and expensive to leave."),
        ("Should I replace a fixture or repair it?", "Repair the cartridge, aerator, or supply lines if the body is sound. Replace the fixture if it is corroded, bent, or the part is no longer made."),
        ("How do I avoid buying the wrong part?", "Match the old part or the model number before you order. Take the cartridge to the store if you do not have the number, and check the date code."),
        ("What should I check before I shut off the water?", "Locate the main shutoff and the fixture shutoffs, note how each one turns, and photograph the area before you dismantle anything."),
    ],
    "before": "Shut off the supply valves under the sink and open the faucet to release pressure. Put a bucket and towels under the cabinet and check the floor and the wall for soft spots. If you cannot shut off the water, stop and call a plumber before using the fixture.",
    "cta_title": "Fix the cause, not just the drip",
    "cta_text": "Match the part, shut the water, and test every connection before you close the cabinet. A repair that holds is worth more than the cheapest one in the catalog.",
    "related": [
        ("How Much Does Plumbing Repair Cost in 2026?", "page116_plumbing-repair-plumbing-repair-cost.html"),
        ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html"),
        ("How to Fix a Leaky Faucet in 30 Minutes", "page03-leaky-faucet.html"),
        ("How to Fix a Bathroom Sink Leak (Step-by-Step)", "page17-bathroom-sink.html"),
        ("Plumbing Repair Checklist: 12 Things to Inspect First", "page110_plumbing-repair-plumbing-repair-checklist.html"),
    ],
})

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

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
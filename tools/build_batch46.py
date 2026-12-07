"""Batch 46: HVAC air filter replacement, vent cleaning, and heat recovery ventilation.

The old page50/52/54 files were template blobs duplicated from page37/39/41.
These writes put the real guides on the page50/52/54 URLs and 301 the thin
page37/39/41 copies so each topic keeps one canonical URL.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page50_hvac-air-filter-replacement.html",
    "url": "page50_hvac-air-filter-replacement.html",
    "title": "HVAC Air Filter Replacement: When, How, and What It Costs",
    "desc": "Change an HVAC filter on the right schedule, match the size and MERV rating, and know what a pro visit costs. Includes a step-by-step swap and common mistakes.",
    "h1": "HVAC Air Filter Replacement: When, How, and What It Costs",
    "crumb": "HVAC",
    "img": "img-air-filter.jpg",
    "alt": "A homeowner holding a boxed HVAC air filter next to the return grille of a central system",
    "answer": "The filter catches dust and lint before it reaches the blower and the coil. A loaded filter restricts airflow, and a restricted system costs more to run and can freeze its coil. This guide covers how to find the filter, choose the right size and rating, change it safely, and judge when a technician visit is worth it.",
    "body": """
<h2>What the filter does</h2>
<p>The filter sits between the return air and the equipment. It catches dust, lint, and pet hair before those particles reach the blower, the coil, and the ducts. A loaded filter restricts airflow. The starved system pulls more power, can freeze the coil in cooling mode, and struggles to heat in winter. Changing the filter on schedule is one of the few maintenance tasks that protects the whole system.</p>
<p>Filters do not purify the air. They slow the passage of particles. A high-MERV filter can catch more, but only if the ductwork and blower can handle the extra resistance. The manual's recommendation is the starting point, not a suggestion to ignore.</p>

<h2>Find the filter and measure it</h2>
<p>Most homes have the filter in one of three places: a slot at the return air grille in a hallway or room wall, a slot on the air handler in a closet or attic, or a larger media cabinet with a filter door. Turn the system off at the thermostat before you open anything. If the slot is behind a panel, note how many screws or latches hold it.</p>
<p>Measure the frame, not the old filter's sagging edges. Record the three dimensions in the order the slot prints them, plus the thickness. Write the airflow direction on the old filter if it is not printed; the arrow points toward the blower or air handler, the direction the air travels. Take a photo of the slot and the old filter before you remove anything.</p>

<h2>Choose a filter that fits</h2>
<p>Match the size exactly. An oversized filter can fall into the slot or bypass the filter face, and an undersized one leaves gaps for dust to suck around. Thickness matters as much as the square size. A one-inch filter and a five-inch media filter are not interchangeable, even when the frame looks similar.</p>
<p>MERV ratings run from 1 to 16. Higher numbers catch smaller particles but add resistance. A system designed for a MERV 8 filter may not move enough air with a MERV 13. If you want better filtration, ask an HVAC technician whether the blower and ducts can support it, or use a media filter with a larger face area.</p>

<h2>Change it in five steps</h2>
<ol>
<li>Turn the system off at the thermostat and, if the filter is in the air handler, at the breaker.</li>
<li>Note the size, the arrow direction, and the date on the old filter.</li>
<li>Vacuum the slot and the area around it. Wipe out dust that has settled on the panel.</li>
<li>Slide the new in with the arrow pointing toward the blower or air handler.</li>
<li>Restore power, let the system run for a minute, and check that air moves at the registers.</li>
</ol>
<p>If the new filter does not fit, stop. A forced fit can crack the frame or leave the filter off-center. A custom cut filter is an option, but it must be sealed around the edges so air does not bypass it.</p>

<h2>How often to change it</h2>
<p>Every one to three months is a common range. Homes with pets, smokers, recent remodeling, or a lot of dust may need monthly changes. A home that is closed up in winter or left empty in summer may go longer. Check the filter monthly and change it when it is visibly gray, matted, or blocked.</p>
<p>Do not wait for the filter to turn completely black. A filter that looks clean on the surface can still be loaded on the upstream side. In a home with one pet and regular cleaning, three months is reasonable. In a home with several pets and a lawn tracked inside, monthly is safer.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>One-inch basic filter, MERV 8 to 11</td><td>$12-$35</td></tr>
<tr><td>Four or five inch media filter</td><td>$30-$120</td></tr>
<tr><td>Custom or oversized filter</td><td>$25-$90</td></tr>
<tr><td>Second filter location, same visit</td><td>$0-$40</td></tr>
<tr><td>HVAC technician filter change, supply only</td><td>$100-$250</td></tr>
<tr><td>Technician visit with a diagnosis</td><td>$150-$400</td></tr>
<tr><td>Media cabinet install or replacement</td><td>$200-$600</td></tr>
<tr><td>Filter slot repair or custom frame</td><td>$150-$500</td></tr>
</tbody>
</table>
<p>Filters are cheap. The cost that matters is the damage a neglected filter causes. A coil cleaned because a filter failed is far more expensive than a year of filters. Use the table to plan a purchase, not to justify skipping the change.</p>

<h2>When to call a technician</h2>
<p>Call an HVAC technician if the filter slot is inaccessible, the filter is custom-sized, or airflow stays weak after you change it. Weak airflow can come from a closed damper, a disconnected flex duct, a failing blower, or a frozen coil. A filter is the cheapest check, not the only one.</p>
<p>Also call if you smell burning, see water near the air handler, or notice ice on the cool pipes. Those are not filter problems. A technician can test the charge, the blower, and the drain line.</p>

<h2>Common mistakes</h2>
<p>The most common mistake is installing the filter backward. The arrow points in the direction of airflow, toward the equipment. A backward filter still works for a while, but it loads faster and can damage the gasket.</p>
<p>Other mistakes: buying a filter that is slightly too large, using a MERV rating the system was not designed for, leaving the old filter in place while the new one sits in the box, and skipping the return grille because the air handler filter looks fine. Check both if the home has two filter locations.</p>
""",
    "before": "Turn the system off before opening the filter compartment. Match the size and thickness exactly, and do not use a filter rating the system was not designed for. If the slot is damaged or the filter will not seat flat, get it checked before running the system.",
    "faqs": [
        ("How often should I replace an HVAC air filter?", "Every one to three months is a common range. Check monthly and change it when it is visibly loaded. Homes with pets, dust, or remodeling may need monthly changes; a quiet, closed-up home may go longer."),
        ("Which way does the filter arrow point?", "The arrow points in the direction of airflow, toward the blower or air handler. If the old filter has no arrow, trace the airflow with a tissue or check the manufacturer's diagram before installing a new one."),
        ("Can a higher MERV filter hurt my HVAC system?", "Yes, if it restricts airflow. A higher MERV rating catches smaller particles but adds resistance. Use the rating the manual specifies unless a technician confirms the blower and ducts can handle a higher one."),
        ("What should I do if the new filter does not fit?", "Stop and do not force it. Measure the frame and the thickness, and order the correct size or a custom filter that seals around the edges. A filter that is too small lets dust bypass the filter face."),
    ],
    "cta_title": "Order the right filter and set a reminder",
    "cta_text": "Measure the slot, note the arrow direction, and buy a filter that matches the size and the manual's rating. Put a recurring reminder on your phone for the replacement interval.",
    "related": [
        ("How Your HVAC System Works", "page09-hvac-system.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Reduce HVAC Energy Use and Fix Common Problems", "page62_hvac-energy-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("How to Install a Thermostat", "page35_hvac-thermostat-installation.html"),
    ],
})

PAGES.append({
    "file": "page52_hvac-vent-cleaning.html",
    "url": "page52_hvac-vent-cleaning.html",
    "title": "HVAC Vent Cleaning: When It Helps, What It Costs, and Limits",
    "desc": "Clean registers and accessible ducts yourself, and learn when pro duct cleaning is worth the money. Covers what it fixes, what it does not, and real costs.",
    "h1": "HVAC Vent Cleaning: When It Helps, What It Costs, and Limits",
    "crumb": "HVAC",
    "img": "img-air-vent.jpg",
    "alt": "A homeowner vacuuming a floor register cover with a crevice tool while the HVAC system is off",
    "answer": "Vent cleaning can help when dust, debris, or a blocked register is the problem. It rarely fixes weak airflow caused by duct design, a closed damper, or a failing blower. This guide covers what you can safely clean, what needs a professional, and what each scope costs.",
    "body": """
<h2>Start with the cheaper causes</h2>
<p>Most weak airflow is not dirty ductwork. Check the filter first, then every damper, then the return. A closed register in one room can make the whole system feel uneven. Furniture, rugs, and stored boxes blocking a return do the same. A disconnected flex duct behind a closet wall can drop airflow without any visible dust.</p>
<p>Clean or replace the filter before you book a duct cleaning. If the filter is loaded, the blower is working against resistance and the vents will look dusty no matter how clean the ducts are. A pro who cleans ducts without checking the filter has missed the cheapest cause.</p>

<h2>What vent cleaning actually covers</h2>
<p>Register and grille cleaning is the visible part: remove the cover, vacuum the opening, wash the grille, dry it, and refit it. Accessible duct cleaning means vacuuming the trunk and branch runs that you can reach with a flexible wand. It does not include the duct inside a wall, the air handler, or the coil unless the company opens the system.</p>
<p>Duct sealing is a separate job. It means mending joints, repairing disconnects, and sealing return leaks so dust and pests do not get in. Sealing often matters more than cleaning in a home with older ductwork. Ask which one you are buying.</p>

<h2>What you can do safely</h2>
<ol>
<li>Turn the system off at the thermostat and at the breaker if you will touch the air handler.</li>
<li>Remove each register grille and vacuum the opening with a brush attachment.</li>
<li>Wash grilles in warm soapy water, dry them completely, and refit them.</li>
<li>Vacuum the first few feet of accessible duct with a crevice tool.</li>
<li>Check the return grille and the area around the air handler for debris or pests.</li>
</ol>
<p>Do not scrub the inside of a duct with a stiff brush unless the company that owns the system recommends it. Some flex duct wrinkles and tears under aggressive agitation, and a brush can push debris deeper. Do not block the return while the system runs.</p>

<h2>When a professional makes sense</h2>
<p>Call a pro for visible mold, pest debris, a musty smell that returns after cleaning, renovation dust that settled in the ducts, or a disconnected or torn flex run you cannot reach. If someone found mold, the source has to be fixed first. Cleaning mold off duct surfaces without fixing the moisture brings it back.</p>
<p>Also call if the system has a refrigerant line, a combustion appliance, or an air handler you cannot inspect. Duct cleaning near gas appliances needs care about backdrafting. That is a technician's job, not a vacuum's.</p>

<h2>What a pro should do and what to ask</h2>
<p>A proper job uses negative air, a HEPA vacuum, and a plan for each access point. It should include the supply and return trunks, the branches you can reach, and the register openings. Ask whether they will seal leaks, how they handle mold, and what they will do if they find drywall or insulation damage.</p>
<p>Be skeptical of a pitch that starts with "your ducts are full of toxins." Ordinary dust is normal. A company that recommends a full cleaning without seeing the system, or that pushes a biocide spray on every visit, is selling a service you may not need. Ask for a written scope and a price that names the square footage or the number of registers.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Service or job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Register and grille cleaning, DIY</td><td>$0-$30</td></tr>
<tr><td>Professional register and grille cleaning</td><td>$150-$350</td></tr>
<tr><td>Duct cleaning, average-sized home</td><td>$300-$700</td></tr>
<tr><td>Duct cleaning, larger or heavily branched home</td><td>$500-$1,000+</td></tr>
<tr><td>Duct sealing or joint repair</td><td>$150-$800</td></tr>
<tr><td>Air handler or blower compartment cleaning</td><td>$150-$400</td></tr>
<tr><td>Mold remediation, contained area</td><td>$500-$3,000+</td></tr>
<tr><td>Pest cleanup and exclusion</td><td>$200-$800+</td></tr>
</tbody>
</table>
<p>DIY register cleaning costs a vacuum attachment and a bottle of soap. Professional duct cleaning ranges with the size of the home and the number of runs. Sealing or repairing ducts is usually separate and can cost more than the cleaning. Get both prices in writing.</p>

<h2>When not to pay for duct cleaning</h2>
<p>If the air flows well, the filter is clean, and there is no mold, pests, or renovation dust, a full duct cleaning is usually not necessary. The dust you see on a register grille is surface dust. It comes from the room, not necessarily from the duct.</p>
<p>Regular filter changes, sealed returns, and a decent frame do more for air quality than a one-time cleaning. If the system was recently renovated, clean the ducts after the dust settles, not during the work.</p>

<h2>Knoxville homes and airflow</h2>
<p>Humid summers and high pollen counts make filter changes and dry grilles more important. A house with a central system and a return in a hallway can develop pressure imbalances if furniture blocks the return. Check that every return has a clear path.</p>
<p>If you have a high-efficiency system with a sealed condensate drain, follow the manufacturer's filter and maintenance schedule. Some systems use a media filter cabinet that needs a larger filter change interval. The manual wins over a generic schedule.</p>
""",
    "before": "Turn the system off before removing covers or opening the air handler. Do not scrub flex duct with a stiff brush, and do not run the system with a return blocked. If you see mold, pests, or a disconnected duct, stop and call a pro.",
    "faqs": [
        ("How often should I clean my HVAC vents?", "There is no single schedule. Clean grilles when they are visibly dusty, usually every few months, and inspect accessible ducts once a year. Change the filter more often, especially in spring and fall."),
        ("Does duct cleaning improve air quality?", "It can reduce dust and debris in the ducts, but it does not fix the source of dust or a moisture problem. Source control, filtration, and sealing leaks usually matter more than a one-time cleaning."),
        ("What does professional duct cleaning cost?", "Expect roughly $300-$1,000 or more depending on home size, the number of runs, and access. Sealing, mold remediation, or pest cleanup is usually quoted separately."),
        ("When should I hire a duct cleaning service?", "For visible mold, pests, renovation dust, a persistent musty smell, or a disconnected duct you cannot reach. Routine dust alone is usually not a reason to book a full cleaning."),
    ],
    "cta_title": "Get a written scope before you book duct cleaning",
    "cta_text": "Ask the company to name the registers, runs, and access points in the scope, and to separate cleaning from sealing or mold work. A fair quote tells you what is included and what is not.",
    "related": [
        ("How Your HVAC System Works", "page09-hvac-system.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Repair an Air Conditioner", "page40_hvac-ac-repair.html"),
        ("Heat Pump Repair: Sounds, Frost, and Heating Problems", "page31_hvac-heat-pump-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page54_hvac-heat-recovery-ventilator.html",
    "url": "page54_hvac-heat-recovery-ventilator.html",
    "title": "Heat Recovery Ventilator: Maintenance, Repairs, and Costs",
    "desc": "Keep an HRV or ERV running with filter changes, core cleaning, and drain checks. Includes symptom fixes, frost control, and what repairs and replacements cost.",
    "h1": "Heat Recovery Ventilator: Maintenance, Repairs, and Costs",
    "crumb": "HVAC",
    "img": "img-ventilation.jpg",
    "alt": "An attic-mounted heat recovery ventilator unit with fresh-air and exhaust duct connections",
    "answer": "An HRV brings in fresh air and recovers heat from the air leaving the house. Maintenance is mostly filters, the core, and the drain. This guide covers the routine, the symptoms that mean a technician, and what repairs and replacement cost.",
    "body": """
<h2>What an HRV actually does</h2>
<p>An HRV brings in fresh air and pushes stale air out. A heat exchanger transfers heat from the outgoing air to the incoming air, so the new air arrives warmer than the outside air in winter and cooler in summer. An ERV does the same plus transfers some moisture. Neither one filters the whole house like a purifier, and neither one replaces a good filter.</p>
<p>The system has two air paths: supply and exhaust. It should run in balance. If one side is blocked, pressure builds and the system pulls air from cracks, which can pull moisture and pollutants into the house. Keep both paths clear.</p>

<h2>Parts that wear out</h2>
<p>The filter is the first thing to load. The core can collect dust and, in cold climates, frost. The condensate drain can clog with mineral buildup or debris. The fan motor and the control board can fail. The frost control or bypass kit changes how the system handles cold air.</p>
<p>Find the model plate and keep the manual. Filter sizes and core cleaning instructions vary by manufacturer. A generic schedule is a starting point, not a substitute for the label on the unit.</p>

<h2>Routine maintenance</h2>
<ul>
<li>Change or clean the filter on the manual's schedule, often every one to three months.</li>
<li>Vacuum the core if the manual allows it. Some cores are rinseable; some are not.</li>
<li>Check the condensate drain pan and line for standing water or slime.</li>
<li>Confirm both fans run and the vents are not blocked by furniture or drapes.</li>
<li>In cold weather, check the frost control setting and the drain before the first hard freeze.</li>
</ul>

<h2>Basic service steps</h2>
<ol>
<li>Turn the unit off at the breaker or the control panel, following the manual.</li>
<li>Remove the filters and note their size and direction.</li>
<li>Vacuum the filter compartment and, if allowed, the core.</li>
<li>Check the drain pan and flush the line if the manual permits it.</li>
<li>Restore power, run the fan, and feel for airflow at the supply and exhaust vents.</li>
</ol>
<p>If airflow is weak on one side after the filters and core are clean, the problem may be a blocked duct, a stuck damper, or a failing fan. That is a technician call.</p>

<h2>Symptoms and what they usually mean</h2>
<ul>
<li>Weak airflow: loaded filter, closed damper, blocked duct, or failing fan.</li>
<li>Noise: loose panels, a dirty filter, or a bearing failing in the motor.</li>
<li>Frost or ice on the cold side: light frost in severe cold can occur, but thick ice or a blocked exhaust needs service.</li>
<li>Water where it should not be: a clogged drain or a loose pan connection.</li>
<li>High indoor humidity or condensation on windows: the system may not be exchanging enough air, or the house needs a different humidity plan.</li>
</ul>

<h2>Frost in cold weather</h2>
<p>Most HRVs have a frost control that pauses the exhaust fan, uses a bypass, or injects a small amount of warm air to keep the core from icing up. Never disable that control to stop noise or frost. If the unit ices repeatedly, the control or the installation may be wrong. A technician can check the control and the airflow design.</p>
<p>In very cold climates, keep the unit clear of snow and ice and make sure the outside exhaust is not buried. A blocked exhaust can cause frost and poor airflow.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Service or part</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Filters, each</td><td>$10-$35</td></tr>
<tr><td>Core cleaning, professional</td><td>$150-$350</td></tr>
<tr><td>Core replacement, parts only</td><td>$250-$700</td></tr>
<tr><td>Fan motor replacement</td><td>$150-$400</td></tr>
<tr><td>Condensate drain repair</td><td>$100-$300</td></tr>
<tr><td>Technician service call, diagnosis included</td><td>$150-$500</td></tr>
<tr><td>Frost control or bypass repair</td><td>$200-$600</td></tr>
<tr><td>Full unit replacement, installed</td><td>$1,500-$4,000+</td></tr>
</tbody>
</table>
<p>Filters are the cheapest part of the job. Core cleaning, a motor, or a core replacement costs more, and a whole unit is a larger job. Use the ranges to compare quotes, not to choose the cheapest one. Ask what is included in a core replacement: the core alone, the frame, the mounts, and the labor.</p>

<h2>Repair or replace</h2>
<p>An HRV that is 15 to 20 years old, has a failing core, or needs the same repair twice may be cheaper to replace. A new unit also lets you upgrade the control and the filtration. Get a quote for repair and a quote for replacement, and compare the years of service you expect.</p>
<p>If the unit is under warranty, use the authorized service provider. Keep the receipt and the service record.</p>

<h2>Safety and code</h2>
<p>Do not block the supply or exhaust vents, and do not seal the return with tape or foam. Follow the manual for clearance and drainage. If the home has gas appliances, keep carbon monoxide alarms working and have the venting checked if you modify anything.</p>
<p>A balanced ventilation system is part of the whole-house pressure picture. Changing filters and keeping the drains clear is routine. Opening the core or the electrical compartment is not a DIY job unless the manual says so.</p>
""",
    "before": "Turn the unit off before opening the filter compartment or the core. Follow the manufacturer's instructions for the core and the frost control. If you see water where it should not be, thick ice, or no airflow, stop and call a technician.",
    "faqs": [
        ("How often should I change the filters on an HRV or ERV?", "Follow the manual, but every one to three months is common in dusty or pet homes. Change the filter sooner if it is loaded or if the system is running in a renovation."),
        ("Why is my HRV making noise?", "Loose panels, a dirty filter, or a failing fan bearing are common causes. Check the simple items first. A rattle that returns after service usually means a worn motor or a loose component inside the cabinet."),
        ("What causes frost on an HRV?", "The cold side of the core can frost in severe winter weather. A working frost control should manage it. Thick ice, a blocked exhaust, or repeated icing despite the control needs a technician."),
        ("Can I clean the core myself?", "Many cores are vacuumable or rinseable, but some are not. Follow the manufacturer's instructions exactly. Using water on a core that is not designed for it can damage the heat exchanger."),
    ],
    "cta_title": "Check the filter, core, and drain, then schedule service if needed",
    "cta_text": "Read the manual's maintenance section, note the filter size and frost control setting, and write down any symptoms before you call. A clear history helps a technician arrive with the right parts.",
    "related": [
        ("How Your HVAC System Works", "page09-hvac-system.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("How to Reduce HVAC Energy Use and Fix Common Problems", "page62_hvac-energy-repair.html"),
        ("Which Type of Home Service Pro Do You Need?", "page114_services-service.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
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
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in redirect_sources, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")

# Retire the thin duplicate canonicals. The page50/52/54 files are the
# stronger guides and the existing /page55, /page57, /page59 redirects already
# point at them, so this keeps one canonical per topic.
redirects = [
    ("page37_hvac-air-filter-replacement.html", "page50_hvac-air-filter-replacement.html"),
    ("page39_hvac-vent-cleaning.html", "page52_hvac-vent-cleaning.html"),
    ("page41_hvac-heat-recovery-ventilator.html", "page54_hvac-heat-recovery-ventilator.html"),
]
redir_path = os.path.join(CONTENT, "_redirects")
lines = [ln.rstrip("\n") for ln in open(redir_path, encoding="utf-8")]
existing = {ln.split()[0] for ln in lines if ln.strip() and not ln.startswith("#")}
added = []
for src, dst in redirects:
    if src in existing:
        continue
    lines.append(f"{src} /{dst} 301")
    added.append(src)
with open(redir_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines).rstrip("\n") + "\n")
print("redirects added:", added)

# Point internal links at the new canonical URLs.
skip = {p["file"] for p in PAGES} | {s for s, _ in redirects} | {d for _, d in redirects}
replaced = {}
for fn in sorted(os.listdir(CONTENT)):
    if not fn.endswith(".html") or fn in skip:
        continue
    path = os.path.join(CONTENT, fn)
    h = open(path, encoding="utf-8", errors="ignore").read()
    new = h
    for src, dst in redirects:
        new = new.replace(src, dst)
    if new != h:
        open(path, "w", encoding="utf-8").write(new)
        replaced[fn] = sum(1 for src, _ in redirects if src in h)
print("internal links updated:", replaced)
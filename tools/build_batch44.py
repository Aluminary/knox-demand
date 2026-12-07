"""Batch 44: local plumbing repair, thermostat installation, and mobile phone repair."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page104_plumbing-repair-plumbing-repair-near-me.html",
    "url": "page104_plumbing-repair-plumbing-repair-near-me.html",
    "title": "Local Plumbing Repair: How to Hire a Plumber and Plan a Job",
    "desc": "Compare local plumbing repair options, read a quote, ask the right questions, and know when a leak or clog needs a licensed plumber instead of a weekend fix.",
    "h1": "Local Plumbing Repair: How to Hire a Plumber and Plan a Job",
    "crumb": "Plumbing",
    "img": "img-plumbing-repair.jpg",
    "alt": "A plumber checking a leaky supply line under a Knoxville kitchen sink",
    "answer": "Local plumbing repair starts with a clear description of the problem and a written scope. A plumber should tell you what is wrong, what parts are needed, what the work will cost, and what the warranty covers. Small fixes such as a supply line, a flapper, or a shutoff valve are manageable with the right parts and a shutoff valve. A hidden leak, a sewer line, or a water heater is a job for a licensed plumber with the tools and insurance to do it safely.",
    "body": """
<h2>Decide what the repair actually is</h2>
<p>Local plumbing repair covers a wide range: a leaking supply line, a running toilet, a slow drain, a worn fixture, a water heater connection, or a drain line that needs snaking. The work is not the same for all of it. A fixture swap is an afternoon job for most homeowners. A leaking pipe inside a wall, a sewer line, or a gas-fired water heater is a different job with different risks.</p>
<p>Before you call anyone, write down the symptom and where it starts. Does water appear under the cabinet, at the wall, or on the floor away from the fixture? Is the drain slow on one sink or several? Did the problem start after a storm, a move, or an upgrade? Take photos, including a wide shot and a close-up of the leak. If the water is active, shut off the supply at the valve behind the fixture or at the main. If you cannot find the valve, do not force it; call a plumber and tell them the water is running.</p>

<h2>Choose the right kind of help</h2>
<p>A general plumber handles most household leaks, clogs, and fixture replacements. A drain specialist snakes and jet lines. A water heater technician handles the tank and its controls. A general contractor may manage a larger project, but not every one carries the same licenses or insurance. Ask what the job requires rather than picking the nearest name.</p>
<p>Check that the company is licensed for the work in your area, carries liability insurance, and can show a certificate or policy number. Ask how long the company has operated in Knoxville and whether the person coming to your door is an employee or a subcontractor. Read reviews for the specific job, not just the overall rating. A company with a strong score and several recent repairs similar to yours is a better sign than a perfect average built mostly on oil changes.</p>

<h2>Get quotes that compare</h2>
<p>Ask for a written estimate before work starts. A good estimate lists the problem, the proposed fix, the parts, the labor, and the total. It should say whether the diagnostic fee is applied to the repair and what happens if the repair turns out to be larger than expected. A phone quote is fine for a small job, but for anything involving a wall, a floor, or a sewer line, ask for a written scope.</p>
<p>Get two or three quotes when the job is large. Compare the scope, not just the number. The cheapest bid may skip a needed part, use a cheaper material, or leave the cleanup and testing out. Ask each one what they would do differently and why. If a quote is far below the others, ask what is not included. If a company will not put the scope in writing, treat that as a warning.</p>

<h2>Prepare for the visit</h2>
<p>Clear the work area so the technician can reach the fixture. Move stored items, pets, and anything that would get in the way. Have the old parts or a photo of them ready if you are replacing a fitting or a device. Know where the main shutoff is and whether it works. If you have a smart water shutoff or a leak detector, have the app or manual handy.</p>
<p>Ask what the visit will include: diagnosis, parts, labor, cleanup, and a test. Ask about the warranty in writing, including how long it covers parts and labor and what voids it. Confirm the payment method and whether a deposit is required. For a repair that requires a permit, ask who pulls it and whether the fee is included.</p>

<h2>What the repair involves</h2>
<p>Small fixes are usually direct. A plumber may replace a supply line, a shutoff valve, a flapper, a fill valve, a faucet cartridge, or a section of copper or PEX pipe. The job includes shutting off water, drying the area, removing the old part, fitting the new one, and testing the connection under pressure. A drain repair may mean snaking the line, using a camera to find the blockage, or replacing a short section of pipe.</p>
<p>Larger work is more involved. Cutting into a wall or floor means finding studs, wiring, and other pipes before a blade goes in. A plumber may need to sleeve a new pipe, add support, or re-route a line. If water has been sitting in a cabinet or on a ceiling, the repair may include drying and checking for mold. That is not a reason to delay, but it is a reason to ask what else the technician found.</p>

<h2>What local plumbing repair costs</h2>
<table>
<thead><tr><th>Job or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Supply line or fitting leak repair</td><td>$100-$350</td></tr>
<tr><td>Toilet flapper or fill valve replacement</td><td>$150-$400</td></tr>
<tr><td>Faucet or shower valve replacement</td><td>$250-$800</td></tr>
<tr><td>Drain snaking or jetting</td><td>$150-$500</td></tr>
<tr><td>Sewer line repair or replacement</td><td>$2,000-$10,000+</td></tr>
<tr><td>Water heater replacement, installed</td><td>$1,200-$3,500</td></tr>
<tr><td>Main shutoff valve replacement</td><td>$300-$900</td></tr>
<tr><td>Emergency call-out, after hours</td><td>$150-$500</td></tr>
</tbody>
</table>
<p>Prices move with the type of repair, the access, and the time of day. A supply line or a flapper is a parts-and-minutes job. A wall opening, a sewer line, or a water heater replacement takes longer and often needs a second visit. Emergency service after hours costs more than the same work during normal hours. Use the ranges to plan a budget, not to set a winning bid.</p>

<h2>When to stop and call a professional</h2>
<p>Call a plumber for a leak you cannot shut off, water near electrical fixtures, a sewer backup, a gas smell, a slab leak, or a repair that opens a wall or floor. If you have already shut off the water and contained the damage, take photos and make the call. Do not use tape, epoxy, or a clamp as a permanent fix on a pressurized line.</p>
<p>If the quote is much higher than expected, ask for an itemized breakdown and a second opinion before approving work. A diagnostic is not a commitment. If the technician cannot explain the problem in plain language or will not put the scope in writing, walk away. A good plumber would rather explain the work than surprise you with a larger bill.</p>
""",
    "before": "Shut off the supply before you touch a fitting, and keep a bucket and towels nearby. Do not force a stuck valve, and do not use tape or epoxy as a permanent repair on a pressurized line. Stop if water is near electrical fixtures, if you smell gas, or if the repair opens a wall or floor.",
    "faqs": [
        ("How much does local plumbing repair cost?", "Simple fixes such as a supply line or a flapper often land in the low hundreds of dollars. Faucet and valve work, drain snaking, and water heater replacement run higher, and sewer line work can reach several thousand. The price depends on the access, the parts, and the time of day."),
        ("Should I try to fix a plumbing leak myself?", "A leaking supply line under a sink or a worn flapper is a reasonable DIY job if you can shut off the water and fit the new part. A leak inside a wall, a sewer backup, or a gas-fed water heater needs a licensed plumber. If you cannot find the shutoff or the part will not seat, stop."),
        ("What should I ask a plumber before they start?", "Ask for the problem in writing, the proposed fix, the parts and their quality, the labor, the diagnostic fee, the warranty, and who pulls any permit. Confirm whether the quote is firm or an estimate and what triggers a change order. Get it before work begins."),
        ("How do I shut off water to a fixture or the whole house?", "Fixture valves are usually behind or under the sink or behind the toilet. Turn them clockwise to close. If there is no local valve, use the main shutoff, often near the water meter or where the line enters the house. Open a faucet afterward to confirm the water is off."),
    ],
    "cta_title": "Get the scope in writing before work starts",
    "cta_text": "Describe the leak or clog, shut off the water if you can, and ask for a written estimate that lists parts, labor, the diagnostic fee, and the warranty. If the job needs a wall opened, a sewer line repaired, or a gas appliance, call the licensed trade and keep the paperwork.",
    "related": [
        ("How to Repair a Toilet, Complete Guide", "page242_toilet-toilet-repair.html"),
        ("How to Fix Plumbing Repair in 30 Minutes (No Pro Needed)", "page106_plumbing-repair-plumbing-repair-tips.html"),
        ("Plumbing Repair Tips: Habits That Prevent Water Waste", "page110_plumbing-repair-plumbing-repair-checklist.html"),
        ("How Much Does Plumbing Repair Cost in 2026?", "page116_plumbing-repair-plumbing-repair-cost.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page48_hvac-thermostat-installation.html",
    "url": "page48_hvac-thermostat-installation.html",
    "title": "Thermostat Installation: A Homeowner's Step-by-Step Guide",
    "desc": "Install a compatible thermostat without guesswork: check wires and a C-wire, label the old terminals, mount the new unit, and test both heat and cooling.",
    "h1": "Thermostat Installation: A Homeowner's Step-by-Step Guide",
    "crumb": "HVAC",
    "img": "img-thermostat.jpg",
    "alt": "A homeowner mounting a new thermostat on a living room wall",
    "answer": "A thermostat is only as good as the system it controls. Confirm that the new unit matches your equipment, especially on a heat pump, a multi-stage furnace, or a system that needs a C-wire. Turn off power at the breaker, photograph and label the old wiring, mount the base on level ground, and connect each wire to the correct terminal. Then configure the system type and test heat and cooling in sequence. If the display stays blank or the equipment runs in the wrong mode, turn the power off and check the connections against the manual before you try anything else.",
    "body": """
<h2>Check compatibility before you buy</h2>
<p>A thermostat is a control device, not a heater or cooler. It sends a low-voltage signal to the furnace, air handler, or heat pump. The number and type of wires matter, and so does whether the system has a heat pump, a boiler, a multi-stage furnace, or a humidifier. A smart thermostat that requires a C-wire will not work properly on a system that cannot provide one without an adapter or a power-extender kit.</p>
<p>Read the old thermostat's label and the new one's compatibility chart. Note the wire colors and the letters on the terminal block: R or Rc for power, W for heat, Y for cooling, G for fan, and C for common. A heat pump may have an O or B wire for reversing valve control. If your system uses a boiler or a proprietary control, the thermostat may need a specific model or an adapter. When the old label is missing, take a photo of the wiring and the unit and ask the manufacturer or a local technician.</p>

<h2>Turn off the power and photograph everything</h2>
<p>Turn off the furnace or air handler at the service panel, not just the thermostat. Put a note on the panel so no one restores power while you are working. If you are not sure which breaker controls the equipment, turn off the HVAC breaker and test at the old thermostat. Do not open the control board of a gas furnace unless you know what you are doing; the high-voltage side can be dangerous even when the thermostat is off.</p>
<p>Photograph the wiring before you disconnect anything. Take one wide shot showing the whole old unit and one close-up of each wire and terminal. Label every wire with tape or a marker before you move it. If a wire is bundled or the colors do not match the new manual, take a photo of the bundle and write down what goes where. If a wire is broken or the terminal is loose, stop and get help.</p>

<h2>Mount and wire the new thermostat</h2>
<p>Mount the new base on the same wall location if possible, using the old holes or new anchors. Keep it away from sunlight, drafts, and heat sources such as a lamp or television. Follow the manufacturer's mounting instructions and use the included wire labels. Connect the wires to the matching letters, not just the same color. If the new thermostat has a C-wire terminal and your system has no spare conductor, use the manufacturer's adapter or a power kit rather than stealing a wire from another circuit.</p>
<p>Secure the wires so they do not pull on the terminals. Tuck the wires into the wall gently, attach the thermostat, and check that the screen lights up. If it does not, turn the power back off and check the connections against the wiring diagram. Do not keep cycling power hoping the unit will start; a wrong connection can damage the control board.</p>

<h2>Set it up and test the system</h2>
<p>Configure the thermostat for your system type: heat pump, conventional heat and cool, or emergency heat. Set the fan mode correctly and turn off any features you do not use. Then test heating and cooling in sequence. Let the system run long enough for the equipment to start and for you to feel the air. If the heat pump goes into emergency heat unexpectedly, or the cooling runs in heat mode, turn it off and check the wiring and the configuration.</p>
<p>Check the fan, the set point, and the schedule. A thermostat that runs the fan constantly may be set to "on" instead of "auto." If you have a zoning system or a smart hub, follow that setup too. Test the settings at night and in the morning when the house is empty, and write down the temperatures you choose.</p>

<h2>Common mistakes and what they cost</h2>
<table>
<thead><tr><th>Job or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Basic thermostat purchase</td><td>$20-$100</td></tr>
<tr><td>Smart thermostat with C-wire adapter</td><td>$150-$300</td></tr>
<tr><td>Professional installation, standard</td><td>$100-$300</td></tr>
<tr><td>Wiring repair or new C-wire</td><td>$100-$400</td></tr>
<tr><td>Furnace or air handler control board</td><td>$300-$1,200</td></tr>
<tr><td>Permit or inspection, if required</td><td>$50-$300</td></tr>
<tr><td>Return visit for a miswired unit</td><td>$100-$250</td></tr>
<tr><td>Heat pump reversing valve diagnostics</td><td>$150-$500</td></tr>
</tbody>
</table>
<p>A basic thermostat is cheap, but the installation and the wiring can decide whether the job takes twenty minutes or a half day. A system that needs a new control board is no longer a thermostat job. Get the compatibility check right before you buy, because returning a thermostat does not undo a damaged board.</p>

<h2>When to call an HVAC technician</h2>
<p>Call a technician if your system uses a boiler, a proprietary control, a zoning panel, or a heat pump with a reversing valve that you cannot identify. Call an electrician if the thermostat wiring shares a box with line-voltage wiring or if you see burn marks, a melted connector, or a loose high-voltage connection. Do not open the furnace control cabinet to chase a thermostat problem unless you are trained and the power is off.</p>
<p>A thermostat that will not respond to the display, a blank screen, or a unit that triggers the wrong mode is worth a diagnosis. Sometimes the fix is a fuse, a battery, or a setting. Sometimes it is a failed control board. Let the technician test before you replace parts. If the new thermostat is incompatible, return it and buy the right model instead of adapting a system it was not designed for.</p>
""",
    "before": "Turn off the HVAC breaker and test at the old thermostat before you touch the wiring. Label every wire, and do not connect a C-wire to the wrong terminal. If you see burn marks, a melted connector, or line-voltage wiring in the same box, stop and call an electrician.",
    "faqs": [
        ("Do I need a C-wire for a smart thermostat?", "Many smart thermostats use a C-wire for steady power and do not depend on the heating cycle. Some systems can run without one, but a battery or power-extender kit may be required. Check the thermostat manual and the compatibility chart before you buy."),
        ("Can I install a thermostat myself?", "Often, yes, if you are comfortable turning off the breaker, identifying wires, and following a diagram. It becomes a professional job when the system uses a boiler, a proprietary control, a zoning panel, or a heat pump reversing valve you cannot identify."),
        ("Why is my new thermostat not working?", "Check the breaker, the battery if it has one, and the wire connections against the manual. A blank screen often means a power problem or a loose R wire. If the equipment runs in the wrong mode, the configuration or a reversing valve wiring may be wrong."),
        ("How do I know if my system is a heat pump?", "Look for a reversing valve, a heat pump pump relay, or a model number in the equipment handbook. A heat pump can move heat in both directions and usually has an O or B wire. If you are not sure, ask the manufacturer with the model number."),
    ],
    "cta_title": "Confirm the wiring, then install in order",
    "cta_text": "Compare the old label and the new manual, turn off the breaker, and photograph every terminal before you disconnect anything. If the system is a heat pump, a boiler, or a zoning setup, let the technician confirm compatibility before you mount the base.",
    "related": [
        ("How to Install a Thermostat: Complete Guide", "page35_hvac-thermostat-installation.html"),
        ("Heat Pump Repair: Sounds, Frost, and Heating Problems", "page31_hvac-heat-pump-repair.html"),
        ("HVAC Air Filter Replacement: A Simple Maintenance Routine", "page37_hvac-air-filter-replacement.html"),
        ("AC Repair: When to Call a Technician and What It Costs", "page40_hvac-ac-repair.html"),
        ("HVAC Duct Repair: Sealing Leaks and Improving Flow", "page33_hvac-duct-repair.html"),
    ],
})

PAGES.append({
    "file": "page270_mobile-mobile-repairs.html",
    "url": "page270_mobile-mobile-repairs.html",
    "title": "How to Repair a Mobile Phone: A Practical Home Guide",
    "desc": "Repair phone problems: back up first, clean the charging port, swap a battery, test the repair, and know when a screen or water-damaged phone needs a shop.",
    "h1": "How to Repair a Mobile Phone: A Practical Home Guide",
    "crumb": "Mobile Phones",
    "img": "img-mobile-phone.jpg",
    "alt": "A phone lying open on a workbench next to precision screwdrivers and a replacement battery",
    "answer": "A phone repair is worth doing when the device is recent, the part is available, and the fix is small. Back up the phone first, confirm the model and account status, and try the cheap causes: a bad cable, a lint-filled port, a drained battery, or a failing app. A battery swap is the most common home repair. A screen replacement, water damage, or a swollen battery needs the right tools, patience, and often a professional. Stop if the battery is punctured, the board is cracked, or the phone overheats after repair.",
    "body": """
<h2>Decide whether the repair is worth it</h2>
<p>A phone repair is a good deal when the device is recent, the part is available, and the fix is small. It is often a bad deal when the phone is old, the screen and battery both need work, or the water damage has reached the logic board. Compare the repair price with the cost of a replacement device and the value of your data. A repair that costs most of a new phone is not a bargain, even if it works.</p>
<p>Back up the phone before you open it. Use the manufacturer's backup tool or a cloud backup, and confirm the backup finishes. Note the phone's model, storage size, and any carrier lock or account restrictions. If you cannot erase the device or remove an account, a repair shop may decline the work. Do not pull the SIM tray or the battery cover if the phone is still under warranty or a protection plan that requires the original seals.</p>

<h2>Try the cheap fixes first</h2>
<p>A phone that will not charge is often a cable, a wall adapter, or a lint-filled port. Try a different cable and adapter, clean the port with a wooden toothpick or a soft brush, and inspect the cable for damage. A phone that shuts down randomly may have a loose battery connector or a swollen battery. Do not press on a swollen battery or keep using the phone; stop and get it assessed.</p>
<p>A phone that overheats may be a bad app, a failing battery, or a charging problem. Remove the case, let it cool, and check which app runs in the background. A phone that will not turn on may have a drained battery, a bad charge port, or a failed board. Try a longer charge with a known-good cable before you open anything. If the phone was in water, do not charge it; take it to a repair shop or follow the manufacturer's guidance.</p>

<h2>Replace a battery at home</h2>
<p>A battery replacement is the most common phone repair that a careful homeowner can attempt. You will need the correct tools for your model: a precision screwdriver, a plastic pry tool, suction cups, and the new battery. Work on a clean, well-lit surface and keep every screw in a tray or a labeled cup. Watch a video for your exact model before you start, because the layout changes between generations.</p>
<p>Power the phone off and disconnect the battery first if the design allows it. Warm the adhesive around the screen if the model uses it, then work slowly around the edges. Do not use a metal blade to pry against the screen; a slip can cut the display connector or shatter the glass. Lift the screen carefully and look for connector clips before you go further. If the battery is glued in, follow the manufacturer's adhesive strip or the model-specific method, and do not puncture it.</p>
<p>Disconnect the battery, remove the old battery, and fit the new one. Reconnect the connectors in the correct order, press the screen back into place, and test the phone before you press it down fully. Charge it, make a call, test the camera, and check that the screen and touch work. If something does not work, power off and inspect the connector before closing the phone.</p>

<h2>What phone repairs cost</h2>
<table>
<thead><tr><th>Job or part</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Battery replacement, device included</td><td>$50-$150</td></tr>
<tr><td>Charging port repair</td><td>$50-$150</td></tr>
<tr><td>Screen replacement</td><td>$100-$400</td></tr>
<tr><td>Back glass or camera lens replacement</td><td>$50-$250</td></tr>
<tr><td>Water-damage cleaning</td><td>$50-$150</td></tr>
<tr><td>Logic board repair</td><td>$150-$500+</td></tr>
<tr><td>Data recovery after a failed repair</td><td>$100-$400</td></tr>
<tr><td>Diagnostic fee</td><td>$0-$100</td></tr>
</tbody>
</table>
<p>Costs depend on the model, the part, and whether the shop tests the repair before you pay. A battery is the cheapest common job. A screen is closer to the cost of a mid-range phone on older models, and a logic board repair can approach the value of the device. Use the range to set expectations, then ask for a quote that says which part will be used.</p>

<h2>When to stop and take it to a shop</h2>
<p>Stop if you see a swollen or punctured battery, a cracked board, a phone that overheats after repair, or water damage inside the device. These are not beginner jobs, and a wrong move can make the repair more expensive or destroy the data. Take the phone to a shop that tests the repair, explains the parts, and gives you a written warranty. Ask whether the shop uses genuine parts or high-quality compatible parts, and get the warranty terms in writing.</p>
<p>If the phone is under warranty or a protection plan, check the terms before you open it. Some plans void coverage for unauthorized repairs. If the repair is not covered, compare the quote with the cost of a replacement and the value of the data. A shop that will not test the phone before or after the repair is not one you want to leave a device with.</p>
""",
    "before": "Back up the phone and note the model before you open it. Use the correct driver and pry tools, never a metal blade against the screen, and disconnect the battery before working near the display. Stop if the battery is swollen or punctured, and do not charge a phone that has been in water.",
    "faqs": [
        ("Can I replace a phone battery myself?", "Often, with the correct tools and a model-specific guide. Back up first, power the phone off, and disconnect the battery before you work near the display. A swollen or glued-in battery may need a professional, and a puncture can be a fire risk."),
        ("How much does it cost to repair a phone screen?", "Expect roughly $100-$400 depending on the model and whether the shop uses an original or compatible part. Older phones can be close to the cost of a replacement, so compare the quote with a new device and the value of your data."),
        ("What should I do with a water-damaged phone?", "Do not charge it and do not put it in rice as a first step. Power it off if it is on, keep it dry, and take it to a repair shop that can inspect the board. Speed matters, and a professional cleaning has a better chance of saving the data."),
        ("Is it worth repairing an old phone?", "It depends on the repair and the device value. A battery or charging port is usually worth it on a phone you still use. A screen, a board repair, or a device with a short remaining life may cost more than a replacement, especially if the data is backed up."),
    ],
    "cta_title": "Back up, try the cheap fix, then match the tool to the job",
    "cta_text": "Clean the port, test a different cable, and confirm the backup before you open anything. A battery swap is a reasonable first project. If the screen, the board, or the water damage is beyond a careful home repair, take the phone to a shop that tests the result and puts the warranty in writing.",
    "related": [
        ("How to Repair a Mobile Device: Complete Guide", "page264_mobile-mobile-repair.html"),
        ("How to Repair a Phone: Complete Guide", "page284_phone-phone-repair.html"),
        ("How to Repair a Phone: Screens, Batteries, and Charging", "page290_phone-phone-repairs.html"),
        ("How to Repair Electronics at Home: Safe Checks and Fixes", "page224_electronics-electronics-repair.html"),
        ("How to Repair a Computer: Complete Guide", "page244_computer-computer-repair.html"),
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
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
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
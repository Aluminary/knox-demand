"""Batch 3: rewrite four thin template blobs into real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page19-bed-bug-bites.html",
    "url": "page19-bed-bug-bites.html",
    "title": "How to Get Rid of Bed Bugs | Knox Demand",
    "desc": "Bed bug bites, how to confirm an infestation, what to wash and treat, and when to call a professional. Practical Knoxville steps, no foggers. Step by step.",
    "h1": "How to Get Rid of Bed Bugs",
    "crumb": "Pests",
    "img": "img-pest.jpg",
    "alt": "Pest control tools and supplies for a home treatment",
    "answer": "Bed bugs feed on blood and often leave bites in lines or clusters. Confirm them by inspecting seams and cracks, then clean and heat-treat what you can, and call a professional for a heavy or multi-room infestation. Do not rely on foggers.",
    "body": """
<h2>First, confirm it is bed bugs</h2>
<ul class="plain">
<li>Check mattress seams, the box spring, headboards, and nearby cracks for live bugs, eggs, shed skins, or dark specks.</li>
<li>Bites often appear in lines or clusters on exposed skin, but not everyone reacts.</li>
<li>Rule out fleas or mosquitoes: bed bugs avoid light and hide close to where you sleep.</li>
</ul>

<h2>Why they keep coming back</h2>
<ul class="plain">
<li>They hide in tiny cracks and come out at night.</li>
<li>They hitchhike in luggage, used furniture, and clothing.</li>
<li>A single treatment rarely kills all eggs and adults.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Steam cleaner or a hot dryer, plus a washer that can reach 60°C / 140°F.</li>
<li>Mattress and pillow encasements with zippers.</li>
<li>Scrub brush, vacuum with a disposable bag, plastic bags, and gloves.</li>
<li>A flashlight and a credit card to probe seams.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Inspect and photograph the spots before you move anything.</li>
<li>Strip the bed and wash bedding, curtains, and clothing hot, then dry on high heat for at least 30 minutes.</li>
<li>Vacuum seams, the frame, and the area around the bed; seal the vacuum bag and put it outside.</li>
<li>Put encasements on the mattress and box spring and leave them on.</li>
<li>Declutter the area and steam crevices, baseboards, and furniture joints.</li>
<li>Repeat the cleaning and heat cycle every 7–10 days to catch newly hatched bugs.</li>
<li>Call a professional if you see activity in multiple rooms or the bed is the center of a heavy infestation.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Step</th><th>Typical cost</th></tr>
<tr><td>Washing and drying what you own</td><td>Your normal utility cost</td></tr>
<tr><td>Encasements</td><td>$20–50 each</td></tr>
<tr><td>Professional treatment</td><td>Roughly $300–1,500+ depending on size and severity</td></tr>
</table>

<h2>Mistakes that make it worse</h2>
<ul class="plain">
<li>Using foggers or bug bombs — they scatter bugs and do not reach hidden ones.</li>
<li>Moving furniture through the house, spreading them.</li>
<li>Skipping the second treatment.</li>
<li>Throwing out the mattress without treating or encasing it.</li>
</ul>
""",
    "before": "You rent, you see activity in several rooms, or you are not comfortable with heat and heavy cleaning. A professional inspection is worth it, and your landlord may share the cost depending on your lease.",
    "faqs": [
        ("How do I know if bites are from bed bugs?", "Bed bug bites often cluster in lines or rows, but reactions vary. Confirm the insects or signs with an inspection rather than guessing."),
        ("Can I get rid of bed bugs myself?", "Mild cases can be improved with heat, cleaning, and encasements, but recurrences are common. A professional is more reliable for a full infestation."),
        ("Do bed bugs carry disease?", "They are not known to transmit disease, but bites can itch and become infected from scratching."),
        ("How long does treatment take?", "You may see activity drop within days, but a second treatment in 1–2 weeks is usually needed to catch newly hatched bugs."),
    ],
    "cta_title": "Protect the rest of the house",
    "cta_text": "Browse more pest and home maintenance guides, or check the rest of your bedroom setup.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page60_hvac-security-system.html",
    "url": "page60_hvac-security-system.html",
    "title": "Home Security System Fixes | Knox Demand",
    "desc": "Troubleshoot false alarms, dead sensors, and connectivity problems in a home security system, and learn when to call the installer. A simple diagnostic order.",
    "h1": "How to Fix a Home Security System Problem",
    "crumb": "Security",
    "img": "img-security-system.jpg",
    "alt": "Home security system keypad and control panel",
    "answer": "Most security problems are false alarms from sensor placement or dirt, low batteries, or a lost connection. Check the panel or app for the zone, replace batteries, realign motion sensors, and test in test mode before calling the installer.",
    "body": """
<h2>Start with the fault, not the guesswork</h2>
<ul class="plain">
<li>Read the panel or app message and note the zone or sensor name.</li>
<li>Check whether the alarm is armed, disarmed, or just a fault.</li>
<li>Confirm whether the monitoring center was notified.</li>
</ul>

<h2>Common causes</h2>
<ul class="plain">
<li><strong>False alarms</strong> — dust on motion sensors, pets, or a sensor pointed at a heat source.</li>
<li><strong>Low battery</strong> — many sensors chirp or show a fault before failing.</li>
<li><strong>Connection loss</strong> — Wi‑Fi, cellular, or phone line problems.</li>
<li><strong>Stuck siren</strong> — usually a stuck keypad or panel issue, not the siren itself.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>The manufacturer's app or manual, and the installer's number.</li>
<li>Fresh batteries for the sensors that use them.</li>
<li>A soft cloth and a ladder only if you are safe and comfortable.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Note the fault code or zone and disable only that zone if the system allows it.</li>
<li>Replace the battery in the sensor named in the fault.</li>
<li>Clean and realign motion detectors; keep them away from heaters, vents, and direct sun.</li>
<li>Check Wi‑Fi or cellular signal at the panel and restart the keypad if the manual allows.</li>
<li>Run a test with the monitoring center notified, then confirm the fault clears.</li>
<li>Call the installer if the same zone keeps faulting or the panel will not communicate.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Sensor battery</td><td>$5–20</td></tr>
<tr><td>Replacement sensor</td><td>$20–60</td></tr>
<tr><td>Service call or re-check</td><td>$100–200</td></tr>
</table>

<h2>When to call the installer</h2>
<ul class="plain">
<li>Repeated false alarms after cleaning and battery changes.</li>
<li>A panel that will not boot or lose connection repeatedly.</li>
<li>Any work inside the panel or on wired sensors.</li>
</ul>
""",
    "before": "You do not know the system, the panel is showing a fault you cannot read, or the monitoring center is still receiving alarms. Call the installer or your monitoring provider before changing anything else.",
    "faqs": [
        ("Why did my security system alarm with no one there?", "Usually a dirty or misaligned motion sensor, a pet, a low battery, or a connection fault. Check the zone first."),
        ("Can I reset the system myself?", "Often yes, using the keypad or app, but follow the manual and notify the monitoring center if it is monitored."),
        ("How do I stop false alarms while I travel?", "Set the system to test or vacation mode if available, and notify the monitoring center."),
        ("When is the system too old to fix?", "If the panel or communication hardware is unsupported and parts are unavailable, replacing the system may make more sense."),
    ],
    "cta_title": "Keep the system trusted",
    "cta_text": "Browse more home maintenance guides, or check the rest of your exterior and entry points.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page146_appliances-appliance-repair-guide.html",
    "url": "page146_appliances-appliance-repair-guide.html",
    "title": "How to Repair Common Home Appliances | Knox Demand",
    "desc": "The checks that save an appliance service call: power, supplies, filters, and error codes for washers, fridges, dryers, and ovens — plus repair vs replace.",
    "h1": "How to Repair Common Home Appliances",
    "crumb": "Appliances",
    "img": "img-appliance.jpg",
    "alt": "Common home appliances including a washer and refrigerator",
    "answer": "Most appliance problems start with power, a supply, a clogged filter, or a worn part. Check the simple causes first, read the error code, and decide whether the repair is worth it before calling a technician.",
    "body": """
<h2>Start with the symptom and the error code</h2>
<ul class="plain">
<li>Write down the exact error code or flashing pattern.</li>
<li>Note when it happens: start, mid-cycle, or randomly.</li>
<li>Check the manual for the code meaning before replacing parts.</li>
</ul>

<h2>Universal checks</h2>
<ul class="plain">
<li>Confirm the appliance is plugged in and the breaker or GFCI is on.</li>
<li>Check supply valves, filters, drains, and vents.</li>
<li>Unplug for a minute, then restore power and retry.</li>
</ul>

<h2>Washer and dryer</h2>
<ul class="plain">
<li>Not draining: clean the lint filter or drain pump filter and check the hose for kinks.</li>
<li>Not heating: check the breaker, then the thermal fuse or heating element if you are comfortable.</li>
<li>Not spinning: lid switch, belt, or load imbalance.</li>
</ul>

<h2>Refrigerator and oven</h2>
<ul class="plain">
<li>Not cooling: clean condenser coils, check the fan and thermostat, and confirm the door seal.</li>
<li>Not heating: check the element or igniter; gas work and sealed refrigerant lines need a pro.</li>
</ul>

<h2>Repair or replace?</h2>
<ul class="plain">
<li>Compare the repair quote to roughly half the cost of a new unit.</li>
<li>Older machines with expensive parts are often not worth it.</li>
<li>New safety features or efficiency can tip the decision.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$75–150</td></tr>
<tr><td>Common repair</td><td>$100–400</td></tr>
<tr><td>Replacement</td><td>Varies widely by appliance</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Gas appliances, sealed refrigerant lines, or electrical work inside the unit.</li>
<li>The quote is close to the cost of replacement.</li>
<li>The same fault returns after a repair.</li>
</ul>
""",
    "before": "You smell burning, see sparks, or the appliance involves gas or refrigerant. Stop and call a licensed technician — those are not DIY repairs.",
    "faqs": [
        ("My appliance stopped working — what do I check first?", "Power, the breaker or GFCI, and the supply or filter. Then read the error code."),
        ("Is it worth repairing an old appliance?", "If the quote is near half the cost of a new unit, or the unit is 10+ years old with a major part failure, replacement often makes more sense."),
        ("Can I replace a part myself?", "Only if you are comfortable unplugging the unit, following the manual, and working safely. Gas and refrigerant work should go to a technician."),
        ("Why does the technician want to replace the whole part?", "Sometimes the failed part is costly or unavailable, and a new part does not restore reliability."),
    ],
    "cta_title": "Decide repair vs replace",
    "cta_text": "Browse more appliance and home maintenance guides, or start with the simplest checks.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
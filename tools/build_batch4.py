"""Batch 4: three thin HVAC pages rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page33_hvac-duct-repair.html",
    "url": "page33_hvac-duct-repair.html",
    "title": "How to Fix HVAC Ducts and Air Flow | Knox Demand",
    "desc": "Some rooms cold or dusty? Check airflow, seal accessible duct joints with mastic, insulate runs, and know when ductwork needs a pro.",
    "h1": "How to Fix HVAC Duct Work and Poor Air Flow",
    "crumb": "HVAC",
    "img": "img-air-duct.jpg",
    "alt": "HVAC ductwork inside a home",
    "answer": "Poor airflow is often blocked vents, a dirty coil, or leaky ducts. Check the simple causes first, seal accessible joints with mastic, and call a pro for crushed, undersized, or uninsulated ductwork.",
    "body": """
<h2>Start with the symptoms</h2>
<ul class="plain">
<li>Note which rooms are weak, hot, cold, or dusty.</li>
<li>Feel air at each vent with a tissue; weak flow across the board points to the unit or filter, not one duct.</li>
<li>Check that vents and return grilles are open and not blocked by furniture.</li>
</ul>

<h2>Common causes</h2>
<ul class="plain">
<li>Closed or blocked registers and returns.</li>
<li>A dirty filter or a dirty evaporator coil.</li>
<li>Leaky or disconnected duct joints, especially in attics.</li>
<li>Uninsulated ducts in hot or cold spaces.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>A flashlight, screwdriver, and a camera phone.</li>
<li>Mastic sealant and UL-listed foil tape (not regular cloth tape).</li>
<li>Insulation material if exposed ducts need it.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Replace or clean the filter and check the coil area if you can do so safely.</li>
<li>Open all vents and clear the returns.</li>
<li>Inspect accessible duct joints and look for gaps, disconnected sections, or crushed flex duct.</li>
<li>Seal small joint leaks with mastic or foil tape; mastic is better for larger seams.</li>
<li>Insulate accessible ducts in unconditioned space.</li>
<li>Compare airflow at the vents before and after; if nothing changes, call a pro.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Filter and airflow tune-up</td><td>$0–20 DIY</td></tr>
<tr><td>Seal accessible ducts</td><td>$300–800</td></tr>
<tr><td>New or replaced duct run</td><td>$500–2,000+ depending on scope</td></tr>
</table>

<h2>When to call an HVAC pro</h2>
<ul class="plain">
<li>Crushed, collapsed, or undersized ductwork.</li>
<li>Leaks inside walls or ceiling cavities.</li>
<li>Uneven airflow that remains after sealing and filter changes.</li>
</ul>
""",
    "before": "The ducts are inside walls or ceilings, the system is still uneven after sealing, or you are not sure what the layout is. A pro can pressure-test the system and find hidden leaks.",
    "faqs": [
        ("Why is one room colder than the others?", "Often a blocked or closed vent, a leaky duct run, or an unbalanced design. Check the simple causes first."),
        ("Can I seal ducts myself?", "Small accessible joints can be sealed with mastic and foil tape. Hidden or structural work needs a pro."),
        ("Should I use regular duct tape?", "No. Use UL-listed foil tape or mastic; cloth tape dries out and leaks."),
        ("How do I know if the ductwork is the problem?", "If airflow is weak in specific rooms but fine at the unit, ducts or balancing are likely involved."),
    ],
    "cta_title": "Get consistent comfort",
    "cta_text": "Browse more HVAC and home maintenance guides, or start with the filter and vents.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page41_hvac-heat-recovery-ventilator.html",
    "url": "page41_hvac-heat-recovery-ventilator.html",
    "title": "How to Maintain an HRV Ventilator | Knox Demand",
    "desc": "How a heat recovery ventilator brings in fresh air, the filter and core maintenance it needs, and when to call a technician.",
    "h1": "How to Maintain an HRV (Heat Recovery Ventilator)",
    "crumb": "HVAC",
    "img": "img-air-vent.jpg",
    "alt": "Air vent and ventilation component in a home",
    "answer": "An HRV brings in fresh air while recovering heat from outgoing air. Keep it working by changing filters on schedule, cleaning the core and drain, and checking airflow — call a tech for core, frost, or ductwork problems.",
    "body": """
<h2>What an HRV actually does</h2>
<ul class="plain">
<li>It brings in fresh air and pushes stale air out.</li>
<li>It transfers heat from the outgoing air to the incoming air, so you lose less energy.</li>
<li>It is not a humidifier or a standard air purifier; it is ventilation.</li>
</ul>

<h2>Routine maintenance</h2>
<ul class="plain">
<li>Change or clean the filters on the schedule in the manual (often every 1–3 months).</li>
<li>Vacuum or rinse the core if the manual allows it.</li>
<li>Check the condensate drain and make sure it drains freely.</li>
<li>Confirm the fans are running and the vents are not blocked.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Find the unit and read the maintenance label or manual.</li>
<li>Turn the unit off before opening the filter compartment.</li>
<li>Remove and clean or replace the filters.</li>
<li>Vacuum the core and check the drain pan and line.</li>
<li>Restore power, run the fan, and check airflow at the vents.</li>
<li>Call a tech if you see frost, water leaks, or persistent weak airflow.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Filters</td><td>$10–30 each</td></tr>
<tr><td>Core cleaning or service</td><td>$150–350</td></tr>
<tr><td>Core or parts replacement</td><td>Varies; get a quote</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Frost buildup or blocked exhaust in cold weather.</li>
<li>Water leaks or a clogged condensate line you cannot clear.</li>
<li>Weak airflow after filters and core cleaning.</li>
</ul>
""",
    "before": "You see frost, water where it should not be, or the unit is not moving air. Those can point to a frozen or blocked core, which usually needs a technician.",
    "faqs": [
        ("How often should I change HRV filters?", "Follow the manual, but every 1–3 months is common in dusty or pet homes."),
        ("What is the difference between an HRV and an ERV?", "Both ventilate; an HRV recovers heat, while an ERV also transfers moisture. The maintenance is similar."),
        ("Why is my HRV noisy?", "Loose panels, a dirty filter, or a failing fan are common causes; check the simple items first."),
        ("Can I clean the core myself?", "Many cores are vacuumable or rinseable, but follow the manufacturer's instructions to avoid damage."),
    ],
    "cta_title": "Keep the air fresh",
    "cta_text": "Browse more HVAC and maintenance guides, or check the rest of your ventilation setup.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page62_hvac-energy-repair.html",
    "url": "page62_hvac-energy-repair.html",
    "title": "Reduce HVAC Energy Use | Knox Demand",
    "desc": "High HVAC bills often mean filters, airflow, ducts, or a thermostat issue. Check in order, then decide whether you need a tune-up or pro.",
    "h1": "How to Reduce HVAC Energy Use and Fix Common Causes",
    "crumb": "HVAC",
    "img": "img-air-conditioner.jpg",
    "alt": "Air conditioning unit and HVAC equipment",
    "answer": "A big jump in HVAC use is often a dirty filter, closed vents, leaky ducts, a bad thermostat setting, or low refrigerant. Check in that order, then book a tune-up or service if the waste continues.",
    "body": """
<h2>Check the cheap causes first</h2>
<ul class="plain">
<li>Replace a dirty filter — it is the most common cause of wasted airflow.</li>
<li>Open vents and returns; blocked vents make the system work harder.</li>
<li>Check the thermostat settings and schedule, and replace batteries if it is a programmable model.</li>
</ul>

<h2>Look for airflow and duct waste</h2>
<ul class="plain">
<li>Feel for air at vents; weak spots may mean blocked or leaky ducts.</li>
<li>Check that the outdoor unit is clear and the coil is not clogged.</li>
<li>Make sure furniture and rugs are not blocking returns.</li>
</ul>

<h2>When it is probably a service issue</h2>
<ul class="plain">
<li>The system runs longer or never reaches set temperature.</li>
<li>Ice forms on the outdoor unit or the refrigerant lines.</li>
<li>The bill stays high after filters, vents, and thermostat checks.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Change the filter and note the date.</li>
<li>Open all vents and clear returns.</li>
<li>Check the thermostat settings and schedule.</li>
<li>Inspect the outdoor unit and clear debris.</li>
<li>Seal obvious duct leaks if you can reach them safely.</li>
<li>Book a tune-up if the bill or run time does not improve.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Filter</td><td>$10–30</td></tr>
<tr><td>Maintenance tune-up</td><td>$100–200</td></tr>
<tr><td>Refrigerant or repair</td><td>$150 and up, depending on the fault</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>You suspect low refrigerant or ice buildup.</li>
<li>The system short-cycles or will not hold temperature.</li>
<li>The bill keeps rising after the simple checks.</li>
</ul>
""",
    "before": "You see ice, smell burning, or the system is not cooling at all. Turn it off if needed and call a technician — do not keep adding refrigerant or ignore ice.",
    "faqs": [
        ("Why is my HVAC bill so high all of a sudden?", "Usually a dirty filter, blocked vents, leaky ducts, a thermostat issue, or a system fault. Check in that order."),
        ("Does closing vents save money?", "Often no. It can increase pressure and waste energy; open vents and let the system balance."),
        ("How often should I get an HVAC tune-up?", "Once a year, ideally before peak cooling or heating season."),
        ("Can a bad thermostat raise bills?", "Yes. A miscalibrated or poorly placed thermostat can make the system run longer than needed."),
    ],
    "cta_title": "Stop wasting energy",
    "cta_text": "Browse more HVAC and home maintenance guides, or book a tune-up if the checks do not fix it.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
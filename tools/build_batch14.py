"""Batch 14: water heater, thermostat, air filter, vent cleaning, and plumbing services."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page56_hvac-water-heater-repair.html",
    "url": "page56_hvac-water-heater-repair.html",
    "title": "How to Repair a Water Heater | Knox Demand",
    "desc": "Water heater not heating, leaking, or making noise? Check power/energy, thermostat, pilot/igniter, and the T&P valve, and know when to call a pro.",
    "h1": "How to Repair a Water Heater",
    "crumb": "Plumbing",
    "img": "img-water-heater.jpg",
    "alt": "Water heater",
    "answer": "Most water heater problems are power, a failed heating element/thermometer, sediment, or a leaking valve. Check the simple causes first; gas, electrical, and tank work need a technician.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>No hot water</strong> — power, thermostat, element, or gas igniter.</li>
<li> **Not enough hot water** — sediment, undersized unit, or a failing element.</li>
<li><strong>Leaking</strong> — T&P valve, fittings, or the tank itself.</li>
<li><strong>Noise/strange smell</strong> — sediment, combustion, or electrical.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the power breaker and the unit's switch/plug.</li>
<li>For gas, confirm the pilot/igniter per the manual; do not open the gas circuit.</li>
<li>Check the temperature setting and reset the high-limit per the manual if safe.</li>
<li>Look for leaks at fittings and the T&P valve; shut off the supply if leaking badly.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Heating element/thermometer</strong> — a common no-hot-water cause on electric units; replace with the correct part.</li>
<li><strong>Gas igniter/flame sensor</strong> — a technician should test and replace.</li>
<li><strong>Sediment</strong> — flushing the tank can restore efficiency; heavy buildup may need professional cleaning.</li>
<li><strong>Valve/fitting leak</strong> — replace the fitting or valve; a leaking tank usually means replacement.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Element/thermostat</td><td>$150–500</td></tr>
<tr><td>Gas igniter/controls</td><td>$200–600</td></tr>
<tr><td>Tank replacement</td><td>$800–2,500+ depending on size/type</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Gas work, electrical components inside the unit, or a leaking tank.</li>
<li>No hot water after power/thermostat checks.</li>
<li>The unit is old and the repair approaches replacement cost.</li>
</ul>
""",
    "before": "You smell gas, see a major leak, or the T&P is discharging heavily. Shut off power/gas and water, then call a professional.",
    "faqs": [
        ("Why is my water heater not heating?", "Check power and the thermostat first; a failed element or gas igniter is common."),
        ("How do I know if it is sediment?", "Rumbling noise, reduced heat, or a flushed tank improving performance suggests sediment."),
        ("Can I replace the heating element myself?", "Often yes on electric units with the correct part and power off; gas units need a pro."),
        ("When should a tank be replaced?", "If it is leaking from the tank, old, or the repair approaches replacement cost."),
    ],
    "cta_title": "Get hot water back",
    "cta_text": "Browse more plumbing and HVAC guides, or check power/thermostat before calling a pro.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page35_hvac-thermostat-installation.html",
    "url": "page35_hvac-thermostat-installation.html",
    "title": "How to Install a Thermostat | Knox Demand",
    "desc": "Installing or replacing a thermostat? Turn off power, match the wires, and set it up safely — and know when a pro is needed.",
    "h1": "How to Install a Thermostat",
    "crumb": "HVAC",
    "img": "img-thermostat.jpg",
    "alt": "Thermostat",
    "answer": "Most thermostat swaps are DIY if you turn off power and match the wires. Smart thermostats may need a C-wire or professional configuration.",
    "body": """
<h2>Start with the plan</h2>
<ul class="plain">
<li><strong>Replace/upgrade</strong> — same or new thermostat type.</li>
<li><strong>Smart thermostat</strong> — app setup, scheduling, compatibility.</li>
<li><strong>No heat/cool</strong> — thermostat may be the cause, but verify the system first.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Turn off the HVAC/power at the breaker and confirm it is off.</li>
<li>Photograph the existing wiring before disconnecting.</li>
<li>Note the wire colors and the thermostat's terminal labels.</li>
<li>Check compatibility (smart thermostats may need a C-wire or adapter).</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Turn off power and remove the old thermostat carefully.</li>
<li>Label each wire, then connect to the new thermostat's matching terminals.</li>
<li>Mount the new base, level it, and attach the thermostat.</li>
<li>Restore power and test heat/cool/fan.</li>
<li>Configure settings/app and verify operation at different setpoints.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Basic thermostat</td><td>$20–100</td></tr>
<tr><td>Smart thermostat</td><td>$100–300+</td></tr>
<tr><td>Professional install</td><td>$100–300 depending on wiring/complexity</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Missing C-wire, unfamiliar wiring, or a system that needs compatibility work.</li>
<li>You are not comfortable turning off HVAC power and handling wires.</li>
<li>The thermostat replacement does not fix the heating/cooling issue.</li>
</ul>
""",
    "before": "The wiring is unfamiliar, the system has no common wire, or you cannot turn off the HVAC power safely. Call a technician.",
    "faqs": [
        ("Can I install a thermostat myself?", "Often yes with power off and matching wires; smart models may need a C-wire."),
        ("Why is my new thermostat not working?", "Check wire matching, power/breaker, and compatibility; a pro can diagnose."),
        ("Do I need a C-wire?", "Many smart thermostats do; an adapter may work, but check compatibility."),
        ("How do I know if it is the thermostat or the system?", "Switch to fan only; if the blower runs, the thermostat/power are likely okay."),
    ],
    "cta_title": "Get the thermostat set",
    "cta_text": "Browse more HVAC and home maintenance guides, or match the wires and test it.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page37_hvac-air-filter-replacement.html",
    "url": "page37_hvac-air-filter-replacement.html",
    "title": "How to Change an Air Filter | Knox Demand",
    "desc": "How to change your HVAC air filter: find it, get the right size/MERV, and set a replacement schedule that fits your home.",
    "h1": "How to Change an Air Filter",
    "crumb": "HVAC",
    "img": "img-air-filter.jpg",
    "alt": "HVAC air filter",
    "answer": "Changing an air filter is simple: turn the system off, note the size, slide in the new filter with the airflow arrow correct, and set a schedule based on pets, dust, and usage.",
    "body": """
<h2>Start with the filter</h2>
<ul class="plain">
<li><strong>Find the filter</strong> — return air grille, air handler, or blower compartment.</li>
<li><strong>Note the size</strong> — measure the frame; match the printed size.</li>
<li><strong>Check airflow arrow</strong> — it should point toward the blower/air handler.</li>
<li><strong>Choose MERV</strong> — higher filtration can restrict airflow; match the system's recommendation.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Replacement filter(s), a flashlight, and a vacuum for the slot.</li>
<li>A note of the date for your replacement schedule.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Turn the system off at the thermostat/breaker if required by the filter location.</li>
<li>Remove the old filter and vacuum dust from the slot.</li>
<li>Note the size and airflow direction before buying.</li>
<li>Install the new filter with the arrow pointing correctly.</li>
<li>Restore power and check airflow; set a reminder for replacement.</li>
</ol>

<h2>How often to change it</h2>
<ul class="plain">
<li>Every 1–3 months is typical; more often with pets, dust, or allergies.</li>
<li>Check monthly in dusty seasons or if the filter is visibly loaded.</li>
<li>Do not use a filter so restrictive it reduces airflow unless the system is designed for it.</li>
</ul>

<h2>When to call a technician</h2>
<ul class="plain">
<li>The filter slot is inaccessible or the unit needs a custom filter.</li>
<li>Persistent airflow problems after a clean filter (could be ducts/blower).</li>
<li>You need a filtration/IAQ assessment.</li>
</ul>
""",
    "before": "The filter slot is broken, the filter is oversized/forced, or you smell burning after changing it. Stop and get it checked.",
    "faqs": [
        ("How often should I change the filter?", "Every 1–3 months typically; more often with pets/dust or if visibly loaded."),
        ("Which way does the arrow point?", "Toward the blower/air handler (direction of airflow)."),
        ("Can a higher MERV hurt my system?", "Yes, if it restricts airflow; use the system's recommended rating."),
        ("What if I can't find the filter?", "Check the return grille and air handler; a pro can locate it."),
    ],
    "cta_title": "Keep airflow clean",
    "cta_text": "Browse more HVAC and maintenance guides, or check the filter size and arrow before replacing.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page39_hvac-vent-cleaning.html",
    "url": "page39_hvac-vent-cleaning.html",
    "title": "How to Clean Vents and Ducts | Knox Demand",
    "desc": "Dusty vents, weak airflow, or musty ducts? Check registers and filters first, and know when duct cleaning or a pro is warranted.",
    "h1": "How to Clean Vents and Ducts",
    "crumb": "HVAC",
    "img": "img-air-vent.jpg",
    "alt": "HVAC vent",
    "answer": "Most vent problems are dust in the registers or a clogged filter. Clean accessible registers/vents first; duct cleaning is not a fix for every airflow issue.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Dusty vents</strong> — surface dust; clean registers.</li>
<li><strong>Weak airflow</strong> — filter, ducts, dampers, or blower.</li>
<li><strong>Musty smell</strong> — moisture/mold in ducts or a source elsewhere.</li>
<li><strong>Uneven rooms</strong> — duct design, dampers, or blockages.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Replace/clean the filter first.</li>
<li>Vacuum accessible register grilles and vent covers.</li>
<li>Check that dampers/vents are open and furniture isn't blocking returns.</li>
<li>Look for obvious duct disconnects or tears in accessible areas.</li>
</ul>

<h2>Common cleaning</h2>
<ul class="plain">
<li><strong>Registers/grilles</strong> — remove, wash, and dry before refitting.</li>
<li> **Blowers/accessible ducts** — a professional with the right equipment.</li>
<li><strong>Dampers</strong> — adjust/repair if a room is starved.</li>
<li><strong>Mold/moisture</strong> — fix the source; cleaning alone won't solve it.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Register/grille cleaning</td><td>$0–50</td></tr>
<tr><td>Duct cleaning (pro)</td><td>$300–1,000+ depending on home size</td></tr>
<tr><td>Damper/duct repair</td><td>$150–800+</td></tr>
</table>

<h2>When to call a professional</h2>
<ul class="plain">
<li>Visible mold, pest debris, or a musty smell that persists.</li>
<li>Persistent weak airflow after filter/register cleaning.</li>
<li>Duct work or mold remediation is needed.</li>
</ul>
""",
    "before": "You see mold, suspect pests, or smell burning. Stop and call a professional — DIY duct cleaning can spread contaminants.",
    "faqs": [
        ("How often should ducts be cleaned?", "Not on a fixed schedule; clean when there's a problem (mold, debris, pest, or excessive dust)."),
        ("Can I clean my own vents?", "Yes for accessible registers/grilles; duct interiors need proper equipment."),
        ("Why is airflow weak in one room?", "Dampers, ducts, returns, or the blower; check vents and filters first."),
        ("Does duct cleaning fix airflow?", "Only if blockage/dust is the cause; otherwise it may be design/blower."),
    ],
    "cta_title": "Improve airflow",
    "cta_text": "Browse more HVAC and home maintenance guides, or clean the filter and accessible vents first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page59_service-plumbing-services.html",
    "url": "page59_service-plumbing-services.html",
    "title": "Plumbing Services: What to Expect | Knox Demand",
    "desc": "What Knoxville plumbing services cover, how to choose a plumber, typical costs, and which jobs are worth DIY versus calling a pro.",
    "h1": "Plumbing Services: What to Expect",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Plumbing fixtures and pipes",
    "answer": "Plumbing services cover leaks, clogs, drains, water heaters, and installations. Choose a licensed, insured plumber, get a written quote, and know which small jobs you can safely DIY.",
    "body": """
<h2>What plumbing services usually include</h2>
<ul class="plain">
<li><strong>Leak repair</strong> — faucets, supply lines, fixtures, and hidden leaks.</li>
<li><strong>Drain cleaning</strong> — snaking, hydro-jetting, and clog diagnosis.</li>
<li><strong>Water heaters</strong> — repair/replacement and installation.</li>
<li> **Fixture/installation work** — sinks, toilets, showers, and repairs.</li>
<li><strong>Emergency service</strong> — burst pipes, major leaks, and after-hours calls.</li>
</ul>

<h2>How to choose a plumber</h2>
<ul class="plain">
<li>Confirm licensing, insurance, and local experience.</li>
<li>Ask for a written scope and quote before work starts.</li>
<li>Ask what the diagnostic costs and whether it credits toward the repair.</li>
<li>Check reviews and ask for references for similar work.</li>
</ul>

<h2>Typical costs</h2>
<table>
<tr><th>Service</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$75–150</td></tr>
<tr><td>Faucet/toilet repair</td><td>$150–400</td></tr>
<tr><td>Drain cleaning</td><td>$150–500+</td></tr>
<tr><td>Water heater replacement</td><td>$800–2,500+</td></tr>
</table>

<h2>DIY vs call a pro</h2>
<ul class="plain">
<li><strong>DIY-safe:</strong> replacing a flapper, aerator, or accessible faucet parts; minor clogs with a plunger.</li>
<li> **Call a pro:</strong> gas lines, sewer lines, wall/floor leaks, water heater replacement, and anything behind finished walls.</li>
</ul>

<h2>When to call immediately</h2>
<ul class="plain">
<li>Burst pipe or uncontrolled leak — shut off water and call.</li>
<li>Sewer backup or sewage smell.</li>
<li>No water or a major water heater leak.</li>
</ul>
""",
    "before": "Water is spreading, a pipe is burst, or you smell sewage. Shut off the main water if you can and call a plumber or emergency service.",
    "faqs": [
        ("How much does a plumber cost?", "Diagnostics often $75–150; repairs vary widely; get a written quote."),
        ("Should I DIY a leak?", "Only accessible, simple fixture leaks; hidden/gas/sewer work needs a pro."),
        ("How do I find a good plumber?", "License/insurance, written quote, reviews, and references for similar work."),
        ("What counts as an emergency?", "Burst pipes, major leaks, sewer backups, and no water/sewage backups."),
    ],
    "cta_title": "Plumbing help when you need it",
    "cta_text": "Browse more plumbing guides, or use this as a checklist when calling a plumber.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
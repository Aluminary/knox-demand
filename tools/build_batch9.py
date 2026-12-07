"""Batch 9: boiler, heat pump, pool, and windows blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page27_hvac-boiler-repair.html",
    "url": "page27_hvac-boiler-repair.html",
    "title": "How to Repair a Boiler | Knox Demand",
    "desc": "No heat, pressure drops, or a boiler that keeps shutting down? Work through the safe checks, and know when a boiler job needs a pro.",
    "h1": "How to Repair a Boiler",
    "crumb": "HVAC",
    "img": "img-boiler.jpg",
    "alt": "Boiler heating equipment",
    "answer": "Boiler problems are often pressure, circulation, ignition, or controls. Check the simple items first, but do not open the combustion or gas circuit — that is a technician's job.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>No heat</strong> — power, thermostat, pressure, or ignition.</li>
<li><strong>Pressure low</strong> — a leak or expansion tank issue.</li>
<li><strong>Boiler shuts down</strong> — pressure switch, ignition, or fault code.</li>
<li><strong>Noise or leaks</strong> — pump, pipes, or a failed seal.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the thermostat and power to the boiler.</li>
<li>Read the fault code or display and note it.</li>
<li>Check the pressure reading against the manual's range.</li>
<li>Look for obvious leaks at fittings and the condensate line.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Pressure loss</strong> — find the leak; top-up only temporarily.</li>
<li><strong>Ignition/controls</strong> — a tech can test and replace the parts.</li>
<li><strong>Pump noise</strong> — bleeding or replacing the pump; often a pro.</li>
<li><strong>Condensate blockage</strong> — clear the line if accessible.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$100–150</td></tr>
<tr><td>Common parts/controls</td><td>$300–800</td></tr>
<tr><td>Heat exchanger or major repair</td><td>$1,500+; replacement may make sense</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Gas smells, CO alarms, or soot.</li>
<li>Repeated shutdowns after the simple checks.</li>
<li>Pressure keeps dropping or you cannot find the leak.</li>
</ul>
""",
    "before": "You smell gas, hear a CO alarm, or see a leak you cannot trace. Stop and call a technician or the gas utility.",
    "faqs": [
        ("Why is my boiler pressure low?", "Usually a leak or a failed expansion tank; top-ups are temporary."),
        ("Can I bleed the radiators myself?", "Yes, with a key and a towel, if you know the procedure; check pressure afterward."),
        ("Why does the boiler keep shutting down?", "Often pressure, ignition, or a fault code; a tech can read the diagnostics."),
        ("How do I know if repair or replace?", "If the quote approaches a new boiler or the heat exchanger is cracked, replacement often makes more sense."),
    ],
    "cta_title": "Get heat back safely",
    "cta_text": "Browse more HVAC and home safety guides, or call a pro if you smell gas.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page31_hvac-heat-pump-repair.html",
    "url": "page31_hvac-heat-pump-repair.html",
    "title": "How to Repair a Heat Pump | Knox Demand",
    "desc": "Heat pump not heating or cooling, icing, or odd sounds? Check airflow, thermostat, and defrost behavior, and know when to call a tech.",
    "h1": "How to Repair a Heat Pump",
    "crumb": "HVAC",
    "img": "img-heat-pump.jpg",
    "alt": "Heat pump outdoor unit",
    "answer": "Heat pump issues are often airflow, a dirty filter, thermostat settings, defrost cycling, or a refrigerant/component fault. Check the simple causes first; refrigerant work needs a tech.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Not heating</strong> — thermostat, airflow, refrigerant, or reverser valve.</li>
<li><strong>Not cooling</strong> — similar causes on the cooling cycle.</li>
<li><strong>Ice on the outdoor unit</strong> — low airflow or low refrigerant.</li>
<li><strong>Odd noise or cycling</strong> — compressor, fan, or controls.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Replace the filter and open vents.</li>
<li>Check the thermostat mode and settings (heat/cool/fan).</li>
<li>Clear debris from the outdoor unit and check the fan.</li>
<li>Confirm the breaker and any disconnect are on.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Defrost cycle</strong> — a faulty sensor or board can cause ice; a tech can test.</li>
<li><strong>Reverser valve</strong> — a common no-heat cause; replacement needs a tech.</li>
<li><strong>Fan or compressor</strong> — diagnose before replacing.</li>
<li><strong>Refrigerant</strong> — sealed-system work only.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$100–150</td></tr>
<tr><td>Common parts/airflow repair</td><td>$200–600</td></tr>
<tr><td>Compressor or refrigerant work</td><td>$1,000+ depending on the fault</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Ice that returns, or no heating after the simple checks.</li>
<li>Refrigerant, reverser valve, or compressor work.</li>
<li>Burning smell or repeated breaker trips.</li>
</ul>
""",
    "before": "You see heavy ice, smell burning, or the unit is not switching between heat and cool. Turn it off and call a technician.",
    "faqs": [
        ("Why does my heat pump heat but not cool?", "Often a reverser valve or control issue; a tech can test it."),
        ("Why is the outdoor unit iced up?", "Low airflow or low refrigerant; turn it off and get it checked."),
        ("Can I change the filter myself?", "Yes, and it is the first thing to check for airflow problems."),
        ("How do I know if it is the thermostat or the unit?", "Set the system to a different mode and see if the outdoor unit responds."),
    ],
    "cta_title": "Keep heating and cooling",
    "cta_text": "Browse more HVAC and maintenance guides, or call a tech if the simple checks fail.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page54_pool-pool-repair.html",
    "url": "page54_pool-pool-repair.html",
    "title": "How to Repair a Pool | Knox Demand",
    "desc": "Pool not circulating, leaking, or losing pressure? Check the pump, filter, valves, and water level, and know when a pool tech is needed.",
    "h1": "How to Repair a Pool",
    "crumb": "Outdoor",
    "img": "img-garden.png",
    "alt": "Outdoor pool and garden area",
    "answer": "Most pool problems are circulation, pressure, or water level. Check the pump, filter, valves, and leaks first; chemical and structural work needs a professional.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>No circulation</strong> — pump power, basket, valve, or air in the lines.</li>
<li><strong>Low pressure</strong> — dirty filter, blockage, or pump wear.</li>
<li><strong>High pressure</strong> — blocked return or a failing pump.</li>
<li><strong>Leaks or loss of water</strong> — pool, fittings, or equipment.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the water level and the pump basket.</li>
<li>Confirm the pump is powered and the valves are in the right position.</li>
<li>Clean or backwash the filter per its schedule.</li>
<li>Look for obvious leaks at fittings and the equipment pad.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Pump strainer</strong> — clean the basket; check for air leaks at the lid.</li>
<li><strong>Filter</strong> — clean or replace media; backwash as directed.</li>
<li><strong>Valves</strong> — reposition or replace a stuck valve.</li>
<li><strong>Leaks</strong> — a pro should trace structural or underground leaks.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Basket/filter/valve checks</td><td>$0–100</td></tr>
<tr><td>Pump or filter replacement</td><td>$300–1,500 depending on size</td></tr>
<tr><td>Leak detection or repair</td><td>$400–1,500+</td></tr>
</table>

<h2>When to call a pool tech</h2>
<ul class="plain">
<li>Unexplained water loss or a structural leak.</li>
<li>Pump or motor failure you cannot isolate.</li>
<li>Chemical balancing that keeps failing.</li>
</ul>
""",
    "before": "The pool is losing water quickly, the pump is burning smell, or you suspect a structural leak. Stop running the equipment and call a pro.",
    "faqs": [
        ("Why is my pool not circulating?", "Often a clogged basket, closed valve, or pump power issue; check those first."),
        ("How do I know if the filter needs cleaning?", "Pressure rises above the normal range or flow drops; clean or backwash per the manual."),
        ("Why is my pool losing water?", "Evaporation, a leak in the pool, or a leak in the equipment; test with a bucket and check fittings."),
        ("Can I fix a leak myself?", "Small fitting leaks sometimes; structural or underground leaks need a pro."),
    ],
    "cta_title": "Get the pool flowing",
    "cta_text": "Browse more outdoor and home maintenance guides, or check the pump and filter first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page62_windows-windows-repair.html",
    "url": "page62_windows-windows-repair.html",
    "title": "How to Repair Windows | Knox Demand",
    "desc": "Drafty, sticking, or fogged windows? Check seals, hinges, and tracks, and know when glass or frame work needs a pro.",
    "h1": "How to Repair Windows",
    "crumb": "Windows",
    "img": "img-front-door.jpg",
    "alt": "Window and exterior door area",
    "answer": "Most window problems are seals, hinges, tracks, or lubrication. Fogged panes usually mean a failed sealed unit and often need replacement, not a patch.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Drafty</strong> — seals, weatherstripping, or frame gaps.</li>
<li><strong>Sticking</strong> — paint, swelling, or track debris.</li>
<li><strong>Fogged between panes</strong> — failed sealed unit; usually replacement.</li>
<li><strong>Rattling or loose</strong> — hinges, hardware, or fasteners.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Screwdriver, lubricant, weatherstripping, and a utility knife.</li>
<li>Cleaner and a cloth for tracks and glass.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Clean the tracks and check for debris or paint holding the window.</li>
<li>Lubricate hinges and moving parts; tighten loose screws.</li>
<li>Replace worn weatherstripping or seals.</li>
<li>Check the frame for gaps and seal with caulk if appropriate.</li>
<li>For fogged panes, plan on replacement of the sealed unit.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Tracks, seals, hardware</td><td>$20–150</td></tr>
<tr><td>Sealed unit replacement</td><td>$300–1,000+ depending on size</td></tr>
<tr><td>Full window replacement</td><td>$500–1,500+</td></tr>
</table>

<h2>When to call a pro</h2>
<ul class="plain">
<li>Fogged sealed units or broken glass.</li>
<li>Frame rot or structural damage.</li>
<li>Large or high windows.</li>
</ul>
""",
    "before": "The glass is broken, the frame is rotting, or the window is high and unsafe to reach. Stop and call a pro.",
    "faqs": [
        ("Why is my window foggy inside?", "Usually a failed sealed unit; the seal between panes has failed."),
        ("Can I stop a drafty window with caulk?", "Small gaps yes; large leaks or failed seals need weatherstripping or replacement."),
        ("Why is my window sticking?", "Paint, swelling, or track debris; clean and lubricate first."),
        ("When should a window be replaced?", "When the seal fails, the frame is rotted, or repairs don't stop the drafts."),
    ],
    "cta_title": "Stop the drafts",
    "cta_text": "Browse more windows and exterior maintenance guides, or start with the tracks and seals.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
"""Batch 7: furnace, AC, and toilet blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page36_hvac-furnace-repair.html",
    "url": "page36_hvac-furnace-repair.html",
    "title": "How to Repair a Furnace | Knox Demand",
    "desc": "No heat, strange noise, or repeated igniter failures? Work through the safe checks, and know when a gas furnace job needs a licensed tech.",
    "h1": "How to Repair a Furnace",
    "crumb": "HVAC",
    "img": "img-furnace.jpg",
    "alt": "Furnace and heating equipment",
    "answer": "Most furnace complaints are airflow, a dirty filter, a thermostat issue, or a failed igniter/flame sensor. Gas and heat-exchanger work is not DIY — especially if you smell gas or suspect carbon monoxide.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>No heat at all</strong> — check the thermostat, breaker, and filter before parts.</li>
<li><strong>Heat runs but is weak</strong> — airflow, ducts, or a dirty filter.</li>
<li><strong>Furnace short-cycles</strong> — pressure, flame sensor, or control issue.</li>
<li><strong>Odd noise or smell</strong> — stop and investigate; gas needs a pro.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Confirm the thermostat is set to heat and the temperature is above room temp.</li>
<li>Check the furnace breaker and the power switch on the unit.</li>
<li>Replace a dirty filter; restricted airflow causes many faults.</li>
<li>Look at the flame if safe to do so — a mostly yellow flame or soot is a call-the-pro signal.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Igniter or flame sensor</strong> — a common no-heat cause; cleaning or replacing can restore ignition.</li>
<li><strong>Draft inducer or pressure switch</strong> — often a blockage or wiring issue.</li>
<li><strong>Blower</strong> — a bad blower motor or capacitor can cause weak heat or noise.</li>
<li><strong>Condensate drain</strong> — a clogged line can shut the furnace down.</li>
</ul>

<h2>Safety first</h2>
<ul class="plain">
<li>If you smell gas, leave the area and call the gas utility or emergency services.</li>
<li>Do not ignore carbon monoxide alarms; ventilate and get out if they sound.</li>
<li>Do not open the gas valve or heat exchanger.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$100–150</td></tr>
<tr><td>Igniter, flame sensor, or capacitor</td><td>$150–450</td></tr>
<tr><td>Heat exchanger or major repair</td><td>$1,000+; replace may make more sense</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Any gas smell, CO alarm, or soot.</li>
<li>Repeated ignition failures after the simple checks.</li>
<li>Heat-exchanger or cracked-metal concerns.</li>
</ul>
""",
    "before": "You smell gas, hear a loud banging, or see soot. Stop, leave the house if needed, and call the gas utility or a licensed technician.",
    "faqs": [
        ("Why does my furnace run but not heat?", "Often airflow, a flame sensor, or a control issue. Check the filter and thermostat first."),
        ("Can I replace the igniter myself?", "Sometimes, if you can safely access it and follow the manual; gas safety comes first."),
        ("How do I know if it is the furnace or the thermostat?", "Set the thermostat to fan only; if the blower runs, the thermostat and power are likely okay."),
        ("Why is my energy bill high with the furnace?", "A dirty filter, ducts, or a failing heat exchanger can waste heat; get it checked."),
    ],
    "cta_title": "Stay warm safely",
    "cta_text": "Browse more HVAC and home safety guides, or call a pro if you smell gas.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page40_hvac-ac-repair.html",
    "url": "page40_hvac-ac-repair.html",
    "title": "How to Repair an Air Conditioner | Knox Demand",
    "desc": "AC not cooling, icing, or strange noises? Check airflow, filters, and refrigerant signs, and know when a sealed-system tech is required.",
    "h1": "How to Repair an Air Conditioner",
    "crumb": "HVAC",
    "img": "img-air-conditioner.jpg",
    "alt": "Air conditioning unit",
    "answer": "Most AC problems are airflow, a dirty filter, a bad thermostat, or a refrigerant/component fault. Check the simple causes first, but do not handle refrigerant or the sealed system yourself.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Not cooling</strong> — filter, thermostat, breaker, or refrigerant.</li>
<li><strong>Ice on the unit</strong> — low airflow or low refrigerant.</li>
<li><strong>Short cycling</strong> — refrigerant, capacitor, or control issue.</li>
<li><strong>Water leak</strong> — drain line or condensate pump.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Replace the filter and open all vents.</li>
<li>Check the thermostat settings and batteries.</li>
<li>Confirm the breaker and the outdoor unit's disconnect are on.</li>
<li>Clear debris from the outdoor coil and check that the fan spins freely.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Capacitor</strong> — a common cause of a fan or compressor that won't start; replace with the correct rating.</li>
<li><strong>Refrigerant charge</strong> — only a tech should handle the sealed system.</li>
<li><strong>Condensate drain</strong> — clear the line or replace the pump.</li>
<li><strong>Contactor or board</strong> — a tech can test and replace.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$100–150</td></tr>
<tr><td>Capacitor, drain, or airflow repair</td><td>$150–500</td></tr>
<tr><td>Refrigerant or compressor work</td><td>$500–2,000+ depending on the fault</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Ice that returns after clearing, or no cooling after filter and thermostat checks.</li>
<li>Any refrigerant work or electrical component inside the unit.</li>
<li>Burning smell or a breaker that keeps tripping.</li>
</ul>
""",
    "before": "You see ice, smell burning, or the breaker keeps tripping. Turn the system off and call a technician — do not add refrigerant or keep resetting it.",
    "faqs": [
        ("Why is my AC running but not cooling?", "Usually airflow, a dirty filter, low refrigerant, or a compressor/component issue."),
        ("Can I top off the refrigerant myself?", "No. It requires gauges, training, and handling a regulated refrigerant."),
        ("Why is ice forming on the AC?", "Low airflow or low refrigerant; turn it off and get it checked so it does not damage the coil."),
        ("How often should I service an AC?", "Once a year, ideally before cooling season."),
    ],
    "cta_title": "Get cool again",
    "cta_text": "Browse more HVAC and home maintenance guides, or call a tech if the simple checks fail.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page242_toilet-toilet-repair.html",
    "url": "page242_toilet-toilet-repair.html",
    "title": "How to Repair a Toilet | Knox Demand",
    "desc": "Running toilet, weak flush, or leaks? Work through the flapper, fill valve, chain, and base — plus when a pro is the right call.",
    "h1": "How to Repair a Toilet",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "Bathroom plumbing fixtures",
    "answer": "Most toilet problems are the flapper, fill valve, chain, or a loose connection. Start there; replace parts rather than chasing leaks, and stop if the supply line or wax ring is failing.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Running constantly</strong> — flapper, chain, or fill valve.</li>
<li><strong>Weak flush</strong> — rim jets, clog, or flapper seal.</li>
<li><strong>Leak at the base</strong> — wax ring or bolts.</li>
<li><strong>Leak under the tank</strong> — supply line, tank bolts, or gasket.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Adjustable wrench, screwdrivers, sponge, bucket, and gloves.</li>
<li>Replacement flapper, fill valve, or chain as needed.</li>
<li>Towels and a small tray for water.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Turn off the supply valve and flush to drain the tank.</li>
<li>For a running toilet, lift the lid and check the flapper seating and chain length.</li>
<li>Replace the flapper if it is warped or worn; match the seat size.</li>
<li>If the fill valve is noisy or running, replace it or adjust the float.</li>
<li>Check the supply line and tank bolts for leaks; tighten gently.</li>
<li>Turn the water on and test; if it leaks at the base, the wax ring may need replacing.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Flapper or chain</td><td>$10–30</td></tr>
<tr><td>Fill valve</td><td>$20–60</td></tr>
<tr><td>Plumber visit / wax ring</td><td>$150–400 depending on the job</td></tr>
</table>

<h2>When to call a plumber</h2>
<ul class="plain">
<li>Leak at the base or a cracked bowl/tank.</li>
<li>Repeated clogs or poor flush after cleaning the rim jets.</li>
<li>You cannot stop the water or the valve is stuck.</li>
</ul>
""",
    "before": "Water is leaking under the toilet, the floor is swelling, or the bowl is cracked. Stop and call a plumber — those are not DIY fixes.",
    "faqs": [
        ("Why does my toilet keep running?", "Usually a worn flapper, a bad chain, or a fill valve issue. Check the flapper first."),
        ("How do I know if the flapper needs replacing?", "If it does not seal cleanly, is warped, or feels soft, replace it."),
        ("Can I fix a base leak myself?", "Sometimes the bolts, but a failing wax ring usually needs a plumber."),
        ("Why is my flush weak?", "Check for clogs, rim-jet buildup, and flapper seal; a hose or auger may help."),
    ],
    "cta_title": "Stop the run-off",
    "cta_text": "Browse more plumbing and home maintenance guides, or replace the part and test it.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
"""Batch 15: leaky faucet, maintenance checklist, footwear, garbage disposal, garage door."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page03-leaky-faucet.html",
    "url": "page03-leaky-faucet.html",
    "title": "How to Fix a Leaky Faucet | Knox Demand",
    "desc": "Fix a leaking faucet by type: cartridge, washer, or ceramic. Step-by-step checks, parts, costs, and when to replace the fixture.",
    "h1": "How to Fix a Leaky Faucet",
    "crumb": "Plumbing",
    "img": "img-plumbing-repair.jpg",
    "alt": "Plumbing repair",
    "answer": "Find the leak first: spout, base, or under the sink. Then match the faucet type and replace the cartridge/washer/O-ring — or replace the faucet if the body is corroded.",
    "body": """
<h2>Start with where it leaks</h2>
<ul class="plain">
<li><strong>Spout drip</strong> — cartridge, washer, or valve seat.</li>
<li> **Base leak** — O-ring, seal, or mounting.</li>
<li> **Under the sink** — supply line, connection, or drain.</li>
</ul>

<h2>Identify the faucet type</h2>
<ul class="plain">
<li><strong>Compression</strong> — washers and seats (older fixtures).</li>
<li><strong>Cartridge</strong> — single-handle; replace the cartridge.</li>
<li><strong>Ceramic disk</strong> — clean or replace the cartridge.</li>
<li><strong>Pressure balance</strong> — mixing cartridge.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Adjustable wrench, screwdrivers, replacement cartridge/washer/O-ring, towel, bucket.</li>
<li>Take a photo before disassembly and match the part at the store.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Turn off the supply valves and open the faucet to release pressure.</li>
<li>Remove the handle and retaining nut; extract the cartridge/stem.</li>
<li>Replace the worn part with the correct match.</li>
<li>Reassemble, restore water, and test for leaks.</li>
<li>If it still leaks, the faucet body/valve may need replacement.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Cartridge/washer/O-ring</td><td>$10–40</td></tr>
<tr><td>New faucet</td><td>$50–300+</td></tr>
<tr><td>Plumber</td><td>$150–350</td></tr>
</table>

<h2>When to replace instead</h2>
<ul class="plain">
<li>Corroded/cracked body or a valve that won't shut off.</li>
<li>Repair costs approaching a new faucet.</li>
</ul>
""",
    "before": "Water is leaking under the cabinet with damage, the supply line is corroded, or you cannot shut off the valve. Call a plumber.",
    "faqs": [
        ("Why does my faucet drip from the spout?", "Usually a worn cartridge, washer, or O-ring; identify the type and replace the part."),
        ("Can I fix a two-handle faucet the same way?", "No — two-handle fixtures use washers/seats, so parts differ."),
        ("How do I shut off the water if the valve is stuck?", "Do not force it; use the main shutoff or call a plumber."),
        ("Should I replace the whole faucet?", "If it is old/corroded or the repair approaches the cost of a new one."),
    ],
    "cta_title": "Stop the leak",
    "cta_text": "Browse more plumbing guides, or match the part and test the repair.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page15-checklist.html",
    "url": "page15-checklist.html",
    "title": "Home Maintenance Checklist | Knox Demand",
    "desc": "A practical home maintenance checklist by system and season: HVAC, plumbing, roof, appliances, and exterior tasks with frequency.",
    "h1": "Home Maintenance Checklist",
    "crumb": "Maintenance",
    "img": "img-home-maintenance.jpg",
    "alt": "Home maintenance",
    "answer": "Use this as a seasonal checklist: monthly filters/leaks, seasonal heating/cooling and exterior tasks, and annual inspections. Adjust to your home and climate.",
    "body": """
<h2>Monthly</h2>
<ul class="plain">
<li>Check/change the HVAC filter; check for leaks under sinks and around the water heater.</li>
<li>Test smoke/CO alarms; check GFCI/AFCI outlets where applicable.</li>
<li>Look for drafts, pests, and outdoor leaks after storms.</li>
</ul>

<h2>Seasonal</h2>
<ul class="plain">
<li><strong>Spring:</strong> roof/gutter check, exterior caulk, AC service, lawn/irrigation check.</li>
<li><strong>Summer:</strong> AC filters/vent check, patio/deck check, window sealing.</li>
<li><strong>Fall:</strong> heating service, gutters, weatherstripping, outdoor faucets/freeze prep.</li>
<li><strong>Winter:</strong> insulation/draft check, pipe freeze protection, furnace/boiler check.</li>
</ul>

<h2>Annual</h2>
<ul class="plain">
<li>Chimney/fireplace inspection, dryer vent cleaning, septic/sewer checks as applicable.</li>
<li>Appliance checks (doors, seals, hoses, vents), garage door balance/rollers.</li>
<li>Roof/flashing/foundation inspection from a safe distance.</li>
</ul>

<h2>How to use it</h2>
<ul class="plain">
<li>Put tasks on a calendar and note what you did.</li>
<li>Fix small issues before they become repairs.</li>
<li>Know when a task needs a professional (gas, electrical, structural, sewer).</li>
</ul>
""",
    "before": "You find active leaks, gas, or structural damage. Stop and call a professional — maintenance checklists don't replace emergency service.",
    "faqs": [
        ("How often should I do home maintenance?", "Monthly basics, seasonal tasks, and annual inspections; adjust to your home/climate."),
        ("What is the most important task?", "HVAC filters, leak checks, smoke/CO alarms, and fixing small leaks early."),
        ("Can I do all of this myself?", "Many tasks are DIY; gas, electrical, structural, and sewer work needs a pro."),
        ("Where should I start?", "With filters, leak checks, and alarms, then work through the seasonal list."),
    ],
    "cta_title": "Stay ahead of repairs",
    "cta_text": "Browse more maintenance guides, or use this checklist to plan the next round of tasks.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page144_footwear-footwear-repair.html",
    "url": "page144_footwear-footwear-repair.html",
    "title": "How to Repair Shoes and Boots | Knox Demand",
    "desc": "Fix common shoe and boot problems: soles, heels, stitching, and straps — and know when a cobbler is the better call.",
    "h1": "How to Repair Shoes and Boots",
    "crumb": "Footwear",
    "img": "img-shoes.jpg",
    "alt": "Shoes",
    "answer": "Most footwear repairs are soles, heels, seams, or straps. Simple stitching/strap fixes are DIY; sole replacement and structural repairs need a cobbler.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Worn sole</strong> — tread worn through; replace or resole.</li>
<li><strong>Detached heel</strong> — glue/stitch or replace the heel.</li>
<li> **Torn seam/strap** — stitch or replace the strap.</li>
<li> **Stained/leather damage** — clean/condition; deep damage needs a pro.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the construction (cement, stitch, or glued) before choosing a method.</li>
<li>Clean the area and test adhesives/stitches on a hidden spot.</li>
<li>Use the right materials for leather/mesh/suede; avoid harsh chemicals.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Strap/stitch</strong> — sew with matching thread; reinforce the area.</li>
<li><strong>Heel</strong> — replace or re-glue/stitch with the correct adhesive.</li>
<li><strong>Sole</strong> — a cobbler can reshoe; DIY patch kits are temporary.</li>
<li> **Leather care** — clean/condition and polish; do not over-wet.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Strap/stitch repair</td><td>$10–40 in supplies</td></tr>
<tr><td>Heel replacement</td><td>$20–80</td></tr>
<tr><td>Cobbler resole/repair</td><td>$40–200+ depending on shoe</td></tr>
</table>

<h2>When to use a cobbler</h2>
<ul class="plain">
<li>Sole replacement, structural repairs, or expensive shoes.</li>
<li>Leatherwork that needs proper tools/skills.</li>
<li>The repair would be close to replacing the shoe.</li>
</ul>
""",
    "before": "The shoe is structurally damaged, the sole is separated through the welt, or the repair needs specialized equipment. Take it to a cobbler.",
    "faqs": [
        ("Can I fix a loose strap myself?", "Yes, with the right thread/stitch; reinforce the area for durability."),
        ("How do I fix a detached heel?", "Re-glue/stitch with the correct adhesive; a cobbler can replace the heel."),
        ("Can I resole a shoe myself?", "DIY kits are temporary; a cobbler is better for full sole replacement."),
        ("When should I replace the shoe?", "If the structure is failing or the repair approaches replacement cost."),
    ],
    "cta_title": "Save your shoes",
    "cta_text": "Browse more personal-item repair guides, or try the strap/stitch fixes first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page322_garbage-garbage-repair.html",
    "url": "page322_garbage-garbage-repair.html",
    "title": "How to Repair a Garbage Disposal | Knox Demand",
    "desc": "Garbage disposal jammed, leaking, or not running? Turn off power, clear the obstruction, reset, and check the flange/parts — and when to replace.",
    "h1": "How to Repair a Garbage Disposal",
    "crumb": "Appliances",
    "img": "img-garbage-disposal.jpg",
    "alt": "Garbage disposal",
    "answer": "Most disposals are jammed, leaking at the flange, or have a tripped breaker/reset. Turn off power, clear the jam, reset, and check the flange/connections; replace old units.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Jam/ hums but doesn't spin</strong> — obstruction or overloaded motor.</li>
<li><strong>Not running</strong> — reset, breaker, or switch.</li>
<li><strong>Leaking</strong> — flange, drain connections, or housing.</li>
<li><strong>Leaking/ slow draining</strong> — clog or worn parts.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Turn off power at the breaker and confirm it is off.</li>
<li>Check the reset button on the unit; press and retry.</li>
<li>Use the hex wrench/ Allen key from underneath to free the jam (never hand tools inside).</li>
<li>Check for obvious leaks at the flange/drain with power off.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Jam</strong> — free the obstruction with the wrench, then test.</li>
<li><strong>Leak at flange</strong> — tighten/replace the flange gasket or bolts.</li>
<li><strong>Drain leak</strong> — tighten/replace the drain connections.</li>
<li><strong>Motor/parts failure</strong> — a technician can test; old units may be cheaper to replace.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Reset/jam clearing</td><td>$0–100</td></tr>
<tr><td>Flange/gasket/drain repair</td><td>$50–250</td></tr>
<tr><td>Replacement/install</td><td>$150–500+ depending on unit</td></tr>
</table>

<h2>When to replace or call a pro</h2>
<ul class="plain">
<li>Repeated jams, a burned-out motor, or a cracked housing.</li>
<li>Leaks you cannot trace at the flange/drain.</li>
<li>Installation under a sink or electrical work.</li>
</ul>
""",
    "before": "The unit is leaking heavily, the motor burns out repeatedly, or you smell burning. Turn it off and call a technician.",
    "faqs": [
        ("Why is my disposal humming but not spinning?", "Usually a jam; turn off power and free the obstruction with the wrench."),
        ("Can I reset it myself?", "Yes — press the reset button and restore power; if it trips again, there may be a fault."),
        ("Why is it leaking?", "Often the flange gasket or drain connections; check with power off."),
        ("When should I replace it?", "Repeated failures, a burned motor, or a cracked housing often mean replacement."),
    ],
    "cta_title": "Get the disposal working",
    "cta_text": "Browse more appliance and maintenance guides, or clear the jam and check the flange first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page58_hvac-garage-repair.html",
    "url": "page58_hvac-garage-repair.html",
    "title": "How to Repair a Garage Door | Knox Demand",
    "desc": "Garage door off track, opener not working, or a noisy door? Check the tracks, springs, sensors, and opener — and know when to call a pro.",
    "h1": "How to Repair a Garage Door",
    "crumb": "Garage",
    "img": "img-home-improvement.jpg",
    "alt": "Garage door and exterior",
    "answer": "Most garage door issues are sensors, tracks, rollers, springs, or the opener. Do the safe checks yourself; springs and cables are dangerous — call a pro.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Opener doesn't respond</strong> — power, remote, wall button, or sensors.</li>
<li> **Door won't open/close** — track, roller, spring, or obstruction.</li>
<li><strong>Off-track/ crooked</strong> — cables/springs/tracks; stop using it.</li>
<li><strong>Noise/ vibration** — rollers, hinges, or loose hardware.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the opener power, remote/battery, and wall button.</li>
<li>Confirm the safety sensors are aligned and clean.</li>
<li>Look at tracks/rollers for obvious obstructions (do not touch springs/cables).</li>
<li>Test the emergency release and manual operation per the manual.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Sensors/remote</strong> — clean/realign sensors, replace batteries, reprogram.</li>
<li> **Rollers/hinges** — lubricate/replace worn rollers and tighten hardware.</li>
<li><strong>Tracks</strong> — adjust/realign if loose; a pro for major alignment.</li>
<li><strong>Springs/cables</strong> — a technician; these are under high tension and dangerous.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Sensors/remote/hardware</td><td>$20–150</td></tr>
<tr><td>Rollers/track adjustment</td><td>$150–400</td></tr>
<tr><td>Spring/cable replacement</td><td>$200–600+</td></tr>
</table>

<h2>When to call a professional</h2>
<ul class="plain">
<li>Springs, cables, or a door that is off-track/bent.</li>
<li>The door is unbalanced or a person/child is at risk.</li>
<li>Opener/electrical work beyond basic setup.</li>
</ul>
""",
    "before": "The door is off-track, a spring is broken, or the door is trapped/unsafe. Stop using the opener and call a garage door technician.",
    "faqs": [
        ("Why won't the opener open the door?", "Check power, remote/battery, wall button, and sensor alignment first."),
        ("Can I fix a broken spring myself?", "No — springs/cables are under high tension and dangerous; use a professional."),
        ("Why is the door noisy?", "Worn rollers/hinges or loose hardware; lubricate/replace and tighten."),
        ("When should a pro repair it?", "Springs, cables, off-track doors, or any safety concern."),
    ],
    "cta_title": "Get the garage door working",
    "cta_text": "Browse more exterior and home maintenance guides, or check sensors/power before calling a pro.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
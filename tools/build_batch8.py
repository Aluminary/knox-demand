"""Batch 8: sink faucet, oven, and door blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page222_sink-sink-repair.html",
    "url": "page222_sink-sink-repair.html",
    "title": "How to Repair a Sink Faucet | Knox Demand",
    "desc": "Dripping, leaking, or loose sink faucet? Work through the cartridge, O-rings, and connections, and know when to replace the whole faucet.",
    "h1": "How to Repair a Sink Faucet",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "Kitchen sink with a faucet",
    "answer": "Most faucet leaks are a worn cartridge, O-ring, or a loose connection. Identify the faucet type, shut off the supply, and replace the part — or replace the faucet if it is older than the repair is worth.",
    "body": """
<h2>Start with the leak</h2>
<ul class="plain">
<li><strong>Drips from the spout</strong> — cartridge, washer, or valve.</li>
<li><strong>Leak at the base</strong> — O-ring, seal, or mounting.</li>
<li><strong>Leak under the sink</strong> — supply line, connection, or drain.</li>
</ul>

<h2>Identify the faucet type</h2>
<ul class="plain">
<li><strong>Compression</strong> — washers and seats; common on older faucets.</li>
<li><strong>Cartridge</strong> — a cartridge replaces; common in single-handle faucets.</li>
<li><strong>Ceramic disk</strong> — ceramic cartridges; clean or replace.</li>
<li><strong>Pressure balance</strong> — a mixing cartridge.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Adjustable wrench, screwdrivers, replaceable washer/O-ring or cartridge, and a towel.</li>
<li>Bucket and rags; take a photo before disassembly.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Turn off the supply valves under the sink and open the faucet to release pressure.</li>
<li>Remove the handle and the retaining nut; extract the cartridge or stem.</li>
<li>Take the old part to the hardware store to match, or note the model.</li>
<li>Install the new cartridge/O-ring, reassemble, and restore water.</li>
<li>Test for leaks; if it still leaks, the faucet may need replacement.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Cartridge, O-ring, washer</td><td>$10–40</td></tr>
<tr><td>New faucet</td><td>$50–300+ depending on style</td></tr>
<tr><td>Plumber</td><td>$150–350</td></tr>
</table>

<h2>When to replace instead</h2>
<ul class="plain">
<li>The faucet is corroded, cracked, or older than the part availability.</li>
<li>The leak is at the base and the seal cannot be renewed.</li>
<li>The repair costs close to a new faucet.</li>
</ul>
""",
    "before": "The leak is under the cabinet with water damage, the supply line is corroded, or you cannot shut off the valve. Call a plumber.",
    "faqs": [
        ("Why does my faucet drip from the spout?", "Usually a worn cartridge, washer, or O-ring; identify the type and replace the part."),
        ("Can I repair a two-handle faucet the same way?", "No — two-handle faucets use washers and seats, so the parts differ."),
        ("How do I shut off the water if the valve is stuck?", "Do not force it; call a plumber or use the main shutoff."),
        ("Should I replace the whole faucet?", "If it is old, corroded, or the repair approaches the cost of a new one."),
    ],
    "cta_title": "Stop the drip",
    "cta_text": "Browse more plumbing and maintenance guides, or match the part and test it.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page202_oven-oven-repair.html",
    "url": "page202_oven-oven-repair.html",
    "title": "How to Repair an Oven | Knox Demand",
    "desc": "Oven not heating, uneven bakes, or a broken door? Check power, elements, igniter, and temperature settings, and know when to call a pro.",
    "h1": "How to Repair an Oven",
    "crumb": "Appliances",
    "img": "img-appliance.jpg",
    "alt": "Kitchen appliances including an oven",
    "answer": "Most oven heating problems are a blown element, a bad igniter, a fuse, or a thermostat/control issue. Unplug or shut off the breaker first; gas and sealed components need a technician.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Not heating at all</strong> — power, fuse, breaker, or element.</li>
<li><strong>Heats unevenly</strong> — element, thermostat, or calibration.</li>
<li><strong>Not reaching temperature</strong> — sensor, control, or element.</li>
<li><strong>Won't stay on</strong> — thermal fuse, control, or wiring.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Confirm the oven is plugged in and the breaker/GFCI is on.</li>
<li>Check the oven rack and door seal for obvious issues.</li>
<li>Look at the display for error codes and consult the manual.</li>
<li>For gas, do not test the igniter or gas lines yourself.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Bake/broil element</strong> — a burned element is a common no-heat cause; replace it.</li>
<li><strong>Igniter (gas)</strong> — a tech should test and replace it.</li>
<li><strong>Thermostat/oven sensor</strong> — recalibrate or replace if faulty.</li>
<li><strong>Door hinge/lock</strong> — replace or adjust.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$75–150</td></tr>
<tr><td>Element or sensor</td><td>$100–350</td></tr>
<tr><td>Gas igniter or control board</td><td>$200–600+</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Gas oven work, ignition, or gas lines.</li>
<li>Electrical issues inside the control panel.</li>
<li>The oven heats but the thermostat is off and calibration does not fix it.</li>
</ul>
""",
    "before": "You smell burning gas, see sparks, or the oven is not closing/sealing properly. Stop and call a technician.",
    "faqs": [
        ("Why is my oven not heating?", "Check power and the breaker first; then the element (electric) or igniter (gas), usually by a tech for gas."),
        ("Can I replace an electric oven element myself?", "Often yes, after unplugging it and matching the part; follow the manual."),
        ("Why does my oven bake unevenly?", "Element, sensor, convection fan, or calibration issues; rotate pans and check the sensor."),
        ("How do I know if it is the oven or the recipe?", "Test with an independent thermometer; if the oven is off by a lot, recalibrate or repair."),
    ],
    "cta_title": "Get the oven back",
    "cta_text": "Browse more appliance and maintenance guides, or test the element/sensor and call a pro if needed.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page82_doors-doors-repair.html",
    "url": "page82_doors-doors-repair.html",
    "title": "How to Repair a Door | Knox Demand",
    "desc": "Squeaky, sticky, or misaligned door? Adjust hinges, tighten screws, clear the path, and fix the strike plate — plus when a door needs replacing.",
    "h1": "How to Repair a Door",
    "crumb": "Doors",
    "img": "img-front-door.jpg",
    "alt": "Exterior door",
    "answer": "Most door problems are loose hinges, a misaligned strike plate, or swelling. Adjust the hinges and strike plate first; replace the door only if the frame or panels are damaged.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Squeaking</strong> — hinge pins and friction.</li>
<li><strong>Sticky or dragging</strong> — swelling, sagging, or a misaligned strike.</li>
<li><strong>Won't latch</strong> — strike plate or alignment.</li>
<li><strong>Rattling</strong> — loose screws or hinges.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Screwdriver set, hammer, lubricant, sandpaper, and a pencil.</li>
<li>Replacement screws or a strike plate as needed.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Tighten the hinge screws; replace stripped screws with longer ones.</li>
<li>Lubricate the hinge pins and work the door up and down.</li>
<li>Check the gap around the door; a sagging door may need hinge shims.</li>
<li>If it won't latch, adjust the strike plate or the hinge alignment.</li>
<li>Sand lightly if swelling is the cause, and test the swing.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Lubrication / screw tightening</td><td>$0–20</td></tr>
<tr><td>Hinge or strike plate replacement</td><td>$20–80</td></tr>
<tr><td>Door or frame replacement</td><td>$200–1,000+</td></tr>
</table>

<h2>When to call a pro</h2>
<ul class="plain">
<li>A cracked frame, swollen core, or a door that no longer fits the opening.</li>
<li>Security doors or anything involving the lock mechanism.</li>
</ul>
""",
    "before": "The door is swollen beyond adjustment, the frame is cracked, or it is a security door. A repair may not hold; get it assessed.",
    "faqs": [
        ("Why does my door squeak?", "Dry hinge pins; lubricate and work the door."),
        ("How do I fix a door that won't latch?", "Adjust the strike plate or hinge alignment; check for swelling."),
        ("Can I tighten loose hinge screws myself?", "Yes, and use longer screws or toothpick/masonry filler for stripped holes."),
        ("When should a door be replaced?", "If the frame, core, or panels are damaged or the door no longer fits."),
    ],
    "cta_title": "Make the door swing smooth",
    "cta_text": "Browse more doors and home maintenance guides, or start with the hinges.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
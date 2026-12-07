"""Batch 6: refrigerator, painting, and flooring blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page194_refrigerator-refrigerator-repair-guide.html",
    "url": "page194_refrigerator-refrigerator-repair-guide.html",
    "title": "How to Repair a Refrigerator | Knox Demand",
    "desc": "Not cooling, frost, noise, or leaks? Work through the checks that matter: thermostat, coils, fan, door seal, and when a sealed-system repair is not DIY.",
    "h1": "How to Repair a Refrigerator",
    "crumb": "Appliances",
    "img": "img-refrigerator.jpg",
    "alt": "Refrigerator in a kitchen",
    "answer": "Most refrigerator problems are airflow, temperature control, or a door seal issue. Check the simple causes first, but do not open the sealed refrigerant system — that needs a technician.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Not cooling at all</strong> — check power, thermostat, and airflow before parts.</li>
<li><strong>Cooling one zone only</strong> — damper or fan issue, often a tech.</li>
<li><strong>Frost or ice</strong> — blocked airflow, a bad defrost cycle, or a door not sealing.</li>
<li><strong>Noise or leaks</strong> — fan, compressor, or water line; isolate before calling.</li>
</ul>

<h2>Universal checks</h2>
<ul class="plain">
<li>Confirm the plug, outlet, and breaker are good.</li>
<li>Check the thermostat setting and whether the display responds.</li>
<li>Clean the condenser coils and check the fan blades for obstruction.</li>
<li>Test the door seal with a piece of paper; if it pulls out easily, the seal is weak.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li>Dusty coils: clean them; airflow improves and the compressor works less.</li>
<li>Weak seal: clean the gasket and replace it if it is cracked or hardened.</li>
<li>Frozen coils: unplug and let it thaw, then check the defrost system if it returns.</li>
<li>No fan: check the fan connection and motor if you are comfortable.</li>
</ul>

<h2>Repair or replace?</h2>
<ul class="plain">
<li>Compare the quote to roughly half the cost of a new unit.</li>
<li>Older refrigerators with compressor or sealed-system work are often not worth it.</li>
<li>New energy models can offset cost over time, but do the math.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Diagnostic visit</td><td>$75–150</td></tr>
<tr><td>Common repair (seal, fan, thermostat)</td><td>$150–400</td></tr>
<tr><td>Compressor or sealed-system work</td><td>$500–1,500+</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Refrigerant, compressor, or sealed-system work.</li>
<li>Water you cannot trace to the defrost line.</li>
<li>The fridge is warm and the simple checks did not fix it.</li>
</ul>
""",
    "before": "You see ice inside the freezer, smell burning, or the compressor runs constantly. Unplug it if safe and call a technician — sealed-system work is not a DIY job.",
    "faqs": [
        ("Why is my fridge warm but the freezer cold?", "Often a airflow, damper, or fan issue. It can also be a thermostat problem; a tech can test the system."),
        ("How do I know if it is the thermostat or the compressor?", "A tech can measure values. If the compressor is running but not cooling, refrigerant or airflow is more likely."),
        ("Can I clean the coils myself?", "Yes, unplug the fridge and vacuum or brush the coils; follow the manual for access."),
        ("How long should a refrigerator last?", "Often 10–15 years with maintenance; older units with major repairs may not be worth it."),
    ],
    "cta_title": "Keep food cold",
    "cta_text": "Browse more appliance and home maintenance guides, or start with the coils and door seal.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page14-paint.html",
    "url": "page14-paint.html",
    "title": "How to Paint a Room | Knox Demand",
    "desc": "Prep, patches, primer, cut-in, and rolling a room without lap marks — plus how much paint to buy and the mistakes that show later.",
    "h1": "How to Paint a Room",
    "crumb": "Painting",
    "img": "img-home-improvement.jpg",
    "alt": "Home improvement supplies and tools",
    "answer": "A good paint job is mostly prep: clean, patch, sand, prime, and cut in before you roll. Use the right sheen, two thin coats, and let each coat dry properly.",
    "body": """
<h2>Plan the room and the paint</h2>
<ul class="plain">
<li>Measure the walls and subtract openings to estimate paint.</li>
<li>Choose a sheen: flat for ceilings and low-traffic walls, satin or semi-gloss for trim and kitchens.</li>
<li>Use the same brand and line for all coats so the color matches.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Screwdriver, drop cloths, painter's tape, spackle, sandpaper, and a putty knife.</li>
<li>Primer, paint, rollers, extension pole, brushes, and a tray.</li>
<li>Rags, gloves, and a ventilated workspace.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Remove hardware, cover surfaces, and clean the walls.</li>
<li>Patch holes, sand smooth, and prime bare patches.</li>
<li>Tape edges and cut in the corners with a brush before rolling.</li>
<li>Roll in a W pattern, then lay it off for an even finish.</li>
<li>Let the first coat dry fully, then apply a second thin coat.</li>
<li>Remove tape while the paint is slightly soft, and touch up as needed.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Paint and primer</td><td>$50–150 depending on room and brand</td></tr>
<tr><td>Supplies</td><td>$30–80</td></tr>
<tr><td>DIY labor</td><td>Your time</td></tr>
</table>

<h2>Mistakes that show later</h2>
<ul class="plain">
<li>Skipping primer on patches or new drywall.</li>
<li>Rolling too thick, which causes drips and uneven drying.</li>
<li>Cutting in after rolling, which leaves visible lines.</li>
<li>Rushing coats before the paint is dry.</li>
</ul>
""",
    "before": "The walls have water damage, mold, or structural cracks, or the ceiling is sagging. Fix the cause before painting over it.",
    "faqs": [
        ("How many coats do I need?", "Usually two, more on dark colors or bare patches; follow the paint label."),
        ("Should I paint the ceiling first?", "Yes, ceiling first, then walls, so drips do not ruin finished work."),
        ("How long should I wait between coats?", "Follow the label; most need several hours to a full day."),
        ("Do I need primer on a painted wall?", "Usually not for a similar color, but use it on patches, stains, or new drywall."),
    ],
    "cta_title": "Get a clean finish",
    "cta_text": "Browse more home improvement and maintenance guides, or start with the prep steps.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page282_flooring-flooring-repair.html",
    "url": "page282_flooring-flooring-repair.html",
    "title": "How to Repair Flooring | Knox Demand",
    "desc": "Fix squeaks, loose boards, small plank replacements, and worn areas by material — plus when a subfloor or pro is the real fix.",
    "h1": "How to Repair Flooring",
    "crumb": "Flooring",
    "img": "img-wood-floor.jpg",
    "alt": "Wood floor in a home",
    "answer": "Flooring repair depends on the material. Squeaks and loose boards can often be fixed, but water damage or a failing subfloor needs attention before new flooring goes down.",
    "body": """
<h2>Identify the material first</h2>
<ul class="plain">
<li><strong>Laminate</strong> — floating planks; replace the damaged piece if you have a spare.</li>
<li><strong>Engineered or solid wood</strong> — sanding, refinishing, or replacing boards.</li>
<li><strong>Vinyl or linoleum</strong> — tiles or planks can often be replaced.</li>
<li><strong>Tile</strong> — cracked tiles, grout, and loose adhesive.</li>
</ul>

<h2>Common problems and fixes</h2>
<ul class="plain">
<li><strong>Squeaks</strong> — often fasteners or subfloor contact; screw or brace from below.</li>
<li><strong>Loose boards</strong> — relevel or replace; check for moisture.</li>
<li><strong>Small stains or burns</strong> — fill or refinish depending on material.</li>
<li><strong>Water damage</strong> — dry, inspect the subfloor, and replace damaged material.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Find the source of the noise or movement and check for moisture.</li>
<li>For floating floors, lift the adjacent plank and replace the damaged section if possible.</li>
<li>For nail-down floors, screw or brace from below, then refill and sand.</li>
<li>Replace damaged tiles or planks with matching pieces.</li>
<li>Let the floor settle, then test for movement before walking on it.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Squeak or loose board fix</td><td>$50–200</td></tr>
<tr><td>Plank or tile replacement</td><td>$50–200 depending on material and area</td></tr>
<tr><td>Subfloor repair or refinishing</td><td>$300–1,000+</td></tr>
</table>

<h2>When to call a flooring pro</h2>
<ul class="plain">
<li>Widespread water damage or a soft, spongy subfloor.</li>
<li>Large areas that need matching and cutting.</li>
<li>Refinishing solid wood across a whole room.</li>
</ul>
""",
    "before": "The floor is soft, springs, or smells musty, or water has come from below. Fix the subfloor and leak before installing new material.",
    "faqs": [
        ("Can I fix a squeaky floor myself?", "Often yes, by securing the subfloor or adding bridging; the source matters."),
        ("How do I know if the subfloor is damaged?", "Soft spots, springiness, or moisture indicate a problem that needs attention first."),
        ("Can I replace one plank in a laminate floor?", "Usually yes if you have a matching spare and the floor is floating."),
        ("Should I refinish or replace wood flooring?", "Refinish if the surface is worn but the structure is sound; replace if the boards are damaged."),
    ],
    "cta_title": "Fix the floor, not just the symptom",
    "cta_text": "Browse more flooring and home maintenance guides, or start with the source of the problem.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
"""Batch 13: dryer, optical, clothing, and computer blobs rewritten as real guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page162_dryer-dryer-repair.html",
    "url": "page162_dryer-dryer-repair.html",
    "title": "How to Repair a Clothes Dryer | Knox Demand",
    "desc": "Dryer not heating, tumbling, or venting? Check the lint filter, vent, power, and thermal fuse, and know when a repair tech is needed.",
    "h1": "How to Repair a Clothes Dryer",
    "crumb": "Appliances",
    "img": "img-clothes-dryer.jpg",
    "alt": "Clothes dryer",
    "answer": "Most dryer problems are lint blockage, a vent issue, power, or a failed thermal fuse/heating element. Clear airflow first; gas and sealed components need a technician.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Not heating</strong> — power, thermal fuse, heating element, or gas igniter.</li>
<li><strong>Not tumbling</strong> — belt, motor, or door switch.</li>
<li><strong>Tumbling but not drying</strong> — lint/vent blockage.</li>
<li><strong>Noise or tripping breaker</strong> — drum, motor, or electrical.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Clean the lint filter and check the vent hose/outside vent for blockage.</li>
<li>Confirm the dryer is plugged in and the breaker is on.</li>
<li>Check the door switch and that the cycle starts.</li>
<li>For gas, do not test the igniter or gas line yourself.</li>
</ul>

<h2>Common repairs</h2>
<ul class="plain">
<li><strong>Vent/lint</strong> — clean the vent and duct; this fixes many drying issues.</li>
<li><strong>Thermal fuse</strong> — a common no-heat cause; replace with the correct part.</li>
<li><strong>Heating element</strong> — test/replace on electric dryers.</li>
<li><strong>Belt/motor/door switch</strong> — a tech can diagnose and replace.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Vent cleaning/lint</td><td>$0–150</td></tr>
<tr><td>Thermal fuse/element/belt</td><td>$100–400</td></tr>
<tr><td>Motor/control/gas work</td><td>$250–700+</td></tr>
</table>

<h2>When to call a technician</h2>
<ul class="plain">
<li>Gas dryer work, igniter, or gas lines.</li>
<li>Repeated breaker trips or burning smell.</li>
<li>Vent/duct work beyond a simple cleaning.</li>
</ul>
""",
    "before": "You smell burning, the dryer is very hot outside, or the breaker keeps tripping. Stop using it and call a technician.",
    "faqs": [
        ("Why is my dryer not heating?", "Check power and venting first; a thermal fuse or heating element is common on electric, igniter on gas."),
        ("How do I fix poor drying?", "Clean the lint filter and vent/duct; restricted airflow is the usual cause."),
        ("Can I replace the thermal fuse myself?", "Often yes on electric dryers with the correct part; follow the manual and safety steps."),
        ("When should a dryer be replaced?", "If the repair is close to a new dryer or the drum/motor is failing badly."),
    ],
    "cta_title": "Dry clothes again",
    "cta_text": "Browse more appliance and maintenance guides, or clean the vent and check the simple causes first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page184_optical-optical-repair.html",
    "url": "page184_optical-optical-repair.html",
    "title": "How to Repair Eyeglasses | Knox Demand",
    "desc": "Slipped frames, loose hinges, or scratched lenses? Try the safe adjustments first, and know when an optician should replace or repair the lenses.",
    "h1": "How to Repair Eyeglasses",
    "crumb": "Optical",
    "img": "img-eyeglasses.jpg",
    "alt": "Eyeglasses",
    "answer": "Most eyewear issues are loose hinges/frames, worn nose pads, or a cracked lens. Adjustments and nose pads are often DIY; lens replacement needs an optician.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Slipping/loose frames</strong> — tighteners or hinge adjustment.</li>
<li><strong>Broken hinge/temple</strong> — metal fatigue or impact.</li>
<li> **Scratched/cracked lens** — usually replacement.</li>
<li><strong>Worn nose pads</strong> — replace for comfort/fit.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check which screw/hinge is loose; use the correct small screwdriver.</li>
<li>Adjust frames gently with the lenses facing away; do not force plastic.</li>
<li>Replace nose pads if they are worn or slipping.</li>
<li>Do not bend thick/layered lenses or try to bend the frame if it is metal/spring.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Loose hinge/screw</strong> — tighten or replace the screw.</li>
<li> **Nose pads** — replace with the correct size/type.</li>
<li><strong>Frame adjustment</strong> — a professional can align frames safely.</li>
<li><strong>Lens replacement</strong> — an optician does this with the correct prescription/blank.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Screw/nose pad adjustment</td><td>$0–40</td></tr>
<tr><td>Hinge/temple repair</td><td>$20–100</td></tr>
<tr><td>Lens replacement</td><td>$50–300+ depending on prescription/type</td></tr>
</table>

<h2>When to see an optician</h2>
<ul class="plain">
<li>Cracked/scratched lenses or a prescription change.</li>
<li>Broken frame/hinge on a valuable or prescription pair.</li>
<li>You need proper alignment or lens edging.</li>
</ul>
""",
    "before": "A lens is cracked or falling out, or the frame is bent sharply. Stop wearing it and take it to an optician.",
    "faqs": [
        ("Can I fix a loose hinge myself?", "Often yes with the correct screwdriver; replace stripped screws or use a tiny thread-locker if appropriate."),
        ("Why do my glasses keep sliding?", "Loose temples, worn nose pads, or a wide frame; adjust/replace pads."),
        ("Can I polish out a scratch?", "Usually not safely; lens replacement is the reliable fix."),
        ("When should a lens be replaced?", "Cracks, deep scratches, or a prescription change."),
    ],
    "cta_title": "Get glasses straight",
    "cta_text": "Browse more personal-item repair guides, or adjust the hinges and nose pads first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page154_clothing-clothing-repair.html",
    "url": "page154_clothing-clothing-repair.html",
    "title": "How to Repair Clothing | Knox Demand",
    "desc": "Torn seam, broken zipper, or loose button? Try the safe fixes first, and know when a tailor or repair shop is the better call.",
    "h1": "How to Repair Clothing",
    "crumb": "Clothing",
    "img": "img-clothing.jpg",
    "alt": "Clothing",
    "answer": "Most clothing issues are seams, zippers, buttons, or hems. Simple stitches and button fixes are DIY; zipper replacement and tailored work need a shop.",
    "body": """
<h2>Start with the problem</h2>
<ul class="plain">
<li><strong>Torn seam</strong> — stitch or reinforce.</li>
<li><strong>Broken zipper</strong> — slider/teeth or replace the zipper.</li>
<li><strong>Loose/missing button</strong> — sew it back on.</li>
<li><strong>Ripped hem</strong> — re-stitch or patch.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Check the fabric type and whether it is knit/wovens; use the right thread.</li>
<li>For zippers, test the slider and see if teeth are missing/bent.</li>
<li>For buttons, check the shank/thread and use the right needle.</li>
<li>Test the repair before wearing/loading.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Seam</strong> — restitch with a matching thread; reinforce with a backstitch.</li>
<li><strong>Button</strong> — sew through the existing holes or add a shank.</li>
<li><strong>Zipper</strong> — replace the slider if it is the issue; full zipper replacement needs a shop.</li>
<li><strong>Hem</strong> — re-stitch or use iron-on hem tape for quick fixes.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Button/seam/hem</td><td>$0–30 in supplies</td></tr>
<tr><td>Zipper repair/replacement</td><td>$15–80</td></tr>
<tr><td>Tailor alterations</td><td>$20–100+ depending on work</td></tr>
</table>

<h2>When to use a tailor/repair shop</h2>
<ul class="plain">
<li>Zipper replacement, structured garments, or delicate fabrics.</li>
<li>Complex alterations or valuable items.</li>
<li>You need it done quickly and properly.</li>
</ul>
""",
    "before": "The zipper is jammed with fabric caught, or the garment is dry-clean-only/structured. Take it to a repair shop.",
    "faqs": [
        ("Can I fix a broken zipper myself?", "Sometimes replacing the slider; full zipper replacement usually needs a shop."),
        ("How do I reattach a button?", "Sew through the holes with matching thread; add a shank for thick fabric."),
        ("Why did my seam tear?", "Stress, worn thread, or a bad stitch; restitch and reinforce the area."),
        ("When should a tailor repair it?", "Zippers, structured garments, delicate fabrics, or complex alterations."),
    ],
    "cta_title": "Keep the clothes",
    "cta_text": "Browse more personal-item repair guides, or try the stitch/button fixes first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page244_computer-computer-repair.html",
    "url": "page244_computer-computer-repair.html",
    "title": "How to Repair a Computer | Knox Demand",
    "desc": "Slow, crashing, or won't boot? Back up first, check power/heat/storage, and know when hardware repair or replacement makes sense.",
    "h1": "How to Repair a Computer",
    "crumb": "Computer",
    "img": "img-computer.jpg",
    "alt": "Computer",
    "answer": "Most computer issues are power, heat, storage, software, or malware. Back up first; clean/dust and swap SSD/RAM are often DIY, while board-level repair needs a pro.",
    "body": """
<h2>Start with the symptom</h2>
<ul class="plain">
<li><strong>Won't boot</strong> — power, PSU, RAM, or drive.</li>
<li><strong>Slow/freezes</strong> — storage, malware, heat, or RAM.</li>
<li><strong>Noises/overheating</strong> — fans/dust or failing drive.</li>
<li><strong>Blue screens/crashes</strong> — drivers, RAM, or failing hardware.</li>
</ul>

<h2>Safe checks first</h2>
<ul class="plain">
<li>Back up important data before anything else.</li>
<li>Check power cable/outlet and the power switch.</li>
<li>Listen for drive/fan noise; check vents for dust.</li>
<li>Boot into safe mode/recovery to isolate software vs hardware.</li>
</ul>

<h2>Common fixes</h2>
<ul class="plain">
<li><strong>Storage</strong> — clean dust, replace/upgrade to an SSD, check drive health.</li>
<li><strong>RAM</strong> — reseat or add compatible memory.</li>
<li><strong>Heat</strong> — clean fans/heatsinks and replace thermal paste if comfortable.</li>
<li><strong>Software</strong> — malware scan, updates, driver/OS repair.</li>
<li><strong>Power/board</strong> — a technician can test PSU/motherboard.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Cleaning/SSD/RAM</td><td>$50–250 depending on parts</td></tr>
<tr><td>Diagnostics/repair labor</td><td>$75–200/hour</td></tr>
<tr><td>Motherboard/PSU replacement</td><td>$200–600+ depending on system</td></tr>
</table>

<h2>When to use a repair shop</h2>
<ul class="plain">
<li>No boot after basic checks, motherboard/PSU issues, or data recovery needs.</li>
<li>You are not comfortable opening the case.</li>
<li>The repair is close to replacing the machine.</li>
</ul>
""",
    "before": "There is smoke, burning smell, or the case is swollen/battery is damaged. Stop using it and get professional help.",
    "faqs": [
        ("Why is my computer slow?", "Often storage/malware/heat; check drive health, run a scan, and clean dust."),
        ("Can I replace an SSD/RAM myself?", "Usually yes if compatible and you are comfortable opening the case; back up first."),
        ("Should I repair or replace?", "If the repair is close to a new machine or data recovery is needed, decide based on value."),
        ("What if it won't boot?", "Check power, then RAM/drive; a shop can test components and recover data."),
    ],
    "cta_title": "Get the computer running",
    "cta_text": "Browse more tech and home maintenance guides, or back up and check power/heat/storage first.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
"""Batch 17: narrow-scope plumbing tips and checklist pages."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page106_plumbing-repair-plumbing-repair-tips.html",
    "url": "page106_plumbing-repair-plumbing-repair-tips.html",
    "title": "Plumbing Repair Tips: 10 Mistakes to Avoid | Knox Demand",
    "desc": "Ten plumbing repair mistakes that raise costs: ignoring small leaks, wrong parts, skipping the diagnostic, and more — with how to avoid each one.",
    "h1": "Plumbing Repair Tips: 10 Things Homeowners Get Wrong",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Plumbing repair",
    "answer": "Most plumbing repair blowups come from small decisions: ignoring a drip, forcing a valve, buying the wrong part, or skipping the diagnosis. These ten tips target those mistakes.",
    "body": """
<h2>1. Ignoring a small leak</h2>
<p>A drip that seems cheap can rot cabinet bases, soak subflooring, and feed mold. Fix or monitor it early.</p>
<h2>2. Forcing a shutoff valve</h2>
<p>Old valves snap or burst. If a valve is stuck, stop and use the main shutoff or call a plumber.</p>
<h2>3. Buying the part without matching it</h2>
<p>Cartridges, flappers, and valves vary by brand and size. Take the old part or the model number.</p>
<h2>4. Skipping the diagnostic</h2>
<p>Replacing parts blindly wastes money. A diagnosis tells you whether it is the faucet, supply, or drain.</p>
<h2>5. Using the wrong sealant</h2>
<p>Not all sealants fit every pipe or material. Use the product rated for the application.</p>
<h2>6. Over-tightening fittings</h2>
<p>More torque cracks plastic and strips threads. Snug is usually enough.</p>
<h2>7. Ignoring water pressure</h2>
<p>High pressure stresses hoses and joints. A pressure reducer may be the real fix.</p>
<h2>8. Waiting for the second leak</h2>
<p>One leak often signals a pattern. Fix the cause, not just the visible drip.</p>
<h2>9. Mixing DIY and pro work</h2>
<p>Starting a job you cannot finish can turn a small repair into a larger one.</p>
<h2>10. Not documenting the repair</h2>
<p>Photos, part numbers, and invoice details help with warranty, resale, and the next repair.</p>
""",
    "before": "If a repair keeps recurring, you are replacing parts without a diagnosis, or water is actively damaging the home, stop and call a professional.",
    "faqs": [
        ("What is the most common plumbing mistake?", "Ignoring small leaks until they become water damage."),
        ("Can a tip save me money?", "Yes—early fixes and matching parts usually cost less than emergency repairs."),
        ("Should I try every fix myself?", "No—gas, hidden leaks, and major work need a professional."),
        ("How do I avoid the wrong part?", "Match the old part or model number before buying."),
    ],
    "cta_title": "Avoid the expensive mistakes",
    "cta_text": "Browse more plumbing guides, or use these tips before your next repair.",
    "related": [("Browse all home guides", "browse.html"), ("Plumbing Repair Cost", "page116_plumbing-repair-plumbing-repair-cost.html"), ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html")],
})

PAGES.append({
    "file": "page110_plumbing-repair-plumbing-repair-checklist.html",
    "url": "page110_plumbing-repair-plumbing-repair-checklist.html",
    "title": "Plumbing Repair Checklist: Inspect Before You Start | Knox Demand",
    "desc": "A pre-repair plumbing checklist: shutoffs, supply lines, drains, water heater, toilet, and under-sink areas to inspect before work begins.",
    "h1": "Plumbing Repair Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Plumbing inspection",
    "answer": "Walk the house with this checklist before any plumbing repair: find the main shutoff, check supply lines and under-sink areas, test drains, inspect the water heater, and note toilet and vent issues.",
    "body": """
<h2>Before you start</h2>
<ul class="checklist">
<li>Locate the main water shutoff and know how to turn it.</li>
<li>Find fixture shutoffs under sinks and behind appliances.</li>
<li>Photograph the area before dismantling anything.</li>
</ul>

<h2>Supply lines and fixtures</h2>
<ul class="checklist">
<li>Check flexible hoses for bulging, corrosion, or kinks.</li>
<li>Look for moisture, staining, or paint bubbling under sinks.</li>
<li>Test faucet shutoffs and note if they stick.</li>
<li>Check the supply line connections for dampness.</li>
</ul>

<h2>Drains and waste</h2>
<ul class="checklist">
<li>Run water in each fixture and watch drainage speed.</li>
<li>Check for gurgling, smells, or slow drains.</li>
<li>Inspect visible trap and drain connections for leaks.</li>
</ul>

<h2>Water heater and appliances</h2>
<ul class="checklist">
<li>Check the heater for moisture, corrosion, and error status.</li>
<li>Look at the inlet/outlet connections and T&P area.</li>
<li>Check washing machine and dishwasher supply lines.</li>
</ul>

<h2>Toilet and vents</h2>
<ul class="checklist">
<li>Check the base, tank, and supply for leaks.</li>
<li>Note running, weak flush, or a wobbling toilet.</li>
<li>Look for ventilation issues that cause odors or slow drains.</li>
</ul>
""",
    "before": "If you find active leaking, sewage, gas, or structural damage, stop the checklist and call a professional.",
    "faqs": [
        ("What should I check first?", "The main shutoff and visible under-sink/behind-appliance connections."),
        ("How often should I use this checklist?", "Before any repair, and as a periodic walk-through once or twice a year."),
        ("What if I find a leak?", "Shut off the relevant water and call a plumber if it is hidden or active."),
        ("Does this replace a professional inspection?", "No—it is a homeowner walk-through; pros handle diagnosis and repair."),
    ],
    "cta_title": "Inspect before you repair",
    "cta_text": "Browse more plumbing guides, or run this checklist before your next job.",
    "related": [("Browse all home guides", "browse.html"), ("Plumbing Repair Tips", "page106_plumbing-repair-plumbing-repair-tips.html"), ("Plumbing Repair Cost", "page116_plumbing-repair-plumbing-repair-cost.html")],
})

PAGES.append({
    "file": "page226_sink-sink-repair-tips.html",
    "url": "page226_sink-sink-repair-tips.html",
    "title": "Sink Tips: 10 Mistakes Homeowners Make | Knox Demand",
    "desc": "Ten sink repair mistakes: ignoring drips, wrong faucet parts, skipping the shutoff, overtightening, and more—plus how to avoid each.",
    "h1": "Sink Tips: 10 Things Homeowners Get Wrong",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "Kitchen sink",
    "answer": "Sink problems usually come from a few habits: ignoring drips, guessing at parts, skipping the shutoff, and over-tightening. These ten tips target those mistakes.",
    "body": """
<h2>1. Ignoring a slow drip</h2>
<p>A small drip can soak the cabinet and floor. Catch it early.</p>
<h2>2. Guessing the faucet part</h2>
<p>Cartridges and valves vary by model. Match the old part or look up the brand.</p>
<h2>3. Skipping the shutoff</h2>
<p>Always shut off the supply before disassembly; open the faucet to release pressure.</p>
<h2>4. Overtightening connections</h2>
<p>Over-tightening cracks plastic and strips threads. Snug is enough.</p>
<h2>5. Ignoring the drain trap</h2>
<p>Many clogs and leaks live in the P-trap; clean/check it before replacing parts.</p>
<h2>6. Forgetting the supply lines</h2>
<p>Braided lines fail; inspect them and replace bulging ones.</p>
<h2>7. Using the wrong sealant</h2>
<p>Match the sealant to the pipe and material.</p>
<h2>8. Replacing the whole faucet too soon</h2>
<p>If the body is sound, a cartridge or aerator may be enough.</p>
<h2>9. Ignoring water pressure</h2>
<p>High pressure shortens hose and fitting life.</p>
<h2>10. Not testing after reassembly</h2>
<p>Run water and check for leaks before closing the cabinet.</p>
""",
    "before": "If you see active leaking, rot under the cabinet, or a cracked sink, stop and get a professional assessment.",
    "faqs": [
        ("What is the most common sink mistake?", "Ignoring small leaks until they damage the cabinet."),
        ("Can a tip prevent a bigger repair?", "Yes—early parts and leak checks usually cost less."),
        ("Should I replace the faucet or repair it?", "Repair if the body is sound; replace if corroded or old."),
        ("How do I avoid the wrong part?", "Match the old part or model number before buying."),
    ],
    "cta_title": "Avoid sink mistakes",
    "cta_text": "Browse more plumbing guides, or use these tips before your next sink repair.",
    "related": [("Browse all home guides", "browse.html"), ("Sink Repair Cost", "page236_sink-sink-repair-cost.html"), ("How to Repair a Sink Faucet", "page222_sink-sink-repair.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
"""Batch 19: narrow-scope sink and toilet checklists."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page230_sink-sink-repair-checklist.html",
    "url": "page230_sink-sink-repair-checklist.html",
    "title": "Sink Checklist: Inspect Before You Start | Knox Demand",
    "desc": "A pre-repair sink checklist: under-sink moisture, supply lines, drain trap, faucet base, shutoffs, stopper, and disposal connections.",
    "h1": "Sink Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "Kitchen sink",
    "answer": "Walk the sink area before repair: check under the cabinet for moisture, inspect supply lines and the drain trap, test the faucet base and shutoffs, and note the stopper and disposal connection.",
    "body": """
<h2>Under the cabinet</h2>
<ul class="checklist">
<li>Look for moisture, staining, or warped wood.</li>
<li>Check the supply lines for bulging, corrosion, or kinks.</li>
<li>Inspect the drain trap and connections for drips.</li>
<li>Note any loose or missing fasteners.</li>
</ul>

<h2>Faucet and base</h2>
<ul class="checklist">
<li>Check the base and spout for leaks when water runs.</li>
<li>Test the shutoffs; note if they stick or drip.</li>
<li>Inspect the aerator and handle for play.</li>
</ul>

<h2>Drain and stopper</h2>
<ul class="checklist">
<li>Run water and note drainage speed or gurgling.</li>
<li>Check the stopper and drain fitting for leaks.</li>
<li>Look for odors or slow drainage.</li>
</ul>

<h2>Disposal and extras</h2>
<ul class="checklist">
<li>Check the disposal connection and mounting if present.</li>
<li>Note water pressure or hot/cold issues.</li>
<li>Photograph the area before disassembly.</li>
</ul>
""",
    "before": "If you find active leaking, soft/rotten cabinet wood, or sewage, stop and call a professional.",
    "faqs": [
        ("What should I check first?", "Under-sink moisture and the supply lines/drain trap."),
        ("How often should I use this checklist?", "Before any sink repair, and as a periodic walk-through."),
        ("What if I find a leak?", "Shut off the supply and call a plumber if it is hidden or active."),
        ("Does this replace a pro inspection?", "No—it is a homeowner walk-through."),
    ],
    "cta_title": "Inspect before you repair",
    "cta_text": "Browse more plumbing guides, or run this checklist before your next sink job.",
    "related": [("Browse all home guides", "browse.html"), ("Sink Tips", "page226_sink-sink-repair-tips.html"), ("Sink Repair Cost", "page236_sink-sink-repair-cost.html")],
})

PAGES.append({
    "file": "page250_toilet-toilet-repair-checklist.html",
    "url": "page250_toilet-toilet-repair-checklist.html",
    "title": "Toilet Checklist: Inspect Before You Start | Knox Demand",
    "desc": "A pre-repair toilet checklist: tank parts, flapper, fill valve, chain, base leak, supply, bolts, water level, and flush performance.",
    "h1": "Toilet Checklist: What to Inspect Before You Start",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Toilet",
    "answer": "Check the toilet tank and base before repair: flapper and chain, fill valve and water level, supply connections, tank bolts, base leaks, and how the toilet flushes.",
    "body": """
<h2>Tank components</h2>
<ul class="checklist">
<li>Check the flapper for wear, warping, or sealing issues.</li>
<li>Inspect the chain for length, entanglement, or slack.</li>
<li>Check the fill valve and water level.</li>
<li>Look for condensation or leaks at the tank bolts.</li>
</ul>

<h2>Base and supply</h2>
<ul class="checklist">
<li>Check the base for leaks or movement.</li>
<li>Inspect the supply line and connection.</li>
<li>Check tank bolts for tightness/corrosion.</li>
</ul>

<h2>Performance</h2>
<ul class="checklist">
<li>Flush and note strength, reflux, or double-flush.</li>
<li>Check for running water after the fill stops.</li>
<li>Note water level and fill sound.</li>
</ul>
""",
    "before": "If the bowl is cracked, the base is leaking, or you cannot stop the water, stop and call a plumber.",
    "faqs": [
        ("What should I check first?", "The flapper, chain, and fill valve in the tank."),
        ("How often should I use this checklist?", "Before any toilet repair, and as a periodic walk-through."),
        ("What if I find a base leak?", "Treat it as a wax-ring/pro issue and call a plumber."),
        ("Does this replace a pro inspection?", "No—it is a homeowner walk-through."),
    ],
    "cta_title": "Inspect before you repair",
    "cta_text": "Browse more plumbing guides, or run this checklist before your next toilet job.",
    "related": [("Browse all home guides", "browse.html"), ("Toilet Tips", "page246_toilet-toilet-repair-tips.html"), ("Toilet Repair Cost", "page256_toilet-toilet-repair-cost.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
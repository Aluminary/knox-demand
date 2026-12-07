"""Batch 16: narrow-scope cost pages (plumbing and sink)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page116_plumbing-repair-plumbing-repair-cost.html",
    "url": "page116_plumbing-repair-plumbing-repair-cost.html",
    "title": "Plumbing Repair Cost in 2026: Real Ranges | Knox Demand",
    "desc": "What plumbing repair actually costs in 2026: faucet, drain, water heater, toilet, leak, and repipe ranges, plus Knoxville factors and how to avoid overpaying.",
    "h1": "How Much Does Plumbing Repair Cost in 2026?",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Plumbing repair",
    "answer": "Plumbing repair ranges from about $150 for a fixture part to $2,000+ for a repipe. Diagnostics often run $75–150 and get credited toward the work. Hidden water damage and emergency calls are the big cost drivers.",
    "body": """
<h2>Typical plumbing repair costs</h2>
<table>
<tr><th>Job</th><th>Typical range</th></tr>
<tr><td>Diagnostic visit</td><td>$75–150 (often credited)</td></tr>
<tr><td>Faucet repair or replacement</td><td>$150–600</td></tr>
<tr><td>Drain clog clearing</td><td>$150–500</td></tr>
<tr><td>Toilet repair</td><td>$150–400</td></tr>
<tr><td>Water heater repair/replacement</td><td>$200–2,500+</td></tr>
<tr><td>Leak detection / hidden leak</td><td>$200–800</td></tr>
<tr><td>Repipe (partial to full)</td><td>$2,000–8,000+</td></tr>
<tr><td>Emergency/after-hours call</td><td>Adds $200–500+</td></tr>
</table>

<h2>What moves the price</h2>
<ul class="plain">
<li><strong>Access:</strong> behind a wall, under a slab, or in a ceiling adds demolition and repair.</li>
<li><strong>Material:</strong> PEX vs copper, brand fixtures, and finish level.</li>
<li><strong>Scope:</strong> a part swap vs a full replacement; permits for major work.</li>
<li><strong>Timing:</strong> nights, weekends, and burst-pipe calls cost more.</li>
<li><strong>Location:</strong> Knoxville rates are typically below big-coast metros; travel and disposal add up.</li>
</ul>

<h2>How to avoid overpaying</h2>
<ul class="plain">
<li>Get two or three written quotes and compare scope, not just price.</li>
<li>Ask whether the diagnostic is credited toward the repair.</li>
<li>Confirm parts vs labor and warranties in writing.</li>
<li>Do small accessible fixes yourself only when you are confident; hidden leaks need a pro.</li>
</ul>

<h2>When the cheap fix is not cheap</h2>
<ul class="plain">
<li>Recurring clogs can mean a main-line or root issue.</li>
<li>A temporary patch on a hidden leak can turn into mold and structural damage.</li>
<li>Old systems may be cheaper to replace than to keep repairing.</li>
</ul>
""",
    "before": "If the quote is far above the range, the plumber cannot explain the scope, or you are being asked to approve demolition before a diagnosis, stop and get a second quote.",
    "faqs": [
        ("Why is plumbing repair so expensive?", "Labor, parts, access, and water damage risk; diagnostics and hidden issues drive cost."),
        ("What is the cheapest common repair?", "Fixture parts, aerators, and simple clogs are the lowest-cost fixes."),
        ("Does the diagnostic cost extra?", "Often it is a flat fee and may be credited toward the repair—ask upfront."),
        ("Should I repair or replace?", "If the repair approaches replacement cost or the system is old, replacement often makes sense."),
    ],
    "cta_title": "Plan the plumbing budget",
    "cta_text": "Browse more plumbing guides, or use these ranges when you request quotes.",
    "related": [("Browse all home guides", "browse.html"), ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html")],
})

PAGES.append({
    "file": "page236_sink-sink-repair-cost.html",
    "url": "page236_sink-sink-repair-cost.html",
    "title": "How Much Does Sink Repair Cost in 2026? | Knox Demand",
    "desc": "Sink repair costs in 2026: faucet repair/replacement, drain clogs, P-trap, supply lines, and leak fixes, with ranges and what drives the price.",
    "h1": "How Much Does Sink Repair Cost in 2026?",
    "crumb": "Plumbing",
    "img": "img-kitchen-sink.jpg",
    "alt": "Kitchen sink",
    "answer": "Sink repair usually runs $150–600. A faucet part is inexpensive, but drain work, hidden leaks, and full faucet replacement push it toward or above $600. Access and water damage are the main cost drivers.",
    "body": """
<h2>Typical sink repair costs</h2>
<table>
<tr><th>Job</th><th>Typical range</th></tr>
<tr><td>Faucet cartridge/washer repair</td><td>$100–350</td></tr>
<tr><td>Faucet replacement</td><td>$200–800+</td></tr>
<tr><td>Drain clog clearing</td><td>$150–400</td></tr>
<tr><td>P-trap/drain repair</td><td>$150–450</td></tr>
<tr><td>Supply line repair</td><td>$150–400</td></tr>
<tr><td>Leak under the sink (with water damage)</td><td>$400–2,000+</td></tr>
<tr><td>Full sink and faucet replacement</td><td>$400–1,500+</td></tr>
</table>

<h2>What moves the price</h2>
<ul class="plain">
<li><strong>Access:</strong> under-cabinet work is easier than wall or floor access.</li>
<li><strong>Fixtures:</strong> basic vs branded vs designer faucets.</li>
<li><strong>Damage:</strong> rot, water damage, or a cracked sink/countertop.</li>
<li><strong>Type:</strong> single-hole, widespread, or farmhouse sinks affect install cost.</li>
</ul>

<h2>Money-saving notes</h2>
<ul class="plain">
<li>Replace just the cartridge/washer when the faucet body is sound.</li>
<li>Get quotes for the whole job, not just the part.</li>
<li>Address small leaks early to avoid cabinet and floor damage.</li>
</ul>
""",
    "before": "If the leak is under the cabinet with active water damage, the cabinet is rotted, or the sink is cracked, stop and get a professional assessment.",
    "faqs": [
        ("What is the average sink repair cost?", "Most sink repairs run $150–600; full replacements run higher."),
        ("Is a faucet repair worth it?", "If the body is sound, yes; if it is corroded or old, replacement may be better."),
        ("Why did the cost jump?", "Access, water damage, or a full replacement rather than a part."),
        ("Can I budget for just the part?", "Plan for labor and potential water damage too, not just the part."),
    ],
    "cta_title": "Plan the sink repair",
    "cta_text": "Browse more plumbing guides, or use these ranges when you request a quote.",
    "related": [("Browse all home guides", "browse.html"), ("How to Repair a Sink Faucet", "page222_sink-sink-repair.html"), ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
EOF_MARKER = None
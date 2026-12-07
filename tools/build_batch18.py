"""Batch 18: narrow-scope toilet tips and cost pages."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page246_toilet-toilet-repair-tips.html",
    "url": "page246_toilet-toilet-repair-tips.html",
    "title": "Toilet Tips: 10 Mistakes Homeowners Make | Knox Demand",
    "desc": "Ten toilet repair mistakes: ignoring running water, wrong flapper, overtightening bolts, skipping the shutoff, and more—plus how to avoid each.",
    "h1": "Toilet Tips: 10 Things Homeowners Get Wrong",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Toilet",
    "answer": "Toilet repairs go wrong when homeowners ignore a running tank, guess at flappers, overtighten bolts, or skip the shutoff. These ten tips target those mistakes.",
    "body": """
<h2>1. Ignoring a running tank</h2>
<p>A running toilet wastes water and wears parts. Fix the flapper/chain early.</p>
<h2>2. Guessing the flapper</h2>
<p>Flappers vary by seat size and shape. Match the old one or the model.</p>
<h2>3. Overtightening tank bolts</h2>
<p>Too much torque cracks the tank or porcelain. Snug is enough.</p>
<h2>4. Skipping the shutoff</h2>
<p>Shut off the supply before working; flush to drain the tank.</p>
<h2>5. Ignoring the chain</h2>
<p>A too-long or too-short chain causes running or weak flushes.</p>
<h2>6. Replacing the whole toilet too soon</h2>
<p>If the base and tank are sound, a flapper or fill valve may fix it.</p>
<h2>7. Ignoring a leaking base</h2>
<p>A base leak often means the wax ring; that is a pro-level repair.</p>
<h2>8. Using the wrong sealant</h2>
<p>Use the plumber's sealant rated for toilet fittings.</p>
<h2>9. Not testing after reassembly</h2>
<p>Flush several times and check for leaks at the base and supply.</p>
<h2>10. Ignoring water-level settings</h2>
<p>Correct water level and fill valve adjustment prevent running and weak flushes.</p>
""",
    "before": "If the bowl is cracked, the base is leaking, or you cannot stop the water, stop and call a plumber.",
    "faqs": [
        ("What is the most common toilet mistake?", "Ignoring a running tank and wasting water/parts."),
        ("Can a tip prevent a bigger repair?", "Yes—early flapper/chain fixes are cheaper than base/wax-ring work."),
        ("Should I replace or repair?", "Repair if the tank/base are sound; replace if cracked or old."),
        ("How do I avoid the wrong flapper?", "Match the seat size/shape or the toilet model."),
    ],
    "cta_title": "Avoid toilet mistakes",
    "cta_text": "Browse more plumbing guides, or use these tips before your next toilet repair.",
    "related": [("Browse all home guides", "browse.html"), ("Toilet Repair Cost", "page256_toilet-toilet-repair-cost.html"), ("How to Repair a Toilet", "page242_toilet-toilet-repair.html")],
})

PAGES.append({
    "file": "page256_toilet-toilet-repair-cost.html",
    "url": "page256_toilet-toilet-repair-cost.html",
    "title": "How Much Does Toilet Repair Cost in 2026? | Knox Demand",
    "desc": "Toilet repair costs in 2026: flapper, fill valve, chain, base leak/wax ring, and replacement ranges, plus what drives the price.",
    "h1": "How Much Does Toilet Repair Cost in 2026?",
    "crumb": "Plumbing",
    "img": "img-plumbing.jpg",
    "alt": "Toilet",
    "answer": "Toilet repair usually runs $100–400 for parts and simple fixes. Base leaks/wax ring work and full replacement push it to $400–1,500+. Access and water damage drive cost.",
    "body": """
<h2>Typical toilet repair costs</h2>
<table>
<tr><th>Job</th><th>Typical range</th></tr>
<tr><td>Flapper/chain/fill valve adjustment</td><td>$50–250</td></tr>
<tr><td>Flapper or fill valve replacement</td><td>$100–350</td></tr>
<tr><td>Base leak / wax ring replacement</td><td>$200–800</td></tr>
<tr><td>Toilet replacement (supply included)</td><td>$300–1,500+</td></tr>
<tr><td>Emergency/after-hours</td><td>Adds $200–500+</td></tr>
</table>

<h2>What moves the price</h2>
<ul class="plain">
<li><strong>Access:</strong> tile, flooring, or a tight space adds labor.</li>
<li><strong>Type:</strong> one-piece, two-piece, smart, or designer toilets.</li>
<li><strong>Damage:</strong> cracked bowl, rotted floor, or water damage.</li>
<li><strong>Removal/disposal:</strong> old toilet removal and hauling.</li>
</ul>

<h2>Money-saving notes</h2>
<ul class="plain">
<li>Fix flapper/chain/fill issues before replacing the toilet.</li>
<li>Get quotes that include removal and disposal.</li>
<li>Address base leaks early to avoid floor damage.</li>
</ul>
""",
    "before": "If the bowl is cracked, the base is leaking heavily, or the floor is soft, stop and get a professional assessment.",
    "faqs": [
        ("What is the average toilet repair cost?", "Most repairs run $100–400; replacements run higher."),
        ("Is a running toilet cheap to fix?", "Often yes—flapper/chain/fill valve work is usually the low end."),
        ("When is replacement better?", "Cracked bowl, repeated base leaks, or repair near replacement cost."),
        ("Why did the cost jump?", "Base/wax-ring work, removal, water damage, or a full replacement."),
    ],
    "cta_title": "Plan the toilet repair",
    "cta_text": "Browse more plumbing guides, or use these ranges when you request a quote.",
    "related": [("Browse all home guides", "browse.html"), ("Toilet Tips", "page246_toilet-toilet-repair-tips.html"), ("How to Repair a Toilet", "page242_toilet-toilet-repair.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
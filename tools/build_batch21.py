"""Batch 21: hearing checklist and deck cost."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page132_hearing-hearing-repair-checklist.html",
    "url": "page132_hearing-hearing-repair-checklist.html",
    "title": "Hearing Aid Checklist: Inspect Before You Start | Knox Demand",
    "desc": "A pre-service hearing aid checklist: batteries, wax, mic/receiver openings, moisture, fit, pairing, and when to see a professional.",
    "h1": "Hearing Aid Checklist: What to Inspect Before You Start",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "Hearing aid",
    "answer": "Check the device and ears before service: battery, wax, mic/receiver openings, moisture, fit/feedback, and pairing. Sudden hearing loss or ear pain needs medical care.",
    "body": """
<h2>Device basics</h2>
<ul class="checklist">
<li>Check battery/charge and contacts.</li>
<li>Inspect for wax, debris, or damage at openings.</li>
<li>Confirm the device powers on and switches programs.</li>
</ul>

<h2>Fit and sound</h2>
<ul class="checklist">
<li>Note feedback/whistling or weak sound.</li>
<li>Check the fit/dome/mold condition.</li>
<li>Test in different settings/programs.</li>
</ul>

<h2>Pairing and care</h2>
<ul class="checklist">
<li>Re-pair with the phone/app if needed.</li>
<li>Follow drying/storage guidance after moisture.</li>
<li>Note any sudden hearing loss, pain, or drainage (seek medical care).</li>
</ul>
""",
    "before": "Sudden hearing loss, ear pain, or drainage needs medical care. Internal device work/fitting needs a hearing professional.",
    "faqs": [
        ("What should I check first?", "Battery/charge and wax at the openings."),
        ("How often should I use this checklist?", "Before service issues and as routine care."),
        ("What if I find moisture?", "Dry per the maker's guidance; persistent issues need service."),
        ("Does this replace a professional?", "No—it is a homeowner check; fitting/repair needs a professional."),
    ],
    "cta_title": "Check before service",
    "cta_text": "Browse more hearing/health guides, or run this checklist before your next appointment.",
    "related": [("Browse all home guides", "browse.html"), ("Hearing Aid Tips", "page128_hearing-hearing-repair-tips.html"), ("How to Repair a Hearing Aid", "page124_hearing-hearing-repair.html")],
})

PAGES.append({
    "file": "page136_deck-deck-repair-cost.html",
    "url": "page136_deck-deck-repair-cost.html",
    "title": "How Much Does Deck Repair Cost in 2026? | Knox Demand",
    "desc": "Deck repair costs in 2026: boards, fasteners, railings, posts, stairs, rot repair, and full replacement ranges, plus what drives price.",
    "h1": "How Much Does Deck Repair Cost in 2026?",
    "crumb": "Exterior",
    "img": "img-garden.png",
    "alt": "Deck",
    "answer": "Deck repair ranges from a few hundred for boards/fasteners to several thousand for rot/structural work. Full replacement often runs $4,000–15,000+ depending on size/material.",
    "body": """
<h2>Typical deck repair costs</h2>
<table>
<tr><th>Job</th><th>Typical range</th></tr>
<tr><td>Board/fastener repair</td><td>$200–800</td></tr>
<tr><td>Railing/hardware repair</td><td>$200–1,000</td></tr>
<tr><td>Local rot repair</td><td>$500–2,500</td></tr>
<tr><td>Structural/post/footing work</td><td>$1,500–5,000+</td></tr>
<tr><td>Full deck replacement</td><td>$4,000–15,000+</td></tr>
</table>

<h2>What moves the price</h2>
<ul class="plain">
<li><strong>Scope:</strong> local boards vs structural vs full replacement.</li>
<li><strong>Material:</strong> pressure-treated, composite, cedar.</li>
<li><strong>Access:</strong> stories, landscaping, and demolition.</li>
<li><strong>Permits/inspection:</strong> some work requires them.</li>
</ul>

<h2>Money-saving notes</h2>
<ul class="plain">
<li>Repair local rot/hardware before replacing the deck.</li>
<li>Get quotes that include disposal and inspection.</li>
<li>Fix moisture sources to stop recurrence.</li>
</ul>
""",
    "before": "If the structure is rotten, railings move, or footings are involved, stop and use a professional for assessment/repair.",
    "faqs": [
        ("What is the average deck repair cost?", "Local repairs often run $200–2,500; structural work is higher."),
        ("When is replacement better?", "When widespread rot/structural issues approach replacement cost."),
        ("Why did the cost jump?", "Structural work, material, access, or permits."),
        ("Can I budget for just boards?", "Plan for hidden rot/structural work and disposal too."),
    ],
    "cta_title": "Plan the deck repair",
    "cta_text": "Browse more exterior guides, or use these ranges when you request a quote.",
    "related": [("Browse all home guides", "browse.html"), ("Deck Repair Tips", "page126_deck-deck-repair-tips.html"), ("How to Repair a Deck", "page122_deck-deck-repair.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
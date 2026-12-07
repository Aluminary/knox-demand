"""Batch 5: unclog a sink + a real lawn guide (both were still template blobs)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page05-unclog-sink.html",
    "url": "page05-unclog-sink.html",
    "title": "How to Unclog a Sink | Knox Demand",
    "desc": "Slow or standing water in a sink? Clear the stopper, plunge, clean the trap, and snake the drain — plus when a recurring clog means a pro.",
    "h1": "How to Unclog a Sink",
    "crumb": "Plumbing",
    "img": "img-kitchen.png",
    "alt": "Kitchen sink and drain setup",
    "answer": "Most sink clogs are grease, hair, or soap scum close to the drain. Start with the stopper and a plunger, then clean the trap, and use a drain snake only as far as you can see. Avoid chemical drain cleaners as a first step. Step by step.",
    "body": """
<h2>First, what kind of clog is it?</h2>
<ul class="plain">
<li><strong>Slow draining</strong> — usually a partial buildup of grease, hair, or soap.</li>
<li><strong>Standing water</strong> — a deeper clog in the trap or branch line.</li>
<li><strong>Every drain slow</strong> — the main line or a vent problem, which needs a pro.</li>
</ul>

<h2>Common causes</h2>
<ul class="plain">
<li>Grease and fat poured down the drain.</li>
<li>Hair wrapped around the stopper or trap.</li>
<li>Soap scum and food particles.</li>
<li>Foreign objects, or tree roots in the main line.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Plunger, gloves, bucket, and a rag.</li>
<li>Bucket and wrench to remove the P-trap.</li>
<li>Drain snake or a stripped cable, if you have one.</li>
<li>Hot water and dish soap for a gentle flush.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Remove the stopper and pull out hair or debris by hand.</li>
<li>Plunge: seal the drain with the plunger and pump firmly for 20–30 seconds.</li>
<li>If water still stands, place a bucket under the P-trap, remove it, and clean the gunk out.</li>
<li>Reassemble and run hot water. If it drains, you are done.</li>
<li>For a deeper clog, feed a drain snake past the trap and work it gently until you feel resistance, then pull it back.</li>
<li>Flush with hot water and a little dish soap. Avoid repeated chemical cleaners.</li>
<li>If the clog returns quickly or multiple drains are slow, call a plumber — that points to the main line.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Step</th><th>Typical cost</th></tr>
<tr><td>Plunger and hand cleaning</td><td>$0–25</td></tr>
<tr><td>Drain snake</td><td>$25–60 or a tool you may already own</td></tr>
<tr><td>Plumber visit</td><td>$150–350 depending on the job</td></tr>
</table>

<h2>Mistakes that make it worse</h2>
<ul class="plain">
<li>Pouring chemical drain cleaner repeatedly; it can damage pipes and is dangerous to mix.</li>
<li>Using too much force on a flexible pipe.</li>
<li>Ignoring a clog that comes back in days.</li>
</ul>
""",
    "before": "Water backs up in other fixtures too, you smell sewage, or the same clog returns within days. Stop and call a plumber — that is likely a main-line or vent issue.",
    "faqs": [
        ("Why does my sink drain slowly even after cleaning?", "There may be a second clog in the branch line or a vent problem. A snake or pro can trace it."),
        ("Are chemical drain cleaners safe?", "They can damage older pipes and are hazardous to mix. Use them only as a last resort and follow the label."),
        ("Can I use a plunger on a sink?", "Yes, with a cup plunger and a good seal; a flange plunger is better for toilets."),
        ("How do I prevent clogs?", "Pour grease in the trash, use a stopper, and flush hot water and a little soap regularly."),
    ],
    "cta_title": "Keep it flowing",
    "cta_text": "Browse more plumbing and home maintenance guides, or check the rest of your drains.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page11-lawn.html",
    "url": "page11-lawn.html",
    "title": "How to Fix Common Lawn Problems | Knox Demand",
    "desc": "Diagnose bare patches, brown spots, and slow-growing grass, then fix watering, mowing, compaction, and feeding without guessing.",
    "h1": "How to Fix Common Lawn Problems",
    "crumb": "Lawn and yard",
    "img": "img-garden.png",
    "alt": "Lawn and garden area ready for yard work",
    "answer": "Most lawn problems come down to water, mowing height, soil compaction, or feeding. Match the fix to the symptom, change one thing at a time, and give it a few weeks before deciding the next step.",
    "body": """
<h2>Start by naming the symptom</h2>
<ul class="plain">
<li><strong>Brown patches</strong> — drought, grubs, dog urine, or disease.</li>
<li><strong>Bare, worn spots</strong> — traffic, poor soil, or mowing too short.</li>
<li><strong>Thick thatch</strong> — grass that is matted and water sits on top.</li>
<li><strong>Weeds taking over</strong> — thin turf and compaction usually precede them.</li>
</ul>

<h2>Fix the basics first</h2>
<ul class="plain">
<li>Mow high and keep the blade sharp; cutting too short stresses the grass.</li>
<li>Water deeply and less often, early in the day, so the root zone gets a soak.</li>
<li>Check for compaction with a screwdriver; it should push in easily.</li>
<li>Test soil before fertilizing; more is not better.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Map the problem areas and note when they appear (sun, shade, foot traffic).</li>
<li>Mow at the right height and bag or leave clippings depending on thatch.</li>
<li>Water deeply one or two times a week instead of a light daily sprinkle.</li>
<li>Aerate compacted areas, then overseed thin spots with the right grass type.</li>
<li>Apply fertilizer only after a soil test or a slow-release product at the label rate.</li>
<li>Treat weeds selectively and re-check in 2–3 weeks.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Aeration</td><td>$75–200</td></tr>
<tr><td>Overseeding</td><td>$100–300 depending on area</td></tr>
<tr><td>Fertilizer and seed</td><td>$30–150 in materials</td></tr>
</table>

<h2>When to call a lawn care pro</h2>
<ul class="plain">
<li>Grubs, disease, or a large infestation you cannot identify.</li>
<li>Bare areas that keep returning after aeration and overseeding.</li>
<li>A large yard where the time or equipment is not worth it.</li>
</ul>
""",
    "before": "You see grubs, fungal patches, or bare areas that keep spreading, or the lawn does not respond after a season of correct watering and mowing. A soil or pest check can save you from guessing.",
    "faqs": [
        ("Why is my lawn patchy even though I water it?", "Uneven watering, compaction, shade, or grubs are common. Map the spots and change one thing at a time."),
        ("How often should I water a lawn?", "Deeply and less often — roughly once or twice a week, depending on soil and weather — rather than a light daily sprinkle."),
        ("Should I mow high or low?", "Higher, with a sharp blade. Cutting too short stresses the grass and invites weeds."),
        ("How do I know if it is grubs or drought?", "Grubs often cause turf that lifts easily and birds/raccoons digging; check the soil and roots before treating."),
    ],
    "cta_title": "Build a lawn that recovers",
    "cta_text": "Browse more lawn, garden, and home maintenance guides, or start with the basics.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
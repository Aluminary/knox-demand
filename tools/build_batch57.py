"""Batch 57: finish the fabric tips, checklist, and guide pages (page88, page92, page96)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page88_fabric-fabric-repair-tips.html",
    "url": "page88_fabric-fabric-repair-tips.html",
    "title": "Fabric Tips: 10 Mistakes That Cost Homeowners Money",
    "desc": "Ten fabric mistakes that turn a small tear or stain into a costly repair, with the safe first step for each and the point to stop before you make it worse.",
    "h1": "Fabric Tips: 10 Mistakes That Cost Homeowners Money",
    "crumb": "Fabric Repair",
    "img": "img-fabric.jpg",
    "alt": "A homeowner checking a fabric care label before cleaning an upholstered chair",
    "answer": "Fabric repair rarely fails because the stitch was wrong. It fails because the wrong cleaner met the wrong fiber, or because a loose seam was loaded with thread before it was stabilized. These ten mistakes are the ones that come back as a second visit, a replaced panel, or a patch that does not match the rest of the room.",
    "body": """
<h2>Why small fabric fixes fail</h2>
<p>A torn seam is easy to make worse. Pull the thread through fabric that is still under tension and you get a wider hole. Rub a fresh stain and you spread it into a ring. Press a hot iron onto a print and you set the ink. The fix that takes ninety seconds and goes wrong is usually the one that skipped two steps: identify the fiber, then stop the damage from spreading.</p>
<p>The mistakes below are ordered from the one that costs the most to the one that costs the most time. None of them needs special equipment. Each one has a better first move, and each one is worth knowing before you touch the item.</p>

<h2>1. Using the first cleaner you find</h2>
<p>Upholstery, drapes, and clothing tolerate different chemistry. A product that lifts coffee from a cotton toss pillow can dull a linen drape or set a protein stain in wool. Read the care tag first, then test any new cleaner on a hidden seam and let it dry before you judge the result. Some dyes change color only after they dry, which is why the wait matters.</p>
<table>
<thead><tr><th>Fabric</th><th>Start with</th><th>Avoid</th></tr></thead>
<tbody>
<tr><td>Cotton</td><td>Cool water and mild detergent, blot do not rub</td><td>Hot water on unknown stains</td></tr>
<tr><td>Linen</td><td>Cool water and mild detergent, air dry flat</td><td>Scrubbing, high heat</td></tr>
<tr><td>Polyester</td><td>Warm water and mild detergent</td><td>Harsh solvents on dyed work</td></tr>
<tr><td>Wool</td><td>Cold water and wool-safe soap, no agitation</td><td>Bleach, hot water, tumble dry</td></tr>
<tr><td>Silk</td><td>Cold water and silk-specific cleaner, or dry clean</td><td>Wringing, alkaline cleaners</td></tr>
<tr><td>Leather</td><td>pH cleaner, soft cloth, conditioner after</td><td>Harsh detergent, soaking</td></tr>
<tr><td>Nylon</td><td>Cool water and mild detergent</td><td>Bleach, high heat</td></tr>
<tr><td>Acetate</td><td>Cold water, minimal agitation</td><td>Heat, strong solvents</td></tr>
<tr><td>Rayon</td><td>Cool water, hand wash or dry clean</td><td>Wringing, hot iron</td></tr>
<tr><td>Velvet</td><td>Dry clean or spot clean only</td><td>Scrubbing, crushing the pile</td></tr>
</tbody>
</table>

<h2>2. Trusting the stain over the care tag</h2>
<p>A stain tells you what went on the fabric. The care tag tells you what the fabric can survive. When those two disagree, the tag wins. A red wine spill on a silk blouse and the same spill on a cotton tote are not the same job, even though the stain looks identical. Test in a hidden spot, work from the outside of the stain inward, and stop if the color lifts.</p>

<h2>3. Washing a cover with its backing</h2>
<p>Removable slipcovers often have a separate lining, and the two pieces can shrink at different rates. Washing them together creates wrinkles and pulled seams that no amount of ironing will remove. Unpick the cover from the cushion frame, wash the shell and lining separately if the tags differ, and dry flat or on low. If the tag says dry clean, believe it on the first attempt.</p>

<h2>4. Ironing over prints, synthetics, and anything with a seam</h2>
<p>Heat is a permanent decision. Prints can crack or melt, synthetics can glaze, and an iron held too close can leave a shine that reads as damage. Use a pressing cloth, keep the iron moving, and check the care tag for the maximum heat. Steam is often safer than direct contact, but steam can also set a stain, so treat it as a tool, not a default.</p>

<h2>5. Patching before the tear is stabilized</h2>
<p>A hole with loose edges will grow if you sew straight across it. Sandwich the tear between two pieces of lightweight backing fabric, stitch around the perimeter a few times to anchor it, then work from the center out. For a visible repair on a light fabric, a matching patch in the same tone looks better than a tight whipstitch that puckers the surround.</p>

<h2>6. Reusing adhesive on upholstery</h2>
<p>Fabric glue works for small, flat, low-stress repairs. It does not bond well to a stretched seat, and it fails at the seam where the most movement happens. If the adhesive has already been applied and failed, clean the residue with the solvent the label allows, let the area dry fully, and use a proper seam repair or a professional patch. Layering glue over glue is how a chair becomes stiff and discolored.</p>

<h2>7. Storing fabric in a damp basement</h2>
<p>Mildew does not announce itself with a smell you notice immediately. It shows up as a faint musty odor, a gray haze in the seams, and a soft spot that was not there last season. Store clean, fully dry fabric in a ventilated box with a layer of breathable cotton, not a plastic bag that traps moisture. If a piece already smells, air it in shade and clean it before you store it again.</p>

<h2>8. Reaching for bleach as a first resort</h2>
<p>Bleach is one of the few cleaners that can turn a repairable item into a discard. It strips color, weakens some fibers, and leaves a yellow cast on synthetics. Try the mild option first: detergent, cool water, and time. Save bleach for white cotton and linen only, and never mix it with ammonia or other cleaners.</p>

<h2>9. Stretching a fitted cover to make it fit</h2>
<p>A fitted cover that is slightly small often has a seam problem, not a size problem. Pulling it tight across a seat frame distorts the panel and eventually splits the seam. Check the tag and the measurements, then look for a missing hook or a stretched elastic band. If the cover is truly too small, a tailor can take in the sides or the cover can be re-upholstered over the existing frame.</p>

<h2>10. Paying for a professional when a stitch would do</h2>
<p>A loose thread, a popped button, and a small tear along a seam are reasonable homeowner repairs. A pro is the better call for silk, antique pieces, structured seating, and repairs that need to disappear. When in doubt, do a test repair on a hidden area first. If the test looks clean and holds, the real repair has a good chance.</p>

<h2>When to call a professional</h2>
<ul>
<li>Silk, velvet, antique, or one-of-a-kind pieces where a visible flaw is not acceptable.</li>
<li>Seats with foam or padding that has collapsed, compressed, or smells.</li>
<li>Repairs that require reopening a seam, replacing a zipper, or reupholstering a panel.</li>
<li>Anything where the fabric is a matching set and a mismatch will be obvious.</li>
<li>Stains that have set through multiple wash cycles or that leave a ring after careful work.</li>
</ul>
<p>Bring the item, the care tag, and a photo of the damage in good light. A technician who can see the fiber and the failure mode gives you a real quote instead of a range.</p>
""",
    "faqs": [
        ("What is the safest first cleaner for an unknown fabric?", "Mild detergent and cool water, applied to a hidden seam first. Test for color change, let it dry, and only then treat the stain. If the tag says dry clean, use that option."),
        ("Can I fix a tear in a fitted sheet myself?", "Yes, if the tear is small and along a seam. Stabilize the edges, baste a backing patch behind the tear, and sew a seam that follows the original line. Replace the sheet if the fabric is thin or the tear is near a corner."),
        ("How do I stop a stain from spreading?", "Blot from the outside inward with a clean cloth, use the least wet option that will lift the substance, and do not rub. Work in small sections and let each area dry before the next."),
        ("When is a patch not worth it?", "When the fabric is thin, the area stretches constantly, or the patch would be the first thing anyone sees. In those cases a professional repair or a new piece is often the better spend."),
    ],
    "before": "Work in a ventilated area, keep the item off direct heat while you test cleaners, and have a hidden seam or scrap of the same fabric to test on first.",
    "cta_title": "Get a second opinion before the second visit",
    "cta_text": "Send a clear photo, the care tag, and what you have already tried. That is usually enough to tell a quick stitch from a real repair.",
    "related": [
        ("Repair Fabric Before a Tear Turns Into a Hole in Knoxville", "page174_fabric-fabric-repair.html"),
        ("Clothing Repair: Fix the Button, the Seam, and the Hem", "page160_clothing-clothing-repairs.html"),
        ("Prepare Clothes for Dry Cleaning and Get Better Results", "page104_dry-cleaning-dry-cleaning.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
    ],
})

PAGES.append({
    "file": "page92_fabric-fabric-repair-checklist.html",
    "url": "page92_fabric-fabric-repair-checklist.html",
    "title": "Fabric Checklist: What to Inspect Before You Start",
    "desc": "A ten-point inspection for fabric repairs: fiber, damage, colorfastness, seams, tools, and what to record before you stitch, patch, or call a professional.",
    "h1": "Fabric Checklist: What to Inspect Before You Start",
    "crumb": "Fabric Repair",
    "img": "img-fabric.jpg",
    "alt": "A close-up of a fabric seam being inspected before a repair",
    "answer": "Most fabric repairs go wrong in the first ten minutes, before the needle moves. Identify the fiber, map the damage, test colorfastness in a hidden spot, and check what the seams and backing are doing. This checklist turns a vague repair into a specific one and tells you when the right answer is to stop.",
    "body": """
<h2>Why the inspection comes first</h2>
<p>A repair plan is only as good as the diagnosis behind it. The same tear in cotton canvas and in silk calls for different thread, different backing, and a different honest answer about whether to attempt it at all. Ten minutes of checking saves an hour of rework and often saves the item.</p>

<h2>The ten points to check</h2>
<table>
<thead><tr><th>#</th><th>Check</th><th>What you are looking for</th></tr></thead>
<tbody>
<tr><td>1</td><td>Fiber content</td><td>Read the tag; if there is none, burn a tiny thread in a safe place or assume the most delicate candidate</td></tr>
<tr><td>2</td><td>Fiber weight and weave</td><td>Light, open weaves need less support than tight upholstery weight</td></tr>
<tr><td>3</td><td>Damage type</td><td>Tear, hole, seam split, stain, fading, or shrinkage each needs a different route</td></tr>
<tr><td>4</td><td>Damage location</td><td>Stress points, seams, corners, and high-traffic areas fail differently from flat panels</td></tr>
<tr><td>5</td><td>Edge condition</td><td>Frayed or worn edges need stabilization before any stitching</td></tr>
<tr><td>6</td><td>Colorfastness</td><td>Test the cleaner on a hidden spot and check for dye transfer after it dries</td></tr>
<tr><td>7</td><td>Seam and stitch condition</td><td>Loose threads, missing stitches, and skipped rows guide whether to resew or patch</td></tr>
<tr><td>8</td><td>Backing and lining</td><td>Separated linings and compressed foam change the repair from simple to structural</td></tr>
<tr><td>9</td><td>Matching material</td><td>Find a patch or thread that matches in weight and tone, not just in color</td></tr>
<tr><td>10</td><td>Photos and notes</td><td>A good light photo plus the tag and the failure mode gives a pro something to quote from</td></tr>
</tbody>
</table>

<h2>Step one: identify the fiber</h2>
<p>The tag is the fastest answer. If it is gone, a short burn test on a loose thread helps distinguish animal fiber from plant and synthetic fiber, but it is not a substitute for care advice and it should be done away from the item and with a metal tray. When the fiber is unknown, treat the piece as the most delicate thing in the room and start with the gentlest cleaner.</p>

<h2>Step two: map the damage before you touch it</h2>
<p>Lay the item flat and mark the damage with a small pin or a piece of tape on the backing, not on the visible surface. Photograph the whole piece and a close-up in the same light. If there are several problems, number them. A repair plan that addresses the largest and most visible issue first is usually the one that finishes.</p>

<h2>Step three: test colorfastness and cleaner choice</h2>
<p>Dampen a hidden area with the cleaner you plan to use and wait for it to dry. Look for a change in shade, a raised nap, or a transfer onto a white cloth. If any of those appear, stop and choose a different product or a professional cleaner. Testing costs ten minutes; testing on the visible area costs the item.</p>

<h2>Step four: check what is behind the fabric</h2>
<p>On upholstery, look for the zipper or the underside panel. A repair that works from the outside can hide a broken frame, a sagging support, or a puff of insulation that will tear the new stitch. On curtains, check the tape header and the weight hem before assuming the fabric itself is the problem.</p>

<h2>Match the repair to the damage</h2>
<table>
<thead><tr><th>Damage</th><th>Typical first move</th><th>When to stop</th></tr></thead>
<tbody>
<tr><td>Small tear along a seam</td><td>Baste, reinforce, and resew along the original line</td><td>Fabric is torn away at the edges or the seam is split over a long span</td></tr>
<tr><td>Hole in a flat panel</td><td>Sandwich backing, stitch the perimeter, then fill from the center</td><td>The hole is larger than the backing you can match or the fabric is worn thin</td></tr>
<tr><td>Loose thread or popped button</td><td>Secure the thread or replace the button with a matching one</td><td>The button is part of a fitted interior or the thread is holding the seam together</td></tr>
<tr><td>Fresh spill</td><td>Blot, use the mild cleaner, and dry flat</td><td>The tag says dry clean or the fiber is wool, silk, or leather</td></tr>
<tr><td>Set or old stain</td><td>Test, then professional cleaning; avoid repeated scrubbing</td><td>The stain has spread into the lining or the fiber is brittle</td></tr>
<tr><td>Fading or color loss</td><td>Clean gently, then evaluate cleaning or replacement</td><td>The fading is even across the panel and cleaning will not restore it</td></tr>
<tr><td>Shrunk or stretched item</td><td>Follow the care label; do not force it back into shape</td><td>The fabric has been washed hot and has lost its weave</td></tr>
<tr><td>Separated lining</td><td>Reattach or replace the lining if it is accessible</td><td>The lining is glued or the shell is distorted</td></tr>
<tr><td>Multiple small tears</td><td>Stabilize the worst one first, then assess the rest together</td><td>The damage pattern suggests the fabric is failing overall</td></tr>
<tr><td>Matching set that must stay uniform</td><td>Compare swatches and plan one approach for all pieces</td><td>No matching material is available and the mismatch would show</td></tr>
</tbody>
</table>

<h2>What to record before you stitch</h2>
<p>Write down the fiber, the damage type, the location, the cleaner or method you used, and the date. If you replace a part, note the part number and where it came from. If you call a professional, the same notes turn a vague description into a quote. Keep a photo of the repair next to the item so the next person can see what was already tried.</p>

<h2>When the checklist says stop</h2>
<ul>
<li>The fiber is unknown and the item is valuable or sentimental.</li>
<li>The damage goes through the lining, foam, or structure.</li>
<li>The repair would be visible on every use.</li>
<li>Two cleaners or two attempts have made the fabric worse.</li>
<li>The item is part of a matching set and no matching material exists.</li>
</ul>
<p>Stopping is a result, not a failure. A clean no saves the item from a repair that would have failed in a month.</p>
""",
    "faqs": [
        ("What do I need before starting a fabric repair?", "The care tag, a hidden test area, mild cleaner and water, a needle and thread that match the weight, backing fabric, and a photo of the damage. That is enough for most small jobs."),
        ("How do I find out what fiber a garment is made of?", "Read the care tag. If it is missing, a burn test on a loose thread helps, but treat the result as a hint and choose the gentlest method while you decide."),
        ("Should I test the cleaner on the visible stain first?", "No. Test a hidden seam or the inside of the item, let it dry, and check for color change or damage. Then treat the stain."),
        ("How long should a repair take?", "Small tears and buttons take minutes. A seam repair or a flat patch takes an hour or two. Structural or matching repairs are a professional job and usually take longer to quote than to do."),
    ],
    "before": "Clear a table, photograph the item from two angles, and keep the care tag with you while you work. Have a hidden scrap of the same fabric if you can find one.",
    "cta_title": "Bring the checklist to the next repair",
    "cta_text": "Fiber, damage type, and what you already tried are the three things that turn a quote into a plan.",
    "related": [
        ("Repair Fabric Before a Tear Turns Into a Hole in Knoxville", "page174_fabric-fabric-repair.html"),
        ("Clothing Repair: Fix the Button, the Seam, and the Hem", "page160_clothing-clothing-repairs.html"),
        ("Prepare Clothes for Dry Cleaning and Get Better Results", "page104_dry-cleaning-dry-cleaning.html"),
        ("Appliance Checklist: What to Inspect Before You Start", "page90_appliances-appliance-repair-checklist.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page96_fabric-fabric-repair-guide.html",
    "url": "page96_fabric-fabric-repair-guide.html",
    "title": "Fabric Repair: A Complete Guide for Knoxville Homeowners",
    "desc": "How fabric repair works at home: identify the fiber, match the thread, fix tears and seams, treat stains, and know when a professional is the better call.",
    "h1": "Fabric Repair: A Complete Guide for Knoxville Homeowners",
    "crumb": "Fabric Repair",
    "img": "img-fabric.jpg",
    "alt": "A homeowner repairing a fabric seam with a needle and matching thread",
    "answer": "Fabric repair covers curtains, upholstery, bedding, and clothing, and the core skills are the same: identify the fiber, stabilize the damage, match the materials, and finish in a way that survives use. This guide walks through the decisions that matter, from the first cleaner to the point where a professional should take the work.",
    "body": """
<h2>What fabric repair covers</h2>
<p>The term covers a wide range: a seam that split, a tear in a curtain, a stain on a chair, a hem that let go, or a fitted cover that no longer sits right. The method changes with the item, but the order of decisions does not. Identify the fiber and the damage, choose a repair that matches how the fabric is used, and stop when the repair would be more visible than the problem.</p>

<h2>Start with the fiber, not the fix</h2>
<p>Fiber sets the care limits and the repair approach. Cotton and linen are strong and forgiving. Wool and silk need gentler handling and often a specialist. Synthetics are durable in some ways and sensitive to heat in others. If you know only the care tag, you know enough to begin; if the tag is gone, treat the piece as the most delicate candidate and work slowly.</p>
<table>
<thead><tr><th>Fiber</th><th>Care limits</th><th>Repair approach</th></tr></thead>
<tbody>
<tr><td>Cotton</td><td>Warm water, mild detergent, medium heat</td><td>Stitching, patching, and pressing all work well</td></tr>
<tr><td>Linen</td><td>Cool water, mild detergent, low heat with a cloth</td><td>Stitching is easy; avoid scrubbing and high heat</td></tr>
<tr><td>Polyester</td><td>Warm water, mild detergent, low heat</td><td>Durable seams; avoid direct high heat and harsh solvents</td></tr>
<tr><td>Wool</td><td>Cold water, wool-safe soap, flat dry</td><td>Felting risk; use a specialist for large repairs</td></tr>
<tr><td>Silk</td><td>Cold water or dry clean, no wringing</td><td>Test everything; small stitches only, pro for visible work</td></tr>
<tr><td>Leather</td><td>pH cleaner, conditioner, no soaking</td><td>Glue and patches made for leather, not fabric glue</td></tr>
<tr><td>Nylon</td><td>Cool water, mild detergent, low heat</td><td>Strong and stretchy; watch for heat damage</td></tr>
<tr><td>Acetate</td><td>Cold water, minimal agitation</td><td>Fragile; avoid heat and strong solvents</td></tr>
<tr><td>Rayon</td><td>Cool water, hand wash or dry clean</td><td>Weak when wet; handle with support</td></tr>
<tr><td>Velvet</td><td>Dry clean or spot clean, no crushing</td><td>Protect the pile; brush, do not scrub</td></tr>
</tbody>
</table>

<h2>The repairs homeowners do most often</h2>
<h3>Tears and holes</h3>
<p>Stabilize the edges first, then back the area from behind. A small tear can be basted and closed along the original line. A hole needs a backing piece at least as large as the damage, stitched around the perimeter, with the fill worked from the center outward. Keep the stitches loose enough that the fabric can still move.</p>
<h3>Seams</h3>
<p>A split seam usually means the stitch line gave way, not that the fabric failed. Remove the loose thread, pin the seam flat, and resew with a matching thread and a stitch length that suits the weight. Backstitch at the ends. If the seam is under real tension, such as a seat or a strap, add a small interfacing strip or plan on a professional repair.</p>
<h3>Stains</h3>
<p>Blot, do not rub. Work from the outside of the stain inward so you do not spread it. Use the mildest cleaner that the fiber and the care label allow, test it hidden first, and let each area dry before judging. Old or set stains may need professional cleaning; repeated home attempts can make the stain permanent.</p>
<h3>Fading and color loss</h3>
<p>Fading is usually not reversible. Clean gently to remove the residue that makes it look worse, then decide whether the piece still works in the room. If the color is the issue, a professional dye or a replacement panel may be the only real options, and both should be judged against the rest of the set.</p>
<h3>Shrinkage and stretching</h3>
<p>Follow the care label and avoid heat when the fiber is sensitive. A shrunk item may be wearable if the loss is small; a stretched fitted cover usually needs a seam taken in or a new cover. Do not force a garment back into shape with heat, because that often sets the distortion.</p>

<h2>Tools worth having</h2>
<ul>
<li>A hand-sewing needle in the weight that suits the fabric, plus a couple of larger needles for backing.</li>
<li>Thread that matches in fiber content, not just in color. Polyester thread in cotton is common and usually fine; cotton thread in a high-tension synthetic seam is not.</li>
<li>A seam ripper, small sharp scissors, and pins or clips that do not leave marks.</li>
<li>A backing fabric scrap in a similar weight, plus interfacing for structured areas.</li>
<li>A pressing cloth and an iron set to the lowest heat the fiber allows.</li>
<li>A painter's tape or a small ruler for keeping a repair straight.</li>
</ul>

<h2>A simple seam repair, start to finish</h2>
<ol>
<li>Photograph the seam and remove any loose thread or foreign material.</li>
<li>Pin the seam flat with the right sides together, checking the alignment against the surrounding fabric.</li>
<li>Start with small backstitches at each end, then sew the length with a stitch that suits the fabric.</li>
<li>Backstitch again at the end, remove the pins, and press the seam from the back with a cloth.</li>
<li>Test the repair under light tension before using the item. If it puckers, unpick and try a longer stitch or a different thread.</li>
</ol>

<h2>What it costs, roughly</h2>
<p>Small homeowner repairs are usually free to a small supply cost. Professional seam and tear work commonly runs from a modest flat fee up to a per-hour rate, and reupholstery or matching work costs more because it involves materials and time. Ask for a range and what is included, and get the answer before the work starts.</p>

<h2>When to stop and call someone</h2>
<ul>
<li>The item is silk, velvet, antique, or part of a matching set.</li>
<li>The damage goes through the lining, foam, or structure.</li>
<li>The repair needs to be invisible or the fabric is stretched under load.</li>
<li>You have tried the gentle approach and made it worse.</li>
<li>The job requires reopening a seam, replacing a zipper, or reupholstering a panel.</li>
</ul>
<p>A professional who can see the fiber and the failure mode gives you a real quote and a real answer. Bring the item, the care tag, and a photo in good light.</p>
""",
    "faqs": [
        ("What is the first thing to check before a fabric repair?", "The fiber and the care label. They determine the cleaner, the heat, and whether the job is reasonable for a homeowner at all."),
        ("Can any tear be repaired at home?", "Small tears along seams and flat panels usually can. Holes in worn fabric, repairs under load, and visible work on silk or velvet are better left to a professional."),
        ("What thread should I use?", "Match the fiber content and the weight. Cotton thread for cotton, polyester for many synthetics, and a thread that does not shine or bulk up under the fabric."),
        ("How do I keep a patch from showing?", "Use a backing piece slightly larger than the damage, stitch around the perimeter, and finish from the center. A tone-on-tone patch in the same weight looks better than a tight, puckered stitch."),
    ],
    "before": "Work in good light, keep the care tag nearby, and test every cleaner and every iron setting on a hidden area first.",
    "cta_title": "Plan the repair before you start",
    "cta_text": "Fiber, damage type, and a matching material are the three things that decide whether a repair holds.",
    "related": [
        ("Repair Fabric Before a Tear Turns Into a Hole in Knoxville", "page174_fabric-fabric-repair.html"),
        ("Clothing Repair: Fix the Button, the Seam, and the Hem", "page160_clothing-clothing-repairs.html"),
        ("Prepare Clothes for Dry Cleaning and Get Better Results", "page104_dry-cleaning-dry-cleaning.html"),
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
    ],
})

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

import re, os.path as op
srcs = set()
for l in open(op.join(CONTENT, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

for p in PAGES:
    low = p["body"].lower()
    found = [w for w in AI_WORDS if w in low]
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    assert "\u2014" not in p["body"] and "\u2014" not in p["desc"], p["file"] + " has em dash"
    assert "\u2014" not in p["title"], p["file"] + " has em dash in title"
    t = p["title"]; d = p["desc"]
    print(f"{p['file']}: title={len(t)} desc={len(d)} faqs={len(p['faqs'])} related={len(p['related'])}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert len(p["faqs"]) == 4, p["file"] + " faq count"
    assert len(p["related"]) == 5 and len({u for _, u in p["related"]}) == 5, p["file"] + " related"
    for _, u in p["related"]:
        assert u not in srcs and op.exists(op.join(CONTENT, u)), p["file"] + " bad link " + u
    assert p["file"] not in {u for _, u in p["related"]}, p["file"] + " self-linked"
    assert "\u2014" not in p["answer"]
    assert len(re.findall(r"<tr>", p["body"])) >= 9, p["file"] + " table rows"
    print(f"  ok rows={p['body'].count('<tr>')}")

for p in PAGES:
    h = render(p)
    with open(op.join(CONTENT, p["file"]), "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
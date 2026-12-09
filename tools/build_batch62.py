"""Batch 62: finish plumbing services, flooring repair, and hearing aid pages.

Each page is expanded from its own notes with the full article template:
one image, four FAQs, a cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page59_service-plumbing-services.html",
    "url": "page59_service-plumbing-services.html",
    "title": "Plumbing Services: What to Expect and How to Choose",
    "desc": "What Knoxville plumbing services cover, how to check a license, ask for a written scope, and price common jobs before you book a plumber in Tennessee.",
    "h1": "Plumbing Services: What to Expect and How to Choose",
    "crumb": "Plumbing Services",
    "img": "img-plumbing.jpg",
    "alt": "A plumber's tool kit laid out next to a closed pipe under a sink",
    "answer": "A plumbing service covers anything from a slow drain to a broken main line, and the price depends on the job, not the trade. Ask for the work described by pipe or fixture, a written scope, and a price before anyone starts.",
    "body": """
<h2>What plumbing services usually include</h2>
<p>Plumbing work falls into a few families: repairs to pipes and fixtures, water heater service, drain work, and sewer line work. A normal repair call might be a leaking faucet, a running toilet, a clogged drain, or a water heater that stopped heating. Larger jobs include repiping, sewer line replacement, and work inside a wall or under a slab.</p>
<p>The label on the invoice is less useful than the scope. Two plumbers can both quote "faucet replacement" and disagree by $300 because one includes the cartridge, the supply lines, and the test, while the other charges for the fixture alone. Describe the job by what you want to have working, then ask each one to list what is included.</p>
<h3>Jobs that are usually not worth doing yourself</h3>
<ul>
<li>Anything on the main water line or the sewer line. A mistake here can flood a yard or push sewage into the house.</li>
<li>Work that requires cutting into a slab or a finished wall. The repair is easy to price and hard to undo.</li>
<li>Gas-related parts on a water heater. Those need a licensed gas fitter or the utility.</li>
<li>Backflow prevention testing. In most of Tennessee that work has to be reported and certified.</li>
<li>Anything that voids a home warranty. Read the warranty before you pick up a tool.</li>
</ul>

<h2>How to choose a plumber in Knoxville</h2>
<h3>Check the license and insurance first</h3>
<p>Ask for the license number and the insurer's name before you schedule. A real plumber can give both in a minute. Ask for proof of liability coverage, and confirm it covers the work, not just the office. If you are hiring for a job under a few hundred dollars, a small handyman may be cheaper, but a plumbing license still matters for anything that touches the supply or drainage.</p>
<h3>Ask for a written scope and a price before work starts</h3>
<p>The scope should name the fixture or line, the parts, the test, and the total price. It should also say what happens if the problem is worse than it looks. A good plumber will tell you that up front instead of discovering a broken joint after the wall is open.</p>
<h3>Compare the price per job, not the service call fee</h3>
<p>The service call fee buys the visit, not the fix. Compare the all-in number after parts, tax, and the return trip. If one company quotes $180 and another quotes $420 for the same repair, ask what the second one includes before you assume it is a rip-off.</p>
<h3>Ask what happens if the repair fails</h3>
<p>Ask for the warranty in writing and how long it lasts on parts and labor. A short parts-only warranty is common, but the terms should be clear. Also ask whether the plumber will do a follow-up visit at no charge if the same leak returns within the warranty period.</p>

<h2>What a typical visit looks like</h2>
<ol class="steps">
<li>The plumber arrives, asks what you heard or saw, and looks at the fixture or the ceiling below it.</li>
<li>They test water pressure, flow, or the drain, depending on the problem. A drain issue may start with a camera rather than a snake.</li>
<li>They explain what they found and give you a price before doing work beyond the original scope.</li>
<li>The repair is completed, the area is cleaned, and the fixture is run through a test cycle.</li>
<li>You get a receipt that lists the parts used. Keep it with the warranty paperwork.</li>
</ol>

<h2>Typical costs for common plumbing jobs</h2>
<p>Ranges are for a standard repair in the Knoxville area. Old homes, finished walls, and buried lines push the high end.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Service call fee</td><td>$89 to $150</td><td>Time of day and whether the problem is confirmed on arrival</td></tr>
<tr><td>Drain cleaning, sink or tub</td><td>$150 to $350</td><td>Hair, grease, or a mainline clog; camera work adds cost</td></tr>
<tr><td>Sewer camera inspection</td><td>$250 to $500</td><td>Length of line and whether a repair follows</td></tr>
<tr><td>Leak detection</td><td>$150 to $400</td><td>Equipment used and how many access points are needed</td></tr>
<tr><td>Faucet replacement</td><td>$200 to $450</td><td>Fixture price, wall access, and whether the valve needs replacing</td></tr>
<tr><td>Toilet replacement</td><td>$250 to $600</td><td>Model, rough-in distance, and disposal of the old unit</td></tr>
<tr><td>Garbage disposal replacement</td><td>$150 to $400</td><td>Electrical connection and whether the flange is stuck</td></tr>
<tr><td>Water heater repair</td><td>$150 to $400</td><td>Element, thermostat, or a failed tank</td></tr>
<tr><td>Tank water heater replacement</td><td>$1,200 to $2,500</td><td>Size, permit, disposal, and venting changes</td></tr>
<tr><td>Repiping a bathroom</td><td>$1,800 to $4,500</td><td>Wall and ceiling access and pipe material</td></tr>
<tr><td>Main line repair</td><td>$1,500 to $4,000</td><td>Depth, soil, and whether the line must be excavated</td></tr>
<tr><td>Trenchless sewer liner</td><td>$3,000 to $8,000</td><td>Pipe condition, length, and access holes</td></tr>
<tr><td>Sewer line replacement</td><td>$4,000 to $12,000</td><td>Utility locating, paving, and yard restoration</td></tr>
<tr><td>After-hours call-out</td><td>50 to 100 percent more</td><td>Whether the job is an emergency and the time of day</td></tr>
</table>

<h2>DIY or call a pro?</h2>
<p>A careful homeowner can replace a fixture, clear a slow drain with a snake, replace a toilet flange if the floor is sound, and change a water heater element. Those jobs are worth trying when you have the tools and can shut off the water. Call a plumber when the water is inside a wall, when the drain backs up in more than one fixture, or when the repair requires cutting structure.</p>
<ul>
<li>Good DIY: aerators, supply line stop valves, faucet cartridges, toilet fill valves, simple trap replacements.</li>
<li>Call a pro: main line, sewer line, slab access, repiping, gas connections, and anything that needs a permit.</li>
<li>Stop immediately: sewage smell, water near electrical panels, or a pipe that is spraying and cannot be shut off.</li>
</ul>

<h2>When to call immediately</h2>
<ul>
<li>No water at all, or water that will not shut off at the fixture.</li>
<li>Sewage backing up in a tub, sink, or toilet, especially more than one at a time.</li>
<li>A burst pipe or a leak that is spreading behind a wall.</li>
<li>Water standing near an electrical panel or a plugged-in appliance.</li>
<li>A strong sewage smell inside the house with no visible source.</li>
</ul>
<p>If you smell gas, leave the house and call the gas utility from outside. Do not flip switches or use a phone inside the building.</p>

<h2>Questions to ask before you book</h2>
<ul>
<li>Is the license number current, and can you send it with the estimate?</li>
<li>What exactly is included in the price, and what is not?</li>
<li>Will you give me a written estimate before the work starts?</li>
<li>How long will the repair take, and what is the follow-up warranty?</li>
<li>Do you handle permits, or is that my responsibility?</li>
<li>Who cleans up and disposes of the old parts?</li>
</ul>
""",
    "faqs": [
        ("How much does a plumber cost in Knoxville?", "Most common repairs run from $150 to $600. Water heater replacement and sewer line work start higher, often above $1,200. The service call fee is separate and usually runs $89 to $150."),
        ("Should I try to fix a leak myself?", "Only if you can shut off the water and the leak is at a visible fixture connection. If water is inside a wall, under a slab, or coming from the main line, call a plumber. A temporary clamp can hide a problem that is growing."),
        ("How do I find a trustworthy plumber?", "Ask for a license number and insurance, read recent reviews from neighbors rather than only the website, and get a written scope with a total price. Ask two or three plumbers the same questions and compare what they include."),
        ("What counts as a plumbing emergency?", "No water, sewage backup, a burst pipe, or a leak near electrical wiring. If you smell gas, leave the house and call the gas utility. For everything else, a same-day visit is often enough."),
    ],
    "before": "Shut off the water at the fixture stop valve or the main before you test a repair. Take photos of the under-sink pipes before you move anything, and keep the old parts. If the water heater is gas, stop at the water and call the plumber or the utility.",
    "cta_title": "Get a written plumbing quote before the visit",
    "cta_text": "Ask for a scope, a total price, and the warranty in writing. Then decide whether to book the plumber or try the simpler fixture jobs yourself.",
    "related": [
        ("Leaky faucet repair guide", "page03-leaky-faucet.html"),
        ("How to Unclog a Sink", "page05-unclog-sink.html"),
        ("How to Fix a Bathroom Sink Leak", "page17-bathroom-sink.html"),
        ("How to Repair a Sink Faucet", "page222_sink-sink-repair.html"),
        ("How to Repair a Toilet", "page242_toilet-toilet-repair.html"),
    ],
})

PAGES.append({
    "file": "page282_flooring-flooring-repair.html",
    "url": "page282_flooring-flooring-repair.html",
    "title": "How to Repair Flooring: Materials, Steps, and Costs",
    "desc": "Fix squeaks, loose boards, damaged planks, and worn tile by material, with real Knoxville cost ranges and clear rules for when to call a flooring pro.",
    "h1": "How to Repair Flooring",
    "crumb": "Flooring Repair",
    "img": "img-wood-floor.jpg",
    "alt": "A plank wood floor with a small lifted board near a doorway",
    "answer": "Most flooring repair is material work. Find the surface, confirm whether the problem is in the finish, the board, or the subfloor, and fix the layer that is actually failing. A plank that is loose because the joist moved is not fixed by glue alone.",
    "body": """
<h2>Identify the material first</h2>
<p>Repair method depends on what is on top of the subfloor. Solid wood can be sanded, refinished, and board-by-board replaced. Laminate and luxury vinyl plank are floating floors, so a damaged plank usually comes out and a new one clicks in. Tile and stone are set in thinset, so a cracked tile is cut out and reset. Carpet is a separate job involving pad and stretch.</p>
<h3>Solid and engineered wood</h3>
<p>Solid wood is one piece thick and can be sanded several times. Engineered wood has a real wood layer over plywood or HDF, so the wear layer may be only a few millimeters. Check the thickness before you promise a refinish. A thin engineered floor should be spot-fixed, not sanded.</p>
<h3>Laminate and luxury vinyl plank</h3>
<p>These floors float over a underlayment. They hide small subfloor bumps but do not forgive them. A click-floor plank that has swollen from water often needs replacement, and the surrounding planks may need to move a little to let it expand.</p>
<h3>Tile and stone</h3>
<p>A cracked tile usually means the substrate moved or a pipe below leaked. Replace the tile only after the source is fixed, or the new tile will crack the same way. Grout repair is different from tile replacement and is usually a small, cheap job.</p>

<h2>Squeaks, loose boards, and movement</h2>
<p>A squeak is usually wood rubbing on wood or on a joist. Find it by walking the room and listening, then mark the spot with a pencil from above. Press the board down while someone calls out where the sound changes. That narrows the area without cutting anything.</p>
<ul>
<li>Squeak between boards: sprinkle a little paraffin wax or soap powder in the joint and work the floor. Clean up the residue.</li>
<li>Squeak at a joist: drive a screw through the board into the joist with a washer, or add a shim under the board if there is access.</li>
<li>Loose board: check for a missing fastener, then glue and clamp from below if the subfloor allows it.</li>
<li>Bouncy floor: the subfloor or joist is the problem. A screw alone will not fix movement.</li>
</ul>
<p>Do not add screws to a floating floor. They will show through the surface and break the click joints.</p>

<h2>Replacing a single board or plank</h2>
<ol class="steps">
<li>Close off the room and vacuum the area so grit does not work into the joints.</li>
<li>Identify the board and its direction. Mark the ends and note which way the planks run.</li>
<li>Cut along the seams on both sides of the damaged piece with a pull bar and a tapping block, not a pry bar on the face.</li>
<li>Pry the piece up slowly and check the subfloor underneath for rot or moisture.</li>
<li>Let the new piece acclimate in the room for a day if the manufacturer asks.</li>
<li>Dry-fit the piece, then glue or click it into place and check the seam with a straightedge.</li>
<li>Run the floor for a day and watch for a gap or a click that does not seat.</li>
</ol>
<p>Buy three or four spare pieces of the same dye lot before you start. A replacement from a different lot can be a shade lighter, and nobody wants a visible patch in a sunlit room.</p>

<h2>Water damage and subfloor problems</h2>
<p>Water is the one problem that changes the whole job. Check the subfloor with a screwdriver. If it pushes in easily, the wood is soft and the damage goes deeper than the surface. Dry the area with fans for at least 48 to 72 hours, and look for mold on the underside of the floor or the framing.</p>
<p>Replace soft plywood or OSB with the same thickness and glue it down. Treat the cut edges with a wood preservative if the area was wet for a while. If the water came from a supply line, fix the line before you patch the floor, or the new board will swell again.</p>

<h2>What it costs to repair flooring</h2>
<p>Prices are for a typical Knoxville repair. Labor is the biggest variable, and access matters more than square footage on small jobs.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Squeak or squeaky board repair</td><td>$100 to $300</td><td>Access from below and how many spots need screws</td></tr>
<tr><td>Loose board or plank replacement</td><td>$2 to $8 per square foot</td><td>Material and whether the piece must be cut to fit</td></tr>
<tr><td>One plank in a click floor</td><td>$2 to $6 per square foot</td><td>Roaming the plank, underlayment, and spare stock</td></tr>
<tr><td>Subfloor patch</td><td>$50 to $150 per square foot</td><td>Thickness, moisture, and whether the old board comes out</td></tr>
<tr><td>Sand and refinish, 1,000 square feet</td><td>$1,500 to $3,500</td><td>Number of coats, stain color, and furniture moving</td></tr>
<tr><td>Laminate plank replacement, room size</td><td>$400 to $1,200</td><td>How many planks come out and whether the floor is glued</td></tr>
<tr><td>Luxury vinyl plank replacement</td><td>$2 to $5 per square foot</td><td>Adhesive type and whether the old layer must be removed</td></tr>
<tr><td>Tile replacement, one tile</td><td>$10 to $25 per square foot</td><td>Thinset, grout, and whether the substrate is sound</td></tr>
<tr><td>Carpet patch</td><td>$100 to $250</td><td>Pattern match and whether the pad is replaced</td></tr>
<tr><td>Spot sand and stain, about 100 square feet</td><td>$250 to $600</td><td>Extent of wear, color matching, and drying time</td></tr>
<tr><td>Carpet stretch or re-stretch</td><td>$150 to $400</td><td>Room size, cushion condition, and furniture moving</td></tr>
<tr><td>Moisture test and drying</td><td>$150 to $400</td><td>Fan rental, air mover hours, and hidden moisture readings</td></tr>
<tr><td>Threshold or transition repair</td><td>$75 to $250</td><td>Whether the floor stops at a door or meets another level</td></tr>
</table>

<h2>When to call a flooring pro</h2>
<ul>
<li>The subfloor is soft, spongy, or smells musty after drying.</li>
<li>More than a few boards are loose in the same area, which points to framing or joist problems.</li>
<li>Water came from above, such as a roof or an upstairs plumbing line, and the ceiling is affected too.</li>
<li>The floor is a heritage or antiques piece, or the color match is impossible to repeat.</li>
<li>You need a refinish on a floor with a thin wear layer or a glued-down installation.</li>
</ul>
""",
    "faqs": [
        ("Can I fix a squeaky floor myself?", "Often, yes. Find the spot, add wax or soap to the joint, or screw through the board into the joist with a washer. If the floor bounces or the squeak returns, the subfloor or joist needs more attention."),
        ("How do I know if the subfloor is damaged?", "Press down with a screwdriver or your hand. Soft spots, a springy feel, or dark staining mean the wood is wet or rotten. Dry the area and replace the damaged board before laying new flooring over it."),
        ("Can I replace one plank in a laminate floor?", "Usually yes if you have a matching spare or can order from the same lot. Pull the surrounding planks carefully, cut the damaged piece along the seams, and click the new one in. Leave an expansion gap at the wall."),
        ("Should I refinish or replace wood flooring?", "Refinish when the surface is worn but the boards are solid. Replace when boards are twisted, rotten, or too few to sand evenly. A thin engineered floor may not allow more than one light sanding."),
    ],
    "before": "Move furniture out and vacuum before you start. Photograph the floor from several angles so you can match the new material, and keep every fastener and cut piece in a bag. If the room has baseboard, pull it carefully and label each section.",
    "cta_title": "Measure the damage before you buy materials",
    "cta_text": "Walk the room, test the subfloor, and count the boards or tiles that are actually affected. A clear scope keeps a small repair from turning into a full replacement.",
    "related": [
        ("Repair Flooring Problems Before They Spread", "page288_flooring-flooring-repairs.html"),
        ("Repair Carpet Stains, Wrinkles, and Small Tears", "page262_carpet-carpet-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Browse all home guides", "browse.html"),
        ("Home maintenance topics", "glossary.html"),
    ],
})

PAGES.append({
    "file": "page124_hearing-hearing-repair.html",
    "url": "page124_hearing-hearing-repair.html",
    "title": "How to Repair a Hearing Aid: Safe Checks and Limits",
    "desc": "A practical hearing aid repair guide: cleaning, wax, tubing, batteries, moisture, cost ranges, and the problems that need a professional in Knoxville.",
    "h1": "How to Repair a Hearing Aid",
    "crumb": "Hearing Aid Repair",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid and a small cleaning brush on a clean cloth",
    "answer": "Most hearing aid problems are wax, moisture, a dead battery, or a clogged tube. Clean the device, check the contacts, and test the batteries before you assume the aid needs service. Internal repairs need a professional or the manufacturer.",
    "body": """
<h2>Start with the problem</h2>
<p>Write down what the aid is doing before you touch it. Is it silent, quiet only on one side, whistling, crackling, or draining the battery too fast? Does the problem start when you take it out of the case, or after a few hours? Does it happen in one ear or both?</p>
<p>Those answers narrow the cause quickly. A sudden loss of sound in one ear usually points to the battery, the wax guard, or the tube. Whistling is usually feedback from a poor fit or a setting. Crackling often means moisture or a dirty microphone. Fast battery drain can be a faulty battery door or a device that is running in the wrong program.</p>

<h2>Safe checks you can do at home</h2>
<ol class="steps">
<li>Confirm the battery is the right size and is inserted the right way. Look for a tab or a symbol on the battery and the device.</li>
<li>Check the battery contacts for white or green film. Clean them with a dry cotton swab, then test again.</li>
<li>Inspect the wax guard or wax filter. If it is clogged, replace it with the correct size for your device.</li>
<li>Look inside the tube and the earmold for wax or moisture. Use the tool that came with the aid, not a pin or a toothpick.</li>
<li>Remove the battery, let the device sit in a dry case with a silica packet for a few hours, then try it again.</li>
<li>Check the volume and program controls. Make sure the aid is in the right program for the room, and that the volume is not turned down.</li>
<li>Try a second pair of batteries, or a different battery if the model allows it. This separates a bad battery from a bad device.</li>
</ol>

<h2>What you can fix yourself</h2>
<ul>
<li>Wax or debris in the tube, earmold, or microphone opening. Use the brush and the cleaning tool supplied with the aid.</li>
<li>A clogged wax guard. Replace it with the correct size, and clean the opening before inserting the new one.</li>
<li>Loose or discolored batteries, and battery doors that do not close fully.</li>
<li>Moisture in the tube or earmold. Air-dry the parts and use a drying kit if you have one.</li>
<li>A poor fit that causes feedback. Have the earmold adjusted or a new one made rather than pushing the aid deeper.</li>
</ul>
<p>Do not use water, alcohol, or household cleaners on the device. Water can reach the electronics, and alcohol can damage the housing and the microphone cover. Do not poke the receiver or the microphone with a pin, and do not open the case unless the manufacturer tells you to.</p>

<h2>What needs a professional or the manufacturer</h2>
<ul>
<li>Crack or break in the casing, especially around the battery door or the microphone.</li>
<li>Sound that is still weak after clean batteries, a new wax guard, and a dry tube.</li>
<li>A receiver, microphone, or circuit board that needs replacement. Those parts are not user-serviceable on most aids.</li>
<li>Water damage inside the housing, or a device that was dropped and stopped working.</li>
<li>A feedback whistle that does not go away after a fit check.</li>
<li>Any repair that would break the warranty. Call the manufacturer first and ask for service options.</li>
</ul>

<h2>What hearing aid repair costs</h2>
<p>Costs vary a lot by brand, whether the aid is under warranty, and whether the work is done in person or by mail. Ask for a quote before you ship the device.</p>
<table>
<tr><th>Service</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Cleaning and inspection</td><td>$25 to $75</td><td>Whether the clinic does it free with a fitting</td></tr>
<tr><td>Wax guard or filter replacement</td><td>$15 to $40</td><td>Device model and whether the guard is reusable</td></tr>
<tr><td>Tube or earmold cleaning</td><td>$40 to $120</td><td>Whether the tube is replaced or just flushed</td></tr>
<tr><td>Receiver or speaker replacement</td><td>$100 to $300</td><td>Model and whether the device is still supported</td></tr>
<tr><td>Moisture cleaning and drying</td><td>$50 to $120</td><td>How long the device sat wet</td></tr>
<tr><td>Earmold remake</td><td>$100 to $250</td><td>Impression method and whether a spare is kept</td></tr>
<tr><td>Microphone or board repair</td><td>$150 to $400</td><td>Brand, part availability, and mail-in turnaround</td></tr>
<tr><td>Warranty repair</td><td>$0 to $50</td><td>Whether the damage is covered or considered accidental</td></tr>
<tr><td>Shipping the device in for service</td><td>$10 to $25</td><td>Insurance and turnaround time</td></tr>
<tr><td>Firmware update or re-pair</td><td>$0 to $100</td><td>Manufacturer support and whether the device syncs at home</td></tr>
<tr><td>Program or feature adjustment</td><td>$25 to $75</td><td>Whether it is done at a visit or by remote check</td></tr>
<tr><td>Manufacturer salvage quote</td><td>$50 to $150</td><td>Age of the device and part availability</td></tr>
<tr><td>Loaner or temporary aid</td><td>$25 to $100 per week</td><td>Whether the clinic offers one and how long it lasts</td></tr>
</table>

<h2>When to see a hearing professional</h2>
<p>See an audiologist or hearing aid specialist if the sound changes in one ear, if you have pain, drainage, or sudden hearing loss, or if the aid was dropped or got wet. Sudden hearing loss is a medical issue, not a device issue, and it should be evaluated quickly.</p>
<p>Also schedule a visit if the aid no longer fits, if you are changing routines such as using the phone more, or if you are considering an upgrade. A fitting check is cheaper than replacing a device that could have been adjusted.</p>

<h2>Care that prevents repeat repairs</h2>
<ul>
<li>Clean the aid daily with the brush, and check the tube for wax before bed.</li>
<li>Store it in the case with a battery door open and a drying packet nearby.</li>
<li>Keep it away from steam, hairspray, and sunscreen, all of which clog the microphone and receiver.</li>
<li>Check the battery contacts every few weeks, especially if the device drains fast.</li>
<li>Use a dehumidifying pack in humid months and remove the battery before a long storage period.</li>
</ul>
""",
    "faqs": [
        ("Why does my hearing aid whistle?", "Whistling is feedback from sound leaking around the aid and back into the microphone. It often comes from a loose fit, a wax blockage, or a program that is too loud. Have the fit checked if it continues after cleaning."),
        ("Can I clean it myself?", "Yes. Use the brush and the supplied tools to clear wax from the tube, earmold, and microphone opening. Remove the battery first, keep water away from the housing, and never use a pin inside the device."),
        ("Why is it only working on one side?", "Check the battery, the wax guard, and the tube on that side first. If those are fine and the problem stays, the device or the ear needs an exam. One-sided loss can also be an ear health issue, so get it checked."),
        ("Can I repair it internally?", "Usually no. The receiver, microphone, and circuit board need tools, parts, and training that most users do not have. Contact the manufacturer or a hearing aid professional, especially if the device is under warranty."),
    ],
    "before": "Work over a soft, light-colored surface so a dropped screw or battery is visible. Remove the battery before cleaning, and keep the device away from children and pets. If the aid was dropped or got wet, stop testing it and contact the manufacturer or an audiologist.",
    "cta_title": "Get the aid checked before you replace it",
    "cta_text": "Ask for a cleaning, a fit check, and a battery test. A repair is often cheaper than a new aid, and the dealer can tell you whether the model is still supported.",
    "related": [
        ("Hearing Aid Mistakes: 10 Things to Fix First", "page128_hearing-hearing-repair-tips.html"),
        ("Hearing Aid Checklist: What to Check Before You Start", "page132_hearing-hearing-repair-checklist.html"),
        ("Hearing Aid Repair Guide: What Happens From Symptom to Fix", "page136_hearing-hearing-repair-guide.html"),
        ("Hearing Aid Repair Services: How to Choose Where to Take It", "page140_hearing-hearing-repair-services.html"),
        ("Hearing Aid Repair: What You Can Check and What to Hand Back", "page130_hearing-hearing-repairs.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, len(p["body"]), "chars of body")
"""Batch 56: finish the appliance checklist, appliance cost, and appliance
services pages (page90, page96, page98)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page90_appliances-appliance-repair-checklist.html",
    "url": "page90_appliances-appliance-repair-checklist.html",
    "title": "Appliance Checklist: What to Inspect Before You Start",
    "desc": "Check a washer, dryer, refrigerator, dishwasher, or oven before you pay a technician. What to inspect, the tools to bring, and the signs that mean stop.",
    "h1": "Appliance Checklist: What to Inspect Before You Start",
    "crumb": "Appliance Repair",
    "img": "img-appliance.jpg",
    "alt": "A homeowner checking an appliance control panel before calling a repair technician",
    "answer": "Most appliance repair visits go sideways for boring reasons: no model number, no symptom history, and a technician who has to open everything to guess. A short checklist before the visit turns a long diagnostic into a specific repair, and sometimes saves the call entirely.",
    "body": """
<h2>Why the checklist comes first</h2>
<p>A technician can diagnose almost anything with time and a meter. What they cannot do is tell a failing drain pump from a clogged filter, or a bad control board from a loose wire, without opening the machine. When you arrive with the model, serial, symptom history, and a few test results, the visit moves from exploration to repair. That usually means less diagnostic time, a more accurate quote, and fewer parts.</p>
<p>It also protects you from the opposite problem: a repair charged for work that was never needed. If you already know the filter is clogged or the hose is kinked, say so. You are not trying to do the technician's job. You are removing the obvious first.</p>

<h2>The five things to gather before you call</h2>
<ol>
<li>Model and serial number. Look on a plate inside the door, on the back, or behind a panel. Photograph the plate rather than transcribing it by hand.</li>
<li>The symptom in one sentence, plus when it started and what changed. "The washer fills, then stops mid-cycle and drains nothing" beats "it's acting up."</li>
<li>Any error code, written down exactly as it appears, including letters and numbers.</li>
<li>The age of the unit and the last repair or service, with a date if you can find one.</li>
<li>What you have already tried, so nobody bills you to rediscover it.</li>
</ol>

<h2>Start with the cheap, safe checks</h2>
<p>These take minutes and need no tools beyond a flashlight. They account for a surprising share of "broken" appliance calls.</p>
<table>
<thead><tr><th>Appliance</th><th>Check first</th><th>What it tells you</th></tr></thead>
<tbody>
<tr><td>Washer</td><td>Coin, bra, or sock in the drum; kinked drain hose; clogged filter</td><td>A blockage that mimics a pump failure</td></tr>
<tr><td>Dryer</td><td>Lint screen, vent hose, outside damper</td><td>Blocked airflow that overheats or never dries</td></tr>
<tr><td>Refrigerator</td><td>Door seal, condenser coils, freezer fan, ice maker line</td><td>Airflow and seal problems that look like control failures</td></tr>
<tr><td>Dishwasher</td><td>Filter, spray arm holes, inlet valve screen, standing water</td><td>Standing water is often a drain blockage, not the board</td></tr>
<tr><td>Oven or range</td><td>Bake element color, igniter glow, burner cap seating</td><td>A burned element or weak igniter is visible, not hidden</td></tr>
<tr><td>Microwave</td><td>Door latch feel, turntable, interior light</td><td>A door interlock or turntable motor issue, not a fried board</td></tr>
<tr><td>Disposal</td><td>Power at the outlet, reset button, foreign object</td><td>A tripped breaker or jam, not a seized motor</td></tr>
<tr><td>Water heater</td><td>Pilot or power, anode status, T&amp;P valve, error code</td><td>Many failures are power, a thermostat, or a valve, not the tank</td></tr>
<tr><td>Washer and dryer connections</td><td>Hose fittings, kinks, crushed vent duct</td><td>The cheapest fix on the longest list</td></tr>
</tbody>
</table>

<p>Two cautions before you start. Unplug the unit or shut off the breaker before you touch anything electrical, and shut off water at the valve if you open a supply line. If you smell gas, stop and leave the house. That is not a DIY job.</p>

<h2>Tools that make the difference</h2>
<ul>
<li>A digital multimeter with a continuity setting. It tells you whether a heating element, thermistor, or switch is open.</li>
<li>Nut drivers and a screwdriver set in the sizes the machine actually uses. Appliance panels often use hex and torque-head fasteners.</li>
<li>A flashlight or headlamp, because the useful panel is usually behind another panel.</li>
<li>Phone photos of the wire harness before you disconnect it.</li>
<li>The part number from the label, so you order the right board or element instead of a close match.</li>
</ul>

<h2>What not to open</h2>
<p>Refrigerant circuits, gas lines, and anything with a large capacitor are professional work. A capacitor can hold a charge after the unit is unplugged, and a refrigerant line opened without recovery equipment can damage the compressor and the environment. If the repair needs brazing, vacuum, and a gauge set, it belongs to a technician with the tools and the license.</p>

<h2>How to write down what you found</h2>
<p>A short note beats a paragraph. Use four lines: what the unit does, what it should do, what you tested, and what the test showed. Add the part number if you replaced something. Bring the note with you. A technician who can read your notes spends less time guessing and more time fixing, and you get a cleaner answer when you compare a second opinion.</p>

<h2>When the answer is "call a professional"</h2>
<p>Call a pro if the diagnosis requires cutting into a sealed system, working on gas, or opening a panel that holds charge. Call a pro, and stop DIY, if the same fault returns twice after a part was replaced. Repeat failures usually mean the wrong part or a second cause, and repeating the repair costs more than a real diagnosis would have.</p>
""",
    "faqs": [
        ("How much of a repair can I do myself?", "Cleaning, filters, hoses, door seals, and simple switches are reasonable. Anything involving refrigerant, gas, high voltage, or a sealed control harness is not. If the fix needs a part number you cannot match, that is the point to stop."),
        ("What if the appliance is still under warranty?", "Check the warranty first. Many require service through the manufacturer or an authorized provider, and DIY work can void coverage. Keep the receipt and the model plate."),
        ("Do I need to pull the unit out of the cabinet or wall?", "Not for most checks. If the manual says the connector is behind the panel, leave it to someone with the right tools. Pulling a refrigerator or washer can strain water and power connections."),
        ("Where do I find the model and serial number?", "Look for a plate on the back, inside the door frame, or behind a kick plate. Photograph it. The serial alone is often enough for a parts lookup."),
    ],
    "before": "Clear the work area, know where the power and water shutoffs are, and have the model plate photo ready. Give pets a closed room before anything is unplugged.",
    "cta_title": "Send the checklist with your request",
    "cta_text": "A model number, a symptom, and what you already tried get you a real quote instead of a guess.",
    "related": [
        ("Appliance Repair Tips: 10 Mistakes Homeowners Make", "page86_appliances-appliance-repair-tips.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("How Much Does Appliance Repair Cost in 2026?", "page96_appliances-appliance-repair-cost.html"),
        ("Appliance Services: What to Expect and How to Choose", "page98_appliances-appliance-repair-services.html"),
        ("Appliance Repair: What to Know Before You Call", "page134_appliances-appliance-repair.html"),
    ],
})

PAGES.append({
    "file": "page96_appliances-appliance-repair-cost.html",
    "url": "page96_appliances-appliance-repair-cost.html",
    "title": "How Much Does Appliance Repair Cost in 2026? (Real Ranges)",
    "desc": "Typical appliance repair costs, what drives the price, and how to compare bids without choosing the cheapest number. Ranges by appliance and repair type.",
    "h1": "How Much Does Appliance Repair Cost in 2026? (Real Ranges)",
    "crumb": "Appliance Repair",
    "img": "img-appliance.jpg",
    "alt": "A technician pricing an appliance repair with a written estimate and parts list",
    "answer": "Appliance repair prices are less mysterious than the quotes suggest. The cost is usually a diagnostic fee, a parts price, and labor, and the parts and labor vary far more by which part failed than by which brand made the machine.",
    "body": """
<h2>What is actually in the bill</h2>
<p>Most quotes have four lines: a diagnostic or trip charge, labor, parts, and tax. Some add a call-out fee, a disposal fee, or an after-hours surcharge. A diagnostic is a visit fee for finding the cause, and whether it is credited toward the repair is the single most important number to ask about before they start.</p>

<h2>Typical ranges by appliance</h2>
<table>
<thead><tr><th>Appliance</th><th>Common repair</th><th>Parts</th><th>Typical total</th></tr></thead>
<tbody>
<tr><td>Washer</td><td>Drain pump, control board, lid switch</td><td>$80 to $350</td><td>$180 to $550</td></tr>
<tr><td>Dryer</td><td>Heating element, thermal fuse, belt</td><td>$60 to $250</td><td>$150 to $450</td></tr>
<tr><td>Refrigerator</td><td>Start relay, thermostat, fan motor</td><td>$100 to $400</td><td>$250 to $700</td></tr>
<tr><td>Dishwasher</td><td>Drain pump, inlet valve, control board</td><td>$80 to $300</td><td>$180 to $550</td></tr>
<tr><td>Electric range</td><td>Bake element, igniter, surface element</td><td>$60 to $250</td><td>$175 to $500</td></tr>
<tr><td>Oven</td><td>Temperature sensor, control board, door seal</td><td>$100 to $400</td><td>$250 to $700</td></tr>
<tr><td>Microwave</td><td>Turntable motor, capacitor, control board</td><td>$60 to $250</td><td>$150 to $450</td></tr>
<tr><td>Garbage disposal</td><td>Reset, flywheel, full replacement</td><td>$20 to $150</td><td>$150 to $450</td></tr>
<tr><td>Ice maker</td><td>Water valve, control module</td><td>$60 to $250</td><td>$175 to $500</td></tr>
<tr><td>Water heater tank</td><td>Element, thermostat, heating diagnostics</td><td>$30 to $200</td><td>$200 to $600</td></tr>
</tbody>
</table>

<p>These are typical U.S. ranges, not a quote for Knoxville. Local rates, parts markup, and the age of the machine move the number in either direction. Use the table to set expectations before the call, then ask for a written total.</p>

<h2>What moves the price up or down</h2>
<table>
<thead><tr><th>Factor</th><th>Effect on the price</th><th>What to ask</th></tr></thead>
<tbody>
<tr><td>Part availability</td><td>Common wear parts are cheap; obsolete boards are expensive and may only exist as aftermarket</td><td>Is this part new, remanufactured, or used?</td></tr>
<tr><td>Access</td><td>Built-in ovens, wall units, and appliances behind panels take longer to reach</td><td>Is there an access or bench fee?</td></tr>
<tr><td>Diagnosis difficulty</td><td>Intermittent faults take more test time and often more calls</td><td>Is the diagnostic a flat fee or hourly?</td></tr>
<tr><td>Age and brand</td><td>Older units may have discontinued parts, pushing the repair toward replacement</td><td>Can you order this part, and how long does it take?</td></tr>
<tr><td>Service model</td><td>In-home, drop-off, and mail-in carry different travel and turnaround costs</td><td>Which model fits this unit and this timeline?</td></tr>
<tr><td>Time of day</td><td>Evenings, weekends, and holidays usually cost more</td><td>What is the after-hours rate?</td></tr>
<tr><td>Warranty coverage</td><td>Manufacturer coverage may pay for parts or labor, but not always both</td><td>Is this repair covered, and who processes the claim?</td></tr>
</tbody>
</table>

<h2>The diagnostic fee math</h2>
<p>If a diagnostic costs $120 and is not credited, it is the price of information. If it is credited, it is effectively the first payment toward the repair. Ask both questions before booking: what does the visit cost, and does that amount come off the total if I proceed? A provider who will not answer clearly is telling you something.</p>

<h2>Repair or replace</h2>
<p>A common rule of thumb is to repair when the cost is under half of a new unit and the appliance is under about ten years old. It is a guide, not a law. A seven-year-old refrigerator with a $250 repair is often worth it. A seven-year-old refrigerator needing a $700 compressor usually is not, especially if a new efficient unit lowers your electric bill. Compare the total, including delivery, haul-away, and new setup.</p>
<table>
<thead><tr><th>Situation</th><th>Usually worth repairing</th><th>Usually worth replacing</th></tr></thead>
<tbody>
<tr><td>Under 5 years, common part</td><td>Yes</td><td>Rarely</td></tr>
<tr><td>5 to 8 years, moderate part</td><td>Often</td><td>If energy use is high</td></tr>
<tr><td>Over 10 years, control board</td><td>Maybe</td><td>Often</td></tr>
<tr><td>Over 10 years, sealed system</td><td>Rarely</td><td>Usually</td></tr>
<tr><td>Same fault twice after a repair</td><td>No</td><td>Yes</td></tr>
<tr><td>Warranty covers labor and parts</td><td>Yes</td><td>Depends on the parts price</td></tr>
</tbody>
</table>

<h2>How to compare three quotes</h2>
<ol>
<li>Send the same written scope to each provider: symptom, model, age, and what you already tested.</li>
<li>Ask for parts and labor separated, plus the warranty in writing.</li>
<li>Ask what is not included: trip, tax, haul-away, or a second visit.</li>
<li>Compare the total for the same outcome, not the lowest line.</li>
<li>Ask what happens if the part is not in stock and how long the repair will take.</li>
</ol>

<h2>Where pricing goes wrong</h2>
<p>The biggest errors are comparing a diagnostic-only quote to a repair quote, accepting a verbal number, and assuming the lowest total is the best value. A cheaper quote that excludes the control board is not cheaper. A higher quote from a provider who tests before quoting is often cheaper than a second visit.</p>

<h2>Questions that reveal the real cost</h2>
<ul>
<li>What is the diagnostic fee, and is it credited toward the repair?</li>
<li>What is the part number, and is it new, remanufactured, or used?</li>
<li>Is the labor rate flat or hourly, and is there a cap?</li>
<li>What warranty comes with the part and the labor?</li>
<li>What is the total if the repair goes as expected?</li>
<li>What happens if the part is unavailable?</li>
</ul>
""",
    "faqs": [
        ("Why do appliance repair quotes vary so much?", "Parts, labor rates, and diagnostic fees differ by provider, and some quotes are diagnostic-only while others include the fix. Compare the total for the same scope."),
        ("Should I choose the cheapest quote?", "Only when the scope matches. The cheapest number often leaves out a part, a trip fee, or the warranty."),
        ("Is it worth fixing a 12-year-old appliance?", "Sometimes, if the part is common and the repair is under about half the cost of a new unit. It depends on the appliance and how much you use it."),
        ("Do repair costs differ by appliance brand?", "Yes, mainly through parts availability. Common parts are similar across brands; obsolete or proprietary boards can be several times the price."),
    ],
    "before": "Have the model and serial, the error code, the age of the unit, and any prior invoice. Ask about the diagnostic credit before the visit, not after.",
    "cta_title": "Compare like with like",
    "cta_text": "Send the same written scope to three providers, and compare the total for the same outcome.",
    "related": [
        ("Appliance Repair Tips: 10 Mistakes Homeowners Make", "page86_appliances-appliance-repair-tips.html"),
        ("Appliance Checklist: What to Inspect Before You Start", "page90_appliances-appliance-repair-checklist.html"),
        ("Appliance Services: What to Expect and How to Choose", "page98_appliances-appliance-repair-services.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("Appliance Repair: What to Know Before You Call", "page134_appliances-appliance-repair.html"),
    ],
})

PAGES.append({
    "file": "page98_appliances-appliance-repair-services.html",
    "url": "page98_appliances-appliance-repair-services.html",
    "title": "Appliance Services: What to Expect and How to Choose",
    "desc": "In-home, drop-off, and mail-in appliance repair compared. What a visit includes, how pricing is built, and the questions that separate good work from risky.",
    "h1": "Appliance Services: What to Expect and How to Choose",
    "crumb": "Appliance Repair",
    "img": "img-appliance.jpg",
    "alt": "A repair service van and tools outside a Knoxville home for an appliance visit",
    "answer": "Appliance service ranges from a same-day in-home fix to a mail-in program that ships your dryer to a shop. The model matters more than the price on the poster, because it decides turnaround, who is on your property, and who is responsible when the repair fails.",
    "body": """
<h2>The service models you will actually encounter</h2>
<table>
<thead><tr><th>Model</th><th>What it involves</th><th>Best for</th><th>Trade-off</th></tr></thead>
<tbody>
<tr><td>In-home repair</td><td>A technician diagnoses and fixes the unit at your home</td><td>Most appliance faults</td><td>Access, parking, and scheduling</td></tr>
<tr><td>Diagnostic only</td><td>A visit to find the cause, with a quote to follow</td><td>Unclear or intermittent problems</td><td>You pay before you approve the repair</td></tr>
<tr><td>Drop-off shop</td><td>You deliver the unit and pick it up when finished</td><td>Portable washers, dryers, microwaves</td><td>Transport and storage time</td></tr>
<tr><td>Mail-in service</td><td>The unit is shipped to a facility and returned</td><td>Small appliances and electronics</td><td>Shipping cost and delay</td></tr>
<tr><td>Manufacturer authorized</td><td>Brand-trained techs use genuine parts</td><td>Warranty work and complex systems</td><td>Higher cost and limited appointment times</td></tr>
<tr><td>Independent local shop</td><td>A local shop handles the work with its own staff</td><td>Everyday repairs and value</td><td>Verify insurance and written warranty</td></tr>
<tr><td>Chain or franchise</td><td>Standardized process with brand support</td><td>Consistent parts access</td><td>Fees vary by location</td></tr>
<tr><td>Generalist handyman</td><td>A general worker handles small tasks</td><td>Adjustments, hanging, minor fixes</td><td>Not a substitute for a licensed trade</td></tr>
<tr><td>Maintenance plan</td><td>A recurring fee covers some service or visits</td><td>Several older systems in one home</td><td>Read exclusions and claim limits</td></tr>
<tr><td>Emergency call-out</td><td>After-hours or urgent service</td><td>Active leaks, no heat, safety issues</td><td>The highest call-out price</td></tr>
</tbody>
</table>

<h2>What a standard visit includes</h2>
<p>A typical in-home visit: an arrival and access check, a conversation about the symptom, a visual inspection, electrical or mechanical tests, a diagnosis, a written estimate, and the repair if you approve. Some providers test and repair in the same visit. Others diagnose and schedule parts. Ask which one you are buying. If the part must be ordered, ask for the expected date and a call-back plan rather than leaving the unit broken for a week.</p>

<h2>How the pricing is built</h2>
<table>
<thead><tr><th>Model</th><th>How you pay</th><th>What to confirm</th></tr></thead>
<tbody>
<tr><td>Flat-rate repair</td><td>One price for the job</td><td>What happens if the cause differs</td></tr>
<tr><td>Hourly with a cap</td><td>Time plus parts, up to a limit</td><td>The rate and the cap</td></tr>
<tr><td>Diagnostic plus repair</td><td>Visit fee, then the repair</td><td>Whether the visit fee is credited</td></tr>
<tr><td>Mail-in</td><td>Shipping plus the shop price</td><td>Insurance, return shipping, turnaround</td></tr>
<tr><td>Service contract</td><td>Monthly or annual fee</td><td>Exclusions, claim limits, transferability</td></tr>
<tr><td>Retail warranty</td><td>Through the retailer</td><td>Who performs the work</td></tr>
</tbody>
</table>

<h2>Licensing, insurance, and the Tennessee side</h2>
<p>Ask for the business name, the trade license or registration number, and a certificate of insurance that matches the name on the invoice. Ask whether the person coming to your home is an employee or a subcontractor, because insurance follows the entity that sends them. For appliance work, the usual risks are fire, water, and shock rather than structural damage, but a miswired range or a leaking water line can do serious damage. Keep the certificate with the invoice.</p>

<h2>What to ask before you book</h2>
<ol>
<li>What is the total for the diagnosis and the most likely repair?</li>
<li>Will the diagnostic be credited if I go ahead?</li>
<li>Who performs the work, and how long have they worked on this appliance?</li>
<li>What warranty is included, and does it cover parts and labor?</li>
<li>What is the pickup or delivery charge if the unit must leave the house?</li>
<li>What is the expected turnaround, including parts time?</li>
<li>What do I need to do to get access to the unit?</li>
</ol>

<h2>Signs the service is a poor fit</h2>
<ul>
<li>They quote a repair before seeing the appliance.</li>
<li>They cannot name the part or the test that confirms the failure.</li>
<li>The written scope changes after the diagnosis without a new price.</li>
<li>They discourage a second opinion or refuse to give a ticket number.</li>
<li>The warranty is verbal or expires before the invoice is signed.</li>
<li>The technician cannot explain why the part failed.</li>
</ul>

<h2>Warranty and the follow-up</h2>
<p>Get the warranty in writing on the invoice: what is covered, for how long, and whether labor is included. Keep the failed parts if the provider agrees, or at least a photo of them. If the same symptom returns inside the warranty period, call the same number, quote the invoice, and ask for the same coverage to be honored. A provider who handles the first call easily will usually handle the second.</p>

<h2>When a maintenance plan makes sense</h2>
<p>A plan is worth a look if you have several older appliances, a home with a lot of wear, or a pattern of repeated repairs. Read the exclusions: what is covered, what counts as a claim, whether it is per visit or per repair, and whether it is transferable. A plan that only covers labor is not the same as one that covers parts.</p>
""",
    "faqs": [
        ("What is the difference between a repair service and a handyman?", "A repair service diagnoses and fixes a specific appliance or system. A handyman handles general tasks. For a failed appliance, you want someone who can test the part and replace it."),
        ("Do I need to be home for the visit?", "Usually yes for in-home work, especially for diagnostics and payment. Some providers can work with a key holder or a neighbor. Ask first."),
        ("Can a shop repair an appliance I cannot move?", "Usually not for built-in units. Some providers do in-home work for large appliances. Ask about the service model before booking."),
        ("What should I do with the old part?", "Ask for it. It confirms the diagnosis and helps the next provider. If they keep it, get a photo and the part number on the invoice."),
    ],
    "before": "Have the model and serial, the symptom, the age of the unit, and your access instructions. Ask about the diagnostic credit and the warranty before you book.",
    "cta_title": "Get a scope, not a promise",
    "cta_text": "Ask the same seven questions before booking. The answers tell you more than the review count.",
    "related": [
        ("Appliance Repair Tips: 10 Mistakes Homeowners Make", "page86_appliances-appliance-repair-tips.html"),
        ("Appliance Checklist: What to Inspect Before You Start", "page90_appliances-appliance-repair-checklist.html"),
        ("How Much Does Appliance Repair Cost in 2026?", "page96_appliances-appliance-repair-cost.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("Local Appliance Repair: How to Choose a Pro Near You", "page134_appliances-appliance-repair.html"),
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
    t = p["title"]
    d = p["desc"]
    print(f"{p['file']}: title={len(t)} desc={len(d)} faqs={len(p['faqs'])} related={len(p['related'])}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert len(p["faqs"]) == 4, p["file"] + " faq count"
    assert len(p["related"]) == 5 and len({u for _, u in p["related"]}) == 5, p["file"] + " related count"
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
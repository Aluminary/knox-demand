"""Batch 55: finish the three thinnest pages (page97 repair-service tips,
page99 repair-service services, page86 appliance repair tips)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page97_repair-service-repair-service-tips.html",
    "url": "page97_repair-service-repair-service-tips.html",
    "title": "Repair Service Tips: 10 Mistakes That Cost You Money",
    "desc": "Ten repair service mistakes that cost homeowners real money, from skipping the written quote to ignoring the warranty. What to ask and when to walk away.",
    "h1": "Repair Service Tips: 10 Mistakes That Cost You Money",
    "crumb": "Repair Services",
    "img": "img-repair-service.jpg",
    "alt": "A technician reviewing a repair estimate with a homeowner",
    "answer": "A repair service handles fixes for appliances, electronics, and home systems. Choosing the right provider means checking licensing, pricing, and warranty. The mistakes below are the ones that turn a small repair into a large, uncertain bill.",
    "body": """
<h2>Describe the problem the way the technician needs it</h2>
<p>A phone call that says "the washer is making a noise" sends the tech home with the wrong part. Give the appliance or system, the model and serial number if you can find them, when the problem started, what it sounds like or does, and anything you already tried. Mention water, electricity, gas, or heat if any of those are involved. A good description is not long; it is specific.</p>
<ul>
<li>Say when the problem started and whether it came on after a storm, a move, a repair, or nothing at all.</li>
<li>Describe the sound or behavior with words that point to a cause: grinding, humming, clicking, dripping, burning smell, no heat, short cycling.</li>
<li>Give the age of the unit and the last service or repair, even if it was a long time ago.</li>
<li>Take a photo or a short video of the error code, the leak, or the panel label.</li>
</ul>
<p>Then ask the one question that saves the most money: what do you need to see to give me a real estimate? If the answer is "nothing," you are about to pay for a guess.</p>

<h2>Ask for a diagnosis before you approve a price</h2>
<p>Most service calls start with a diagnostic fee. That is normal. The problem is when the fee is vague, uncredited, or used as a soft opening for a bigger repair. Ask four things before they start: how much the diagnosis costs, whether that amount goes toward the repair if you proceed, whether the estimate is written, and what happens if the diagnosis shows the unit is not worth fixing.</p>
<p>A written estimate should separate diagnosis, parts, labor, tax, and any trip or after-hours charge. It should say which parts are new, remanufactured, or used. It should give a range when the cause is not certain. If a technician will not put the scope in writing, that is information about the job, not just the paperwork.</p>

<h2>Do not sign a blank authorization</h2>
<p>The authorization form is where small jobs become large ones. Write a dollar limit on the approval, name the work, and say what happens if the repair will exceed it: they stop and call you. "Any necessary repairs" is not a limit. Neither is "labor and parts as needed." If the technician finds a problem you did not ask about, they can call you before touching it.</p>
<table>
<thead><tr><th>Situation</th><th>Risk if you sign vaguely</th><th>What to write instead</th></tr></thead>
<tbody>
<tr><td>No model number on the ticket</td><td>The tech guesses at parts and the quote drifts</td><td>Find the plate and write down model and serial before the call</td></tr>
<tr><td>Verbal estimate only</td><td>The final invoice is higher than the quote</td><td>Ask for the scope and a dollar limit in writing</td></tr>
<tr><td>Signed blank authorization</td><td>Unrelated work gets approved at the counter</td><td>Write the scope and a maximum; require a call to exceed it</td></tr>
<tr><td>No license or insurance check</td><td>You absorb the damage if someone is hurt or it fails</td><td>Ask for the trade license and certificate of insurance</td></tr>
<tr><td>Warranty promised by phone</td><td>The coverage is disputed later</td><td>Get parts, labor, and duration on the invoice</td></tr>
<tr><td>Old parts discarded</td><td>No way to verify the first repair</td><td>Ask for the failed parts before pickup</td></tr>
<tr><td>One quote on a very different scope</td><td>You compare prices for different jobs</td><td>Send the same written scope to three providers</td></tr>
<tr><td>Diagnostic fee with no credit</td><td>You pay twice for the same visit</td><td>Ask whether the fee applies to the repair</td></tr>
<tr><td>Repair approved after hours</td><td>Trip and staffing charges appear later</td><td>Ask about the total call-out price before scheduling</td></tr>
<tr><td>Test skipped before payment</td><td>The original symptom comes back in a week</td><td>Run a full cycle or use the fixture before the final payment</td></tr>
</tbody>
</table>

<h2>Check the license and insurance for the actual trade</h2>
<p>"Handyman" is not a license in every state, and it is not a guarantee of competence. Ask which license or registration applies to the work, whether the business carries liability insurance, and whether workers' coverage applies to anyone on your property. For gas, electrical panel work, structural work, and anything that affects a warranty, the trade license matters more than the review count. Keep the certificate or the license number with the invoice.</p>

<h2>Read the warranty before you need it</h2>
<p>A warranty is only as good as its fine print. Ask how long parts and labor are covered, whether the coverage is transferable if you sell the home, and whether using a non-approved part voids it. Get the warranty terms on the invoice, not just a verbal promise. If the repair was done under a manufacturer's warranty, keep the paperwork and the receipt for the parts.</p>

<h2>Keep the old parts and every receipt</h2>
<p>Ask for the failed parts before they leave the truck. Old parts let a second shop see what was done and whether the first repair addressed the cause. Keep the invoice, the estimate, the warranty card, and a photo of the serial plate. If the problem returns, that record is the difference between a coverage question and a paid-for-do-over.</p>

<h2>Do not let a large job hide a small cause</h2>
<p>Sometimes the expensive repair is correct. Sometimes it is a symptom. If a quote is much larger than you expected, ask what the least expensive fix that would solve the problem would be, and what happens if you choose that path. A second opinion is reasonable when the number is high, when the technician cannot explain the failure, or when the unit is near the end of its life. You are allowed to say "I need to think about it" and call back.</p>

<h2>Know the jobs that are not DIY and not a phone call</h2>
<p>Gas leaks, gas appliances, electrical panels, wiring inside walls, structural repairs, roof work near power lines, and sewage backups are stop-and-call-a-pro situations. So is anything that involves a carbon monoxide risk, a gas smell, or water near electrical equipment. A technician who says "just turn it off and try it" for one of those is not the person you want.</p>

<h2>Compare three quotes on the same scope</h2>
<p>Three quotes are useful only if they cover the same work. Ask each provider for the same written scope: the diagnosis, the parts, the labor, the warranty, and the total. If one quote is much lower, ask what is missing, not just why it is cheaper. The lowest number often excludes a part, a permit, a cleanup, or a diagnostic that is billed separately.</p>

<h2>Close the loop before you pay</h2>
<p>Test the repair before the final payment, not after. Run a full cycle, use the fixture, heat the space, or run the equipment through the task it was bought for. Check for leaks, unusual noise, and the original symptom. Keep the receipt and the warranty information together. If something fails inside the return window, call the same number and reference the invoice rather than starting a new conversation.</p>
""",
    "faqs": [
        ("How much should a diagnostic cost?", "It varies by market and job, often in the range of a normal service call. Ask the price and whether it is credited before they start."),
        ("Should I get three quotes or just pick the first?", "Three is a good target when the job is large or the cause is unclear. For a small, well-understood repair, one good local provider is often enough."),
        ("What if the repair costs more than the appliance is worth?", "Ask for the cost of repair versus replacement, including the new unit's delivery and setup. Sometimes the honest answer is replacement."),
        ("Can I refuse work after the diagnosis?", "Yes. Pay the diagnostic if that is the agreed fee, and decline the repair. Get the findings in writing so the next provider can build on them."),
    ],
    "before": "Have the model and serial number, the symptom, the age of the unit, and any prior invoice ready. Keep pets out of the work area and know where the shutoff is for water, gas, or power if the work involves it.",
    "cta_title": "Get a written estimate before you say yes",
    "cta_text": "Bring the symptom, the model number, and your budget to the first call. A clear scope is worth more than a fast answer.",
    "related": [
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
        ("Getting Help With Home Repairs: Helper, Handyman, or Pro?", "page174_help-help-repair.html"),
        ("Home Repair Basics: What to Fix Yourself vs. Call a Pro", "page194_fix-fix-repair.html"),
        ("Home Services: Which Type of Pro Do You Need? in Knoxville", "page114_services-service.html"),
    ],
})

PAGES.append({
    "file": "page99_repair-service-repair-services.html",
    "url": "page99_repair-service-repair-services.html",
    "title": "Repair Service Services: What to Expect and How to Choose",
    "desc": "What repair services cover, how in-home and pick-up work differs, how quotes and warranties are built, and how to spot a risky provider before you book.",
    "h1": "Repair Service Services: What to Expect and How to Choose",
    "crumb": "Repair Services",
    "img": "img-repair-service.jpg",
    "alt": "A repair technician explaining service options in a kitchen",
    "answer": "Repair service is not one thing. A technician who comes to your house, a shop that takes your appliance, and a company that coordinates a freelance worker all use the same words. The differences are in travel, turnaround, warranty, and who is responsible when something goes wrong.",
    "body": """
<h2>Start with what the service is actually doing</h2>
<p>Before you compare prices, decide which model fits the job. A diagnostic visit makes sense when the cause is unknown. A drop-off repair makes sense when the unit is portable and the shop has the parts. A mail-in service only makes sense when you can move the item safely and the turnaround fits your need. The same work can cost very different amounts depending on who carries it and where.</p>

<h2>Compare the service models before the price</h2>
<table>
<thead><tr><th>Model</th><th>How it works</th><th>Best for</th><th>Watch for</th></tr></thead>
<tbody>
<tr><td>In-home diagnostic</td><td>A technician comes to the house and identifies the cause</td><td>Unknown cause, one-off problem</td><td>Access, scheduling, and the diagnostic fee</td></tr>
<tr><td>In-home repair</td><td>The technician fixes the unit at your home</td><td>Most appliance and small-system repairs</td><td>A clear work area and a written scope</td></tr>
<tr><td>Shop repair</td><td>You drop the unit off and pick it up when it is done</td><td>Portable appliances and simple fixes</td><td>Transport, storage time, and pickup costs</td></tr>
<tr><td>Mail-in repair</td><td>The item is shipped to a facility</td><td>Electronics and small appliances</td><td>Shipping, return shipping, and delay</td></tr>
<tr><td>Maintenance plan</td><td>A recurring fee covers some service or visits</td><td> Homes with several older systems</td><td>What is actually covered and excluded</td></tr>
<tr><td>Handyman visit</td><td>A general worker handles small tasks</td><td>Hanging, patching, minor adjustments</td><td>Not a substitute for a licensed trade</td></tr>
<tr><td>Authorized dealer service</td><td>Brand-trained techs use genuine parts</td><td>Warranty work and complex brand systems</td><td>Higher cost and limited appointment times</td></tr>
<tr><td>Independent local shop</td><td>A local shop handles the work with its own staff</td><td>Everyday repairs and good value</td><td>Verify insurance and written warranty</td></tr>
<tr><td>Franchise or chain</td><td>A standardized process with brand support</td><td>Consistent service and parts access</td><td>Fees and availability vary by location</td></tr>
<tr><td>Emergency call-out</td><td>After-hours or urgent service</td><td>Active leaks, no heat, or safety issues</td><td>The highest call-out price</td></tr>
</tbody>
</table>

<h2>How the quote is put together</h2>
<p>A quote usually has four parts: a diagnostic or trip charge, labor at an hourly rate or a flat price, parts at a price that may include a markup, and tax. Some providers add a call-out fee, a disposal fee, or a permit fee. Ask for the total and the parts breakdown. A low labor rate with a high parts markup can cost more than the reverse. The number that matters is the total for the same scope, not the hourly rate alone.</p>

<h2>Have the information ready before the visit</h2>
<ul>
<li>Model and serial number, usually on a plate inside the door, behind the panel, or on the back.</li>
<li>Age of the unit and the date of the last repair or service.</li>
<li>What it does, what it fails to do, and when it started.</li>
<li>Error codes, photos, or a short video.</li>
<li>Any prior invoice, warranty card, or receipt for parts.</li>
<li>Access details: gate code, parking, elevator, pets, and whether you will be home.</li>
</ul>

<h2>Ask what happens during the visit</h2>
<p>A good visit is not just a person opening a panel. You should hear what was checked, what was found, and what the options are. Ask them to show you the failed part or the test result when it is safe to do so. If the diagnosis changes the scope, you should hear the new price before the work starts, not after.</p>

<h2>Know the finish line</h2>
<p>Before the final payment, confirm the work that was promised, test the repair, and ask for the invoice with the parts and labor separated. Keep the warranty document. If the provider will not let you test the work or will not put the warranty in writing, treat that as a reason to pause. A repair that cannot be demonstrated is a repair you are trusting on faith.</p>

<h2>Watch for the service red flags</h2>
<ul>
<li>No written quote or a quote that changes before the work starts.</li>
<li>Pressure to replace a unit that may be repairable, with no cost comparison.</li>
<li>A license number they cannot give you or an insurance certificate that does not match the business name.</li>
<li>Cash-only payment or a request to pay before the diagnosis.</li>
<li>No interest in the failed parts or in explaining the cause.</li>
<li>A warranty that exists only verbally.</li>
</ul>

<h2>Plan for the follow-up</h2>
<p>Ask what the return window is and how to call back if the same problem returns. Write down the technician's name or the service ticket number. If the repair involves a warranty from the parts manufacturer, keep that document separate from the invoice. A follow-up call a week later is normal and does not mean you are difficult; it is how you find out whether the fix held.</p>

<h2>What changes the price</h2>
<table>
<thead><tr><th>Factor</th><th>Why it matters</th><th>What to ask</th></tr></thead>
<tbody>
<tr><td>Type of unit</td><td>Large or heavy units need transport and more labor</td><td>Ask for a firm total, not an hourly range</td></tr>
<tr><td>Cause of failure</td><td>A complex diagnosis takes more time</td><td>Ask for the diagnosis in writing</td></tr>
<tr><td>Part type</td><td>OEM, remanufactured, and aftermarket parts differ</td><td>Ask which part will be used and why</td></tr>
<tr><td>Age and condition</td><td>Rust or repeated failures add parts and risk</td><td>Ask for a repair-versus-replace view</td></tr>
<tr><td>Access</td><td>Stairs, narrow doors, or no parking add time and equipment</td><td>Mention access before booking</td></tr>
<tr><td>Timing</td><td>Evenings, weekends, and holidays cost more</td><td>Ask for the after-hours rate up front</td></tr>
<tr><td>Location</td><td>A long drive or remote area adds a trip charge</td><td>Ask whether travel is included</td></tr>
<tr><td>Warranty</td><td>Manufacturer or parts warranty may not cover labor</td><td>Ask who pays for return visits</td></tr>
<tr><td>Scope</td><td>Diagnosis, repair, and installation are different jobs</td><td>Confirm what is included in the total</td></tr>
<tr><td>Follow-up</td><td>A returning problem can mean a second call-out</td><td>Ask about the return window and warranty labor</td></tr>
</tbody>
</table>
""",
    "faqs": [
        ("What is the difference between a repair service and a handyman?", "A repair service focuses on diagnosing and fixing a specific system or appliance. A handyman handles a range of smaller general tasks. The trade license and the scope should decide who you call."),
        ("Should I move an appliance to a shop myself?", "Only if it is safe and practical to move. A refrigerator, water heater, or gas appliance usually needs a technician. Ask the shop what they require before you try."),
        ("Why do repair quotes vary so much?", "Parts, labor rates, markups, trip charges, and the diagnosis itself vary. Compare the total for the same written scope, not one line of the quote."),
        ("What if I am not home when the technician comes?", "Ask about the policy before booking. Some providers require access or a key, and some will not start without someone there. Confirm parking, gate codes, and who will let them in."),
    ],
    "before": "Clear a path to the unit, secure pets, and have the model or serial number ready. If the work involves gas, water, or electricity, know where the shutoff is and do not let anyone start a job you have not approved in writing.",
    "cta_title": "Compare the whole job, not the hourly rate",
    "cta_text": "Ask for the diagnosis, the parts, the labor, the warranty, and the total in one written quote. Then decide.",
    "related": [
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
        ("Toilet Repair Services: When a Plumber Pays Off in Knoxville", "page258_toilet-toilet-repair-services.html"),
        ("Home Services: Which Type of Pro Do You Need? in Knoxville", "page114_services-service.html"),
        ("Getting Help With Home Repairs: Helper, Handyman, or Pro?", "page174_help-help-repair.html"),
    ],
})

PAGES.append({
    "file": "page86_appliances-appliance-repair-tips.html",
    "url": "page86_appliances-appliance-repair-tips.html",
    "title": "Appliance Repair Tips: 10 Mistakes Homeowners Make",
    "desc": "Appliance repair mistakes that waste money, from buying parts before diagnosis to ignoring water near an electrical circuit. What to check and when to stop.",
    "h1": "Appliance Repair Tips: 10 Mistakes Homeowners Make",
    "crumb": "Appliances",
    "img": "img-appliance.jpg",
    "alt": "An open refrigerator with a technician checking the thermostat",
    "answer": "The part is the last step, not the first. Most appliance problems start with a symptom that can be narrowed down for free, and many failures are caused by something simple that was never cleaned or checked. These tips keep you from buying the wrong part or turning a small fault into a safety issue.",
    "body": """
<h2>Start with the symptom, not the part</h2>
<p>A refrigerator that is warm may have a bad seal, a blocked condenser, a failing fan, or a control problem. A washer that does not drain may have a clog, a stuck pump, or a loose hose. If you buy the most popular part first, you may spend money twice and still not fix the problem. Write down what the appliance does and what it fails to do before you order anything.</p>

<h2>Check the basics that are free</h2>
<ul>
<li>Confirm the appliance is plugged in and the breaker or GFCI has not tripped.</li>
<li>Check the settings, cycle, and any error code in the manual or on the display.</li>
<li>Empty the lint trap, clean the filter, and check the drain hose for a kink or clog.</li>
<li>Look for a closed door, lid, or switch that stops the cycle.</li>
<li>Check water supply valves and drain connections for leaks or kinks.</li>
</ul>

<h2>Do not reset a safety device and call it fixed</h2>
<p>A thermal fuse, a float switch, a door switch, or a high-limit control is there to stop a problem. Bypassing it or repeatedly resetting it can turn a small fault into a fire, a flood, or an electrical hazard. If the appliance keeps tripping a breaker or blowing a fuse, stop using it and call a technician. That is a circuit problem, not a nuisance.</p>

<h2>Clean what clogs before you replace what breaks</h2>
<p>Many appliance failures are maintenance failures. A condenser coil packed with dust makes a fridge work harder and warm up. A loaded washer with a clogged filter leaves residue and odors. A dryer with a blocked vent overheats and becomes a fire risk. Clean the parts the manual points to, and do the walk-around before the part order.</p>

<h2>Match the part to the exact model</h2>
<p>Appliance parts are not interchangeable across similar models. Use the model and serial number, not just the brand and the appliance type. Ask whether the part is new, remanufactured, or compatible, and keep the receipt. If a part is unavailable, ask what the equivalent is and whether the repair is still worth doing. A part that fits but is not rated for the appliance is a future failure.</p>

<h2>Know the repair window before you commit</h2>
<p>A repair makes sense when the cost is reasonable relative to the value of the unit and the unit is otherwise sound. A common rule of thumb is to consider replacement when the repair approaches half the cost of a new unit, especially if the appliance is near the end of its expected life. That rule is not a law. A high-end fridge with a cheap seal repair is a different decision from a basic dryer with a failed control board.</p>
<table>
<thead><tr><th>Symptom</th><th>Likely cause</th><th>Safe first check</th><th>Stop point</th></tr></thead>
<tbody>
<tr><td>Fridge not cold</td><td>Evaporator fan, condenser, seal, or control</td><td>Check the thermostat and settings</td><td>Compressor or electrical fault</td></tr>
<tr><td>Freezer not cold</td><td>Defrost system, fan, or door seal</td><td>Check the gasket and ice buildup</td><td>Compressor or sealed system</td></tr>
<tr><td>Fridge leaking</td><td>Clogged defrost drain</td><td>Check the drain and gasket</td><td>Sealed system or control</td></tr>
<tr><td>Washer not draining</td><td>Drain hose, pump, or filter</td><td>Clean the filter and check the hose</td><td>Pump or control</td></tr>
<tr><td>Washer not filling</td><td>Inlet valves, hose, or lid switch</td><td>Check water and hoses</td><td>Valve or control</td></tr>
<tr><td>Washer leaking</td><td>Door seal, pump, or hoses</td><td>Check hoses and the lid</td><td>Drum or control</td></tr>
<tr><td>Dryer not heating</td><td>Heating element, thermal fuse, or venting</td><td>Check the vent and lint trap</td><td>Element or gas circuit</td></tr>
<tr><td>Dryer overheating</td><td>Blocked vent</td><td>Clean the vent and lint trap</td><td>Motor or thermal cutoff</td></tr>
<tr><td>Oven not heating</td><td>Bake element, igniter, or control</td><td>Check the element and settings</td><td>Gas or control board</td></tr>
<tr><td>Range not lighting</td><td>Igniter or gas supply</td><td>Check the igniter and supply</td><td>Gas leak or valve</td></tr>
<tr><td>Dishwasher not draining</td><td>Filter, drain hose, or pump</td><td>Clean the filter and check the hose</td><td>Pump or control</td></tr>
<tr><td>Microwave not running</td><td>Door switch, fuse, or control</td><td>Check the door and settings</td><td>High-voltage circuit</td></tr>
</tbody>
</table>

<h2>Do the DIY jobs that are actually safe</h2>
<p>Unplugging the appliance, cleaning filters, replacing a drain hose, tightening a loose latch, and swapping a user-accessible filter are reasonable homeowner tasks. Anything inside the electrical panel, the gas line, the high-voltage microwave circuit, or the sealed refrigeration system is not. If the repair requires removing a panel to reach a component, that is the line. You can be handy and still not the right person for that job.</p>

<h2>Test under load, not just at the plug</h2>
<p>A repair that works on the bench may fail in the kitchen. Run a full cycle or a full heating cycle, check for leaks, listen for new noises, and watch the temperature or the drain. For a fridge, check the compartment after a few hours, not one minute. For a dryer, check the air flow at the vent. The test should look like the use the appliance was bought for.</p>

<h2>Keep a simple log</h2>
<p>Write down the date, the symptom, the part or service, and the result. If the same problem returns in six months, the log tells you whether the first repair addressed the cause. It also helps if the appliance is still under warranty or if you need a second opinion. A note in a phone is enough.</p>

<h2>When the repair stops making sense</h2>
<p>Repeated failures on the same component, a control board that keeps failing, a sealed system leak, or a repair quote near the cost of a new unit are all signs to compare replacement. Include delivery, installation, and the disposal of the old unit. Sometimes the best repair is the one that lets you replace a failing appliance with a more efficient one, but make that comparison on the total cost, not the monthly payment alone.</p>
""",
    "faqs": [
        ("How do I know which appliance part I need?", "Use the exact model and serial number from the data plate. Cross-check the part number against the manufacturer's diagram, and confirm whether the part is new or remanufactured."),
        ("Can I reset a breaker that keeps tripping?", "Try it once. If it trips again, stop resetting it and call an electrician or appliance technician. Repeated tripping can mean a fault in the appliance or the circuit."),
        ("Is it worth repairing a dryer or fridge near ten years old?", "It depends on the repair and the remaining life. A simple part with a low quote is often worth it; a sealed system or control board repair may not be. Compare the total to replacement."),
        ("What should I do before calling for service?", "Note the symptom, the model and serial number, the age, and what you have already checked. Have the manual or error code ready. That saves diagnostic time and helps the technician bring the right part."),
    ],
    "before": "Unplug the appliance or turn off the breaker before you inspect anything beyond the outside. If you smell gas, hear arcing, or see water near electricity, stop and leave the area.",
    "cta_title": "Diagnose before you buy the part",
    "cta_text": "Write the symptom, check the free basics, and match the part to the exact model. A correct repair is cheaper than a correct part on the wrong machine.",
    "related": [
        ("How to Repair Common Home Appliances | Knox Demand", "page146_appliances-appliance-repair-guide.html"),
        ("How to Repair Common Appliances: Washers, Dryers, and More", "page134_appliances-appliance-repair.html"),
        ("Appliance Checklist: What to Inspect Before You Start", "page90_appliances-appliance-repair-checklist.html"),
        ("How Much Does Appliance Repair Cost in 2026? (Real Ranges)", "page96_appliances-appliance-repair-cost.html"),
        ("Appliances Appliance Services: What to Expect and How to Choose", "page98_appliances-appliance-repair-services.html"),
    ],
})

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    print(f"{p['file']}: title={len(t)} desc={len(d)}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and h.count("<tr>") >= 9, p["file"] + " table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"  ok words={words} rows={h.count('<tr>')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
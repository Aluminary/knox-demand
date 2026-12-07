"""Batch 40: AC repair, handyman services, and dry cleaning guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page45_hvac-ac-repair.html",
    "url": "page45_hvac-ac-repair.html",
    "title": "AC Repair: Diagnose Warm Air, Ice, and Weak Cooling",
    "desc": "An AC that blows warm air, ices up, or cools weakly has a filter, airflow, thermostat, or refrigerant issue. Check the simple causes first, then call a pro.",
    "h1": "How to Fix an AC That Blows Warm Air, Ices Up, or Cools Weakly",
    "crumb": "HVAC",
    "img": "img-air-conditioner.jpg",
    "alt": "An outdoor air conditioning unit beside a house with the condenser coils visible",
    "answer": "An AC that blows warm air, ices up, or cools weakly usually has a blocked airflow path, a dirty filter, a thermostat setting, or a refrigerant problem. Check the filter, the thermostat, the outdoor unit, and the breaker before you call. Refrigerant work and compressor repairs belong to a technician.",
    "body": """
<h2>What an AC repair covers</h2>
<p>An air conditioner moves heat from inside the house to the outside. The main parts are the compressor, the condenser coil outdoors, the evaporator coil indoors, the blower motor, the refrigerant lines, the thermostat, and the control board. A repair covers the part that is failing: a capacitor, a fan motor, a dirty coil, a stuck thermostat, a refrigerant leak, or a compressor that will not start.</p>
<p>It does not cover a full system replacement, a new ductboard, or a refrigerant line that needs to be re-routed. Those are bigger jobs with a different quote. It also does not include adding refrigerant to a sealed system that is not leaking. A technician should find and fix the leak first, then charge the system to the manufacturer's spec.</p>

<h2>Start with the symptom</h2>
<p>Write down what the system does before you change anything. Does the indoor air feel warm or just cool? Is the outdoor unit running, or is it silent? Is the air from the vents weak, or strong but not cold? Is there ice on the copper lines or on the outdoor unit? Is water dripping inside? Each symptom points to a different place, and a technician will ask the same questions.</p>
<p>Warm air with the outdoor unit running often points to low refrigerant, a dirty condenser, a failing compressor, or a thermostat problem. Warm air with the outdoor unit silent often points to power, a breaker, a capacitor, or a thermostat call. Ice on the lines usually means low airflow or low refrigerant, and both need to be separated before anyone adds charge. Water inside can be a clogged drain line or a frozen evaporator coil.</p>

<h2>Check the simple causes first</h2>
<p>Replace or clean the air filter. A filter packed with dust cuts airflow, lowers capacity, and can freeze the evaporator coil. Use the size the manual specifies, and check it monthly during heavy use.</p>
<p>Confirm the thermostat is in COOL, the setpoint is several degrees below the room temperature, and the fan is set to AUTO rather than ON. A fan set to ON runs the blower even when the compressor is off, so you feel warm air and think the system is dead. Check the batteries on a battery thermostat, and check the breaker and the disconnect at the outdoor unit. A flipped disconnect is common after storms and is easy to miss.</p>
<p>Look at the outdoor unit. Clear at least two feet of space around it for airflow. Remove leaves, grass, and cottonwood fluff from the top and sides. Do not stack anything against the cabinet. If the fan is not spinning, do not reach into the unit; the blades can be under voltage and the motor may be seized.</p>

<h2>Clean the coils and clear the airflow</h2>
<p>Turn the system off at the breaker and the disconnect before you clean the outdoor coil. Rinse the coil from the inside out with a garden hose at low pressure, working from the top down. A pressure washer can bend the fins and block the coil, so keep the distance and the pressure low. Let the coil dry before you restore power.</p>
<p>Inside, the evaporator coil is harder to reach. It sits in the air handler or furnace plenum. If it is dirty or frozen, a technician can clean it and check the blower wheel and drain pan. Do not spray chemicals into the indoor unit unless you know the product and the manufacturer's instructions. A frozen coil usually means an airflow or refrigerant problem, and scraping the ice off without fixing the cause just delays the next freeze.</p>

<h2>Refrigerant, capacitors, and the limits of DIY</h2>
<p>Refrigerant is a regulated material. A system that is low on charge has a leak, and the leak has to be found and repaired. A technician uses gauges, a micron meter, and an electronic leak detector. Adding refrigerant without finding the leak just empties out again and can damage the compressor.</p>
<p>A run capacitor or a fan motor is a common homeowner replacement on some systems, but only if you can identify the part, match the rating, and follow the discharge procedure. Capacitors can hold a charge after power is off. If you are not comfortable testing with a multimeter and discharging the cap, leave it to a technician. The same goes for a compressor, a condenser fan motor, or any work inside the electrical panel.</p>

<h2>What AC repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Service call and diagnosis</td><td>$100-$250</td></tr>
<tr><td>Air filter replacement</td><td>$15-$60</td></tr>
<tr><td>Thermostat replacement</td><td>$100-$400</td></tr>
<tr><td>Capacitor replacement</td><td>$150-$400</td></tr>
<tr><td>Condenser coil cleaning</td><td>$150-$500</td></tr>
<tr><td>Refrigerant leak repair and charge</td><td>$300-$1,500 depending on the leak</td></tr>
<tr><td>Compressor replacement</td><td>$1,200-$2,500+</td></tr>
<tr><td>System replacement</td><td>$4,000-$12,000+ depending on size and efficiency</td></tr>
</table>
<p>Prices vary with the size of the system, the access, and whether the work is a swap or a full repair. A capacitor or a thermostat is a small part. A compressor or a new system is a different decision. Ask for the failed part, the gauge readings, and the fault code or the test result that supports the diagnosis. A quote that says only AC repair without a cause is not useful.</p>

<h2>When to stop and call an HVAC technician</h2>
<p>Stop at refrigerant, the compressor, the condenser fan motor, or any repair that opens the electrical box. Stop if you smell burning, see scorch marks, hear grinding from the outdoor unit, or if the system ices up again after you clear it. Stop if the breaker trips repeatedly, if the air is not cold after a filter and thermostat check, or if the system is from an older model that is more expensive to repair than replace. A technician can test the refrigerant, the capacitors, the compressor, and the controls, and can tell you whether the repair is worth the cost.</p>
""",
    "before": "Turn the thermostat to OFF and shut the breaker to the outdoor unit before you open any panel or inspect the coils. Do not add refrigerant, bypass a safety switch, or work inside the electrical box. If you smell hot plastic, hear grinding, or see ice forming fast, stop and call an HVAC technician.",
    "faqs": [
        ("Why does my AC blow warm air when the outdoor unit is running?", "Often low refrigerant, a dirty condenser, a failing compressor, or a thermostat problem. Check the filter, the thermostat setting, and the outdoor airflow, then have a technician test the refrigerant and the compressor."),
        ("Can I add refrigerant myself?", "No. Refrigerant is a regulated material, and a system that is low on charge has a leak. A technician should find and repair the leak, then charge the system to the manufacturer's spec."),
        ("Why is ice forming on my AC lines?", "Usually low airflow or low refrigerant. Change the filter, check the thermostat and the blower, and turn the system off to let the ice melt. If it ices again, call a technician; do not keep scraping the ice."),
        ("How much does AC repair cost?", "Service calls run about $100-$250, a capacitor or thermostat often $100-$400, a leak repair and charge $300-$1,500, and a compressor or a new system $1,200-$12,000+. Access and the failed part change the price."),
    ],
    "cta_title": "Get your AC cooling again",
    "cta_text": "Start with the filter, the thermostat, the breaker, and the outdoor airflow. If the system still blows warm air, ices up, or trips a breaker, call an HVAC technician and ask for a diagnosis in writing before approving the work.",
    "related": [
        ("How Your HVAC System Works: Complete Guide", "page09-hvac-system.html"),
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
        ("How to Fix HVAC Duct Work and Poor Air Flow", "page33_hvac-duct-repair.html"),
        ("Heat Pump Repair: Fix Icing, No Heat, and Weak Cooling", "page44_hvac-heat-pump-repair.html"),
        ("How to Reduce HVAC Energy Use and Fix Common Problems", "page62_hvac-energy-repair.html"),
    ],
})

PAGES.append({
    "file": "page116_handyman-services-handyman-near-me.html",
    "url": "page116_handyman-services-handyman-near-me.html",
    "title": "Handyman Services Near Me: What to Ask and How to Hire",
    "desc": "A handyman handles small repairs that do not need a licensed trade. Scope the work, compare written quotes, confirm insurance, and know which jobs need a pro.",
    "h1": "How to Hire a Handyman: Scope, Quotes, and the Work to Skip",
    "crumb": "Handyman",
    "img": "img-handyman-tools.jpg",
    "alt": "A handyman organizing tools on a workbench in a clean garage",
    "answer": "A handyman handles small repairs and jobs that do not need a licensed trade: drywall patches, fence repairs, fixture swaps, caulking, and minor carpentry. Scope the work, ask for a written quote with the tasks and materials listed, and confirm insurance and permits. Large jobs, gas, electrical panel work, and structural repairs belong to a licensed trade.",
    "body": """
<h2>What a handyman does and does not do</h2>
<p>A handyman is a general handyperson for small jobs that do not need a licensed trade. Common work includes drywall patching, hanging shelves and cabinets, fence repairs, caulking, changing light fixtures, replacing faucet aerators, patching drywall, and minor carpentry. The value is one person for a list of small tasks instead of five service calls.</p>
<p>A handyman is not a substitute for a licensed electrician, plumber, HVAC technician, or contractor for structural work. Gas lines, electrical panels, structural walls, roofing replacements, and major plumbing are licensed or permitted work in most places. A good handyman will tell you when a job is outside their scope and refer you to someone who does it.</p>

<h2>Scope the job before you call</h2>
<p>Write the work as a list, not a feeling. "Fix the drywall hole in the hall and repaint it" is a scope. "Help around the house" is not. Include the location, the size of the patch, the paint color and sheen, the hardware, and the finish you want. If the job includes moving furniture, protecting floors, or disposing of debris, say so.</p>
<p>Send photos and measurements when you can. A photo of the wall, the fixture, or the fence tells the handyman more than a paragraph. If the work is in a rental, get the landlord's approval in writing before anyone starts. If it is in a shared building, ask about access, parking, and working hours.</p>

<h2>Questions to ask before you hire</h2>
<p>Ask how long they have worked in Knoxville, whether they carry liability insurance, and whether they are licensed for the specific work. Ask for two or three recent jobs similar to yours, and ask to see a finished example if the work is visible. Ask what the quote includes and what it leaves out, and whether materials are included or billed at cost with a markup.</p>
<p>Ask about the schedule, the start date, and what happens if the job runs longer than expected. Ask how they handle a change order, and whether the price is fixed or hourly. A handyman who answers these questions plainly is usually easier to work with than one who gives a ballpark and disappears.</p>

<h2>Quotes, pricing, and payment</h2>
<p>Get at least two quotes for anything over a few hundred dollars. Compare the scope, not just the number. A lower quote that leaves out paint, hardware, or cleanup is not a lower price. Ask for a written quote with the tasks, materials, labor, and a total. Confirm whether tax and permit fees are included.</p>
<p>For small jobs, a deposit is normal, but a large deposit up front is a warning sign. For bigger jobs, a written agreement with a schedule and a final payment tied to completion is better. Avoid paying the full amount before the work is done. Keep the quote, the text messages, and the receipt.</p>

<h2>What to skip and who to call instead</h2>
<p>Skip gas appliance work, electrical panel work, structural repairs, roofing replacement, and anything a permit is required for unless the person is licensed and insured for it. A handyman may be able to install a ceiling fan after turning off the power, but a bad connection can be a fire risk. If the job feels bigger than the quote, get a licensed trade opinion before you approve the work.</p>
<p>Also be careful with work inside a wall or ceiling that needs a permit. A handyman can patch the hole, but the inspection and the rough-in belong to the right trade. If the work fails inspection, the cost to fix it is usually higher than doing it correctly the first time.</p>

<h2>What handyman work costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Small repair, under one hour</td><td>$75-$150</td></tr>
<tr><td>Drywall patch and paint, small</td><td>$150-$400</td></tr>
<tr><td>Hanging shelves or cabinets</td><td>$100-$350</td></tr>
<tr><td>Fence repair, short section</td><td>$200-$600</td></tr>
<tr><td>Caulking and weather sealing, room</td><td>$150-$500</td></tr>
<tr><td>Door adjustment or hinge repair</td><td>$100-$300</td></tr>
<tr><td>Gutter cleaning and minor repairs</td><td>$150-$500</td></tr>
<tr><td>Full-handyman day rate</td><td>$400-$700</td></tr>
</table>
<p>Prices vary by the size of the job, the access, and whether materials are included. A one-hour patch is not the same job as a half-day of trim work. Ask for a written total, confirm what happens if the work takes longer, and keep the agreement for your records.</p>

<h2>When to stop and hire a licensed trade</h2>
<p>Stop when the work needs a permit, a gas connection, a panel, or a structural member. Stop if the handyman cannot show insurance, if the quote changes after work starts without a written change order, or if the work is behind schedule and the person is not reachable. A licensed trade costs more for the same small job, but the inspection and the warranty are different. If the job is a one-hour patch, the handyman is the right call. If it is a wall that needs a new stud, it is not.</p>
""",
    "before": "Get a written scope and quote before work starts. Confirm the handyman carries liability insurance and that any permit-required work is handled by the right trade. Do not let anyone start gas, electrical panel, or structural work without the proper license.",
    "faqs": [
        ("What is the difference between a handyman and a contractor?", "A handyman handles small general repairs, while a contractor usually handles larger projects, trades, and permitted work. The license and insurance requirements vary by job and by state."),
        ("Should I pay a deposit to a handyman?", "A small deposit is common, but a large deposit up front is a warning sign. For bigger work, use a written agreement with a schedule and pay the final amount after the work is complete."),
        ("Can a handyman do electrical work?", "Sometimes minor work like swapping a light fixture, but not panel work or anything that requires a permit. Ask about licensing and insurance, and call a licensed electrician for anything beyond a simple fixture swap."),
        ("How much does handyman work cost in Knoxville?", "Small jobs often run $75-$150, drywall patches and paint $150-$400, and a full day $400-$700. Prices depend on the scope, materials, and access, so compare written quotes."),
    ],
    "cta_title": "Hire the right person for the job",
    "cta_text": "Browse more home repair and service guides, or ask a local handyman for a written quote that lists the tasks, materials, and a total before any work starts.",
    "related": [
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
        ("Contractor: Licensing, Scope, and How to Get a Fair Bid", "page140_contractors-contractors.html"),
        ("Home Improvement: Plan the Job Before You Buy Anything", "page134_home-improvement-home-improvement.html"),
        ("DIY Home Projects: Plan the Job and Know When to Stop", "page153_DIY-diy.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page122_dry-cleaning-dry-cleanings-near-me.html",
    "url": "page122_dry-cleaning-dry-cleanings-near-me.html",
    "title": "Dry Cleaning Near Me: How to Choose a Reliable Cleaner",
    "desc": "Dry cleaning is for fabrics that should not be washed with water. Learn what to send, how to choose a cleaner, and what to do if an item comes back damaged.",
    "h1": "How to Choose a Dry Cleaner and Prepare Clothes for Pickup",
    "crumb": "Cleaning",
    "img": "img-dry-cleaning.jpg",
    "alt": "Folded clothes and a dry cleaning ticket on a cleaning counter",
    "answer": "Dry cleaning is for fabrics and finishes that should not be washed with water. The cleaner does the solvent work; you decide what to send, how to label it, and whether a stain should be treated before pickup. Choose a cleaner by the items it handles, its turnaround, and how it talks about stains and missing items.",
    "body": """
<h2>What dry cleaning is and what it is not</h2>
<p>Dry cleaning uses a solvent instead of water to clean fabrics that would shrink, bleed, or lose shape in a wash. The solvent is distilled and filtered, and the garment is dried and pressed. It is not a magic stain remover, and it is not the right choice for every fabric. Always read the care label first.</p>
<p>Some "dry clean only" labels are conservative, and some items can be hand washed. Others, like certain wool coats, suits, and dresses with structured parts, need a cleaner. A dry cleaner can also tell you whether a stain is removable, but no cleaner can guarantee every stain, especially if it has been sitting for a long time or has been ironed.</p>

<h2>What to send and how to prepare it</h2>
<p>Sort by color and fabric, and remove anything that should not go in the same load, such as items with strong odors or items with loose buttons. Check pockets for receipts, pens, and tissues. Point out stains, tears, missing buttons, and repairs before the cleaner starts. If a garment has a delicate construction, a lining that might be damaged, or a value that matters, ask about their handling and their policy for lost or damaged items.</p>
<p>Do not dry clean a garment that has visible fire damage, heavy smoke, or a chemical spill without telling the cleaner. Some contaminants need special handling, and a cleaner should not be expected to reverse damage. If the item is a family heirloom or has sentimental value, ask about their experience and consider a specialist.</p>

<h2>How to choose a cleaner</h2>
<p>Look at the items they handle, the turnaround time, and how they communicate. A cleaner who tells you what they can and cannot do is more useful than one who promises everything. Ask whether they use per-item pricing, whether they pick up, and whether they offer a guarantee for missing or damaged items.</p>
<p>Check the location and the hours. If you are dropping off a coat before a trip, ask about the rush option and the cost. If you are sending a large order, ask about a consolidated pickup or delivery. Read the reviews with a critical eye, and call if the answers to simple questions are vague.</p>

<h2>Pricing, turnaround, and pickup</h2>
<p>Prices vary by item, fabric, and the type of cleaning. Shirts, pants, and dresses usually cost less than suits, coats, and formal wear. Delicate items, items with pleats, and items that need special pressing cost more. Ask whether the price includes pressing, and whether a stain treatment is extra.</p>
<p>Turnaround is often a few days, but it depends on the cleaner and the season. Pick up by the ticket, check the item before you leave the counter, and look for stains, seams, buttons, and odors. If something is wrong, speak to the manager on the spot and get the issue in writing. Keep the receipt until the item is confirmed clean.</p>

<h2>If a cleaned item comes back damaged</h2>
<p>Tell the cleaner right away, and describe the problem. Do not return the item to general use until the issue is resolved. A cleaner may offer repair, re-cleaning, or a refund, depending on the cause and their policy. Keep the ticket, the receipt, and photos of the damage. If the item was already damaged before cleaning, the cleaner may not be responsible, which is why you point out existing problems at drop-off.</p>

<h2>What dry cleaning costs</h2>
<table>
<tr><th>Item or service</th><th>Typical cost</th></tr>
<tr><td>Shirt, per item</td><td>$3-$10</td></tr>
<tr><td>Pants or skirt, per item</td><td>$5-$15</td></tr>
<tr><td>Dress or blouse, per item</td><td>$8-$25</td></tr>
<tr><td>Suit or coat, per item</td><td>$15-$40+</td></tr>
<tr><td>Delicate or heavily structured item</td><td>$25-$75+</td></tr>
<tr><td>Stain treatment, if needed</td><td>$5-$20+</td></tr>
<tr><td>Rush service</td><td>Added fee, often $5-$15 per item</td></tr>
<tr><td>Pickup or delivery</td><td>$10-$30+ depending on area</td></tr>
</table>
<p>Prices vary by location, fabric, and the cleaner. Ask for a per-item price before you bag a large order, and confirm whether the quote covers pressing and any simple repairs. A cheaper per-item price is not always cheaper if the turnaround is slow or the cleaner cannot handle the fabric.</p>

<h2>When to wash at home instead</h2>
<p>Many garments can be hand washed or machine washed on a gentle cycle if the care label allows it. Check the label for a basin symbol, a hand symbol, or a temperature. Use a gentle detergent, cold water, and a clothesline or a low-heat dryer setting. Air-dry structured items and anything that may shrink. If you are unsure, a short test wash on an inside seam can tell you whether the color bleeds, but it is not a guarantee for every fabric.</p>
""",
    "before": "Read the care label before you bag anything. Point out stains, repairs, and delicate construction at drop-off, and ask for the item back by name. Do not dry clean a garment with a visible fire or water damage, a button that is already loose, or a cleaning instruction you do not understand.",
    "faqs": [
        ("How do I know if something needs dry cleaning?", "Read the care label and check the fabric. If it says dry clean only, or if the item has structure, wool, silk, or a delicate finish, use a cleaner. When unsure, ask the cleaner or try a gentle home method first."),
        ("Can dry cleaning remove all stains?", "Many stains improve or come out, but some set or become permanent, especially if the garment was ironed or the stain sat for a long time. Point out the stain early and be realistic about the result."),
        ("How should I store dry cleaned clothes?", "Use proper hangers or breathable covers, and keep the wardrobe clean, dry, and away from direct sun. Let items air out before long storage, and avoid plastic covers that can trap moisture."),
        ("How much does dry cleaning cost?", "Shirts often run $3-$10, pants and skirts $5-$15, dresses $8-$25, and suits or coats $15-$40 or more. Delicate items, rush service, and pickup add cost, so ask for a per-item price."),
    ],
    "cta_title": "Get your clothes cleaned and picked up",
    "cta_text": "Compare local cleaners by the items they handle, their turnaround, and their pricing. Ask for a per-item quote before you bag a large order, and keep the ticket until the item is confirmed clean.",
    "related": [
        ("Dry Cleaning: How to Prepare Garments and Choose a Cleaner", "page104_dry-cleaning-dry-cleaning.html"),
        ("Clothing Repair: Sewing, Hems, Zippers, and Stains", "page160_clothing-clothing-repairs.html"),
        ("How to Repair Fabric: Tears, Holes, and Stretched Seams", "page174_fabric-fabric-repair.html"),
        ("How to Repair a Clothes Dryer: Heat, Vent, and Drum", "page168_dryer-dryer-repairs.html"),
        ("How to Repair Common Appliances: Washers, Dryers, and More", "page134_appliances-appliance-repair.html"),
    ],
})

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t))
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d))
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 7, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
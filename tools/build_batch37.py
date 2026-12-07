"""Batch 37: heat pump, clothing, and optical repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page44_hvac-heat-pump-repair.html",
    "url": "page44_hvac-heat-pump-repair.html",
    "title": "Heat Pump Repair: Fix Icing, No Heat, and Weak Cooling",
    "desc": "Heat pump repair usually starts with the thermostat, a dirty filter, or ice on the outdoor unit. Learn the defrost cycle and the parts that fail first.",
    "h1": "Heat Pump Repair: Diagnose the Outdoor Unit Before You Call a Tech",
    "crumb": "Heat Pumps",
    "img": "img-heat-pump.jpg",
    "alt": "A heat pump outdoor unit beside a concrete pad with a clear space around the coils",
    "answer": "A heat pump is a reversible air conditioner. In heating mode it moves heat from outdoor air into the house. That is why the outdoor coil can frost over in cold weather, and why a heat pump that stops heating is often a defrost, thermostat, or airflow problem rather than a dead compressor. The checks below run from the thermostat to the outdoor unit and stop where a technician should take over.",
    "body": """
<h2>What heat pump repair covers</h2>
<p>A heat pump has one system that heats and cools. A reversing valve changes which coil gets the hot gas. A control board calls the defrost cycle when the outdoor coil drops below a set condition. A thermostat decides when to run the compressor, the indoor fan, and the backup heat. A repair can be as small as a filter or a capacitor, or as large as a compressor and a refrigerant leak.</p>
<p>The outdoor unit is the part most homeowners see. It holds the compressor, the outdoor coil, the fan, and often the reversing valve and defrost controls. The indoor unit holds the evaporator coil, the blower, and the filter. A problem that seems to start at one end often starts at the other. A dirty indoor coil can freeze the evaporator and make the whole system lose capacity.</p>

<h2>Why a heat pump behaves differently from a furnace</h2>
<p>A furnace burns fuel and makes heat. A heat pump moves heat, so it needs a balance between the outdoor coil, the refrigerant, and the indoor coil. In cold weather, the outdoor coil can drop below freezing while the system is in heating mode. A thin layer of frost is normal. The defrost cycle melts it. If the coil stays buried in ice, airflow stops and the system loses capacity.</p>
<p>Heat pump supply air is cooler than furnace air. A furnace can put out 120 to 140 degrees F at the register. A heat pump in heating mode may deliver air in the 90 to 100 degree F range. That is normal for the equipment, even though it feels cooler than you expected. The house warms because more air moves over a larger coil, not because each drop of air is hotter.</p>
<p>Backup heat is electric resistance heat in most homes. It works, but it costs more to run than the heat pump. A thermostat that calls backup heat too often can produce a large bill spike. Understanding when the backup stages in is part of diagnosing a heating problem.</p>

<h2>Start with the settings and the thermostat</h2>
<p>Check the mode before you check the equipment. The thermostat must be in HEAT for a heating call. AUTO or COOL will not heat the house. If the thermostat uses a schedule, confirm the current schedule is active and the setpoint is above the room temperature. A locked child lock, a dead battery, or a lost programming can look exactly like a broken system.</p>
<p>Set the fan to AUTO while you diagnose. FAN ON runs the blower continuously and can move cool or cold air through the house between cycles. It also makes it harder to tell whether the system is actually producing heat. After you find the problem, set the fan back to the setting the manual recommends.</p>
<p>Look for an emergency heat or aux heat setting. Some thermostats have a separate emergency heat mode that turns off the heat pump and runs only the backup strips. That mode is for a failed heat pump or a cold snap when the system is down, not for normal operation. If the thermostat is in emergency heat and the heat pump should be running, fix the mode before you call a technician.</p>
<p>Check the air filter first. A clogged filter restricts airflow across the indoor coil. The coil gets too cold, frost forms, and the system can stop heating or start short cycling. Replace a dirty filter, close all closed registers that you can reopen, and run the system again. A filter is a cheap part, but it is the most common cause of a heat pump that seems to have stopped working.</p>

<h2>Read the outdoor unit</h2>
<p>With the system running in heating mode, look at the outdoor coil. A light dusting of frost is expected in cold, damp air. Thick ice that covers most of the coil, or ice that blocks the fan, is not. Do not chip at the ice. A screwdriver or a pry bar can crack the coil, damage the fan blade, or cut a refrigerant line.</p>
<p>If the unit is iced, follow the manual. Many manuals say to switch the thermostat to COOL or to a fan-only setting for a short time so the coil can melt, then return to HEAT. Some systems have an emergency defrost setting. If you do not have the manual, turn the system off at the thermostat and call the manufacturer's support line or a technician. Let the ice melt on its own.</p>
<p>Check the area around the unit. Leaves, snow, ice, and stored items block airflow. Most manufacturers want clear space on all sides, often 12 to 24 inches, but the manual for your model is the authority. Remove debris that is safe to remove. Do not push against the cabinet or disconnect lines.</p>
<p>Listen to the outdoor fan. A rattle or scrape can be a loose blade, a stuck motor, or debris in the blade. A fan that does not turn at all can be a motor, capacitor, or control problem. A compressor that hums but does not start often points to a start component or a capacitor, but only a technician should test those parts. Capacitors can hold a charge after the power is off, and the compressor terminals can be live.</p>

<h2>Understand the defrost cycle</h2>
<p>A heat pump in heating mode can frost its outdoor coil because the coil is cold and the air carries moisture. The controller watches time, temperature, or a sensor and starts a defrost cycle. During defrost, the reversing valve changes the refrigerant flow so the outdoor coil becomes the evaporator. The outdoor fan usually stops, the indoor fan may run, and the system melts the frost. You may see steam or vapor rising from the outdoor unit. That is water leaving the coil, not a refrigerant leak.</p>
<p>Defrost cycles are normal. The problems are cycles that happen too often or never happen. A defrost cycle that runs every 30 minutes in mild weather can mean a low refrigerant charge, a weak sensor, a stuck reversing valve, or a control board problem. A system that never defrosts can build thick ice. A defrost board or sensor is usually a lower-cost repair than a compressor, but it needs a meter and a schematic to confirm.</p>
<p>Do not bypass the defrost controls to get heat faster. Bypassing the safety controls can overheat the outdoor coil, damage the compressor, or produce a refrigerant leak. If the system is defrosting constantly, the useful work is finding the cause, not stopping the cycle.</p>

<h2>No heat, weak cooling, and strange sounds</h2>
<p>If the heat pump runs but the house stays cold in heating mode, work through these checks. Confirm the thermostat mode and setpoint. Replace the filter. Confirm the outdoor unit is running and the fan is spinning. If the outdoor unit is off while the thermostat calls for heat, the fault may be in the thermostat, the outdoor unit disconnect, the breaker, or the control board. If the outdoor unit runs but the coil is iced, the defrost or refrigerant circuit is suspect.</p>
<p>If the outdoor fan is not running, the compressor should not run either. A technician can test the fan motor and capacitor. If the compressor is not starting but the fan runs, the fault may be a capacitor, a contactor, a compressor overload, or the valve. Those are meter and gauge jobs.</p>
<p>Weak cooling in cooling mode is a different symptom. A dirty filter, a blocked return, a dirty indoor coil, or a closed damper can reduce airflow. A low refrigerant charge can also cause poor cooling, but it usually comes with ice on the indoor or outdoor coil, a hissing sound, or oil residue at a joint. Do not conclude low charge from one hot afternoon. Airflow problems are more common and cheaper to fix.</p>
<p>Sounds help narrow the job. A grinding or rattling fan often means a loose or damaged blade. A high-pitched screech can be a bearing or a loose fan shroud. A hissing or bubbling sound near the refrigerant lines can be a leak, but it can also be normal refrigerant flow. A compressor that clicks off and on rapidly may be tripping a safety. Stop repeating the start cycle and call a technician.</p>

<h2>Refrigerant, compressors, and the jobs that need a pro</h2>
<p>The refrigerant circuit is sealed. A heat pump does not use up refrigerant under normal operation. If the charge is low, a joint or a coil is leaking. Adding refrigerant without finding and fixing the leak only buys time and can damage the compressor. In the United States, handling refrigerant requires EPA Section 608 certification, and venting refrigerant is illegal. A homeowner should not buy refrigerant cans, crack a line, or recharge a system.</p>
<p>A compressor replacement is a major job. It includes the compressor, often the coil or lineset connections, a pressure test, a vacuum, and a controlled refrigerant charge. A failed compressor can be caused by a bad start component, a electrical problem, or a mechanical failure. A technician will test before quoting. Ask whether the quote includes the new circuit set, the filter drier, and the pressure test, not just the compressor price.</p>
<p>A reversing valve is another major part. It can stick in cooling mode, so the system heats or cools incorrectly. A stuck valve may be cleaned or replaced, but the technician must confirm the solenoid, the coil, and the wiring first. A defrost board or a sensor is usually easier to test and replace. Ask for the failed part name and the meter reading that supports the diagnosis.</p>
<p>Check the condensate drain while the system is running. A clogged drain can overflow and water the ceiling or shut the system down. A drain pan with standing water can rust. Clear a clog with the methods the manual allows, and keep the drain sloped. Do not pour drain cleaner into a pan that can be damaged by the chemicals.</p>

<h2>What heat pump repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Air filter, thermostat batteries, and basic settings</td><td>$0-$30 DIY</td></tr>
<tr><td>Thermostat replacement or a simple sensor adjustment</td><td>$100-$350 installed</td></tr>
<tr><td>Fan motor or capacitor replacement</td><td>$150-$500 installed</td></tr>
<tr><td>Defrost board, defrost sensor, or reversing valve service</td><td>$300-$1,200 depending on the part and access</td></tr>
<tr><td>Refrigerant leak repair and charge</td><td>$300-$1,500 depending on the leak and the charge</td></tr>
<tr><td>Compressor replacement</td><td>$1,500-$3,000+ installed, often with coil and labor</td></tr>
</table>
<p>Prices vary by region, equipment size, and whether the system is under warranty. A filter and a thermostat setting cost almost nothing. A compressor is a different budget, and a system that is older than its expected life may not be worth repairing. Ask for an itemized quote with the part, the labor, the refrigerant charge, and the warranty in writing. If a technician says the system needs a full recharge without finding a leak, get a second opinion.</p>

<h2>When to stop and call someone</h2>
<p>Stop if you smell burning, see scorch marks, or hear a loud bang from the outdoor unit. Stop if a breaker trips repeatedly, if the outdoor unit is iced and will not melt, if the system short cycles, or if you cannot get the equipment to start after a filter and thermostat check. Stop if you are not comfortable turning off the disconnect or the breaker. The outdoor unit has a disconnect near the base or on the wall; turning it off is safe, but testing the components is not a homeowner job.</p>
<p>Also stop if the system is under warranty. Many manufacturers require licensed service to keep coverage. A well-meant DIY repair can void a claim. Keep the receipt for the filter and any thermostat, and note the date and the symptoms before the technician arrives. A short written history, such as the date the ice started and whether the indoor air felt cold, helps the diagnosis.</p>
""",
    "before": "Confirm the thermostat mode and setpoint, replace a dirty filter, and look at the outdoor unit from a distance. Turn the system off at the thermostat before touching anything. Do not chip ice, open the electrical cover, or add refrigerant. Stop at burning smells, a tripping breaker, thick ice, or any refrigerant work.",
    "faqs": [
        ("Why is my heat pump icing up in winter?", "A thin frost layer is normal, but thick ice blocks airflow and can stop the system. Common causes include a dirty filter, low airflow, a low refrigerant charge, a weak defrost sensor, or a failing defrost board. Switch the system to the setting the manual specifies to melt the coil, remove safe debris, and call a technician if the ice returns or the unit will not run."),
        ("What should I do if the heat pump runs but blows cold air in heating mode?", "Check that the thermostat is in HEAT and the setpoint is above the room temperature. Replace the filter and confirm the outdoor unit and fan are running. If the outdoor coil is iced, the defrost or refrigerant circuit may be the cause. If the outdoor unit is off while the thermostat calls for heat, the fault may be in the thermostat, disconnect, breaker, or control board. A technician can test those with meters."),
        ("Can I add refrigerant to a heat pump myself?", "No. The refrigerant circuit is sealed, and a low charge means a leak. Adding refrigerant without repairing the leak can damage the compressor and does not fix the problem. Handling refrigerant requires EPA Section 608 certification, and venting refrigerant is illegal. Call a technician to find the leak, repair it, and evacuate and recharge the system."),
        ("How much does a heat pump repair cost?", "It depends on the part. A filter or thermostat setting is nearly free, a thermostat or simple sensor is often $100 to $350 installed, and a fan motor or capacitor is often $150 to $500. A defrost board, reversing valve, or leak repair runs $300 to $1,500. A compressor replacement is commonly $1,500 to $3,000 or more. Ask for an itemized quote and the warranty terms."),
    ],
    "cta_title": "Keep the heat running",
    "cta_text": "Browse more HVAC guides, or use these checks when you are deciding whether a heat pump problem is a filter, a defrost fault, or a compressor job.",
    "related": [
        ("How to Repair a Furnace: Complete Guide", "page36_hvac-furnace-repair.html"),
        ("How to Repair a Boiler: Complete Guide", "page27_hvac-boiler-repair.html"),
        ("How to Change an Air Filter: Complete Guide", "page37_hvac-air-filter-replacement.html"),
        ("How to Install a Thermostat: Complete Guide", "page35_hvac-thermostat-installation.html"),
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page160_clothing-clothing-repairs.html",
    "url": "page160_clothing-clothing-repairs.html",
    "title": "Clothing Repair: Sewing, Hems, Zippers, and Stains",
    "desc": "Clothing repair covers a loose button, a split seam, a dropped hem, a stuck zipper, and a stain that needs the right first step. Learn what to fix at home.",
    "h1": "Clothing Repair: Fix the Button, the Seam, and the Hem",
    "crumb": "Clothing",
    "img": "img-clothing.jpg",
    "alt": "A sewing kit with thread, needles, scissors, and a measuring tape on a table",
    "answer": "Clothing repair is mostly a set of small, repeatable jobs: a button, a seam, a hem, a zipper, or a stain. The first question is what the garment is made of and how much the repair will cost compared with replacing it. A woven shirt and a knit sweater do not take the same stitch, and a silk blouse is not a cotton tee. The steps below are ordered from the easiest fix to the one that is usually better left to a tailor.",
    "body": """
<h2>What clothing repair covers</h2>
<p>The work covers buttons, seams, hems, zippers, pockets, small holes, and stain treatment. It also covers the decision to repair rather than replace. A repair is worth it when the garment is something you wear often, the damage is in a seam or a finish, and the fix is less than the cost of a new one. A repair is usually not worth it when the fabric is torn apart, the lining is gone, or the garment is a set piece with a complicated structure.</p>
<p>Before you start, look at the fiber. Cotton and linen are wovens with some give. Wool is a knit or woven with more stretch and a matte surface. Polyester and nylon are synthetics that can melt under high heat. Knits stretch and recover; wovens do not. A stitch that works on a woven can pucker a knit. A hot iron can melt a synthetic. Check the care label and test any heat on a hidden seam first.</p>

<h2>Assess the repair before you sew</h2>
<p>Find the damage and decide what kind of repair it is. A loose button is a fast fix. A split seam along a shoulder or a side seam is a structural repair. A dropped hem is a length adjustment. A stuck zipper is a mechanism problem. A stain is a chemistry problem, and it is the one that can make a garment unfixable if you use the wrong product or apply heat too early.</p>
<p>Match the thread to the fabric. Polythread works on many synthetics and wovens, but cotton thread on a heavy wool can look and feel wrong. Use a thread color close to the fabric, and test a scrap if you can. A contrasting thread is fine for a visible design stitch, not for a repair that should disappear.</p>
<p>Check the inside of the garment. A seam that has pulled apart may have a backstitch that can be reinforced. A hole in a knit may need a darning or a patch, not a straight line of stitches across it. A tear in a denim waistband may need a patch on the inside to hold the stress. If the damage is near a pocket, a seam, or a strap, the repair needs more support than a simple stitch.</p>

<h2>Sew on a button</h2>
<p>Mark the buttonhole position before the button comes off. If the button is still on, mark the center of the button and the matching hole on the fabric with a thread snip or a washable marker. For a two-hole button, use a bar or a shank so the thread does not sit tight against the fabric. For a four-hole button, a cross pattern or a parallel pattern both work. A shank is better on thick fabrics because it gives the buttonhole room to close.</p>
<p>Thread a needle and knot the end. Bring the needle up through the fabric from the inside, then through the button hole. Sew a few straight stitches through the holes, then bring the needle up between the fabric and the button. Wrap the thread around the shank two or three times, then stitch through the button again. Finish on the underside with a knot and bury the tail. A small backing button or a piece of felt can spread the load on a heavy garment.</p>
<p>Do not pull the button tight when you tie it off. The button should sit close enough to close the buttonhole with light pressure, not so tight that it puckers the fabric. Test the buttonhole before you wear it. If the button is too tight, you have used too much thread or the wrong button size.</p>

<h2>Repair a split seam or a tear</h2>
<p>Turn the garment inside out and pin the edges together along the seam line. Use a backstitch or a straight stitch that matches the original stitch length. Start one stitch length before the damage and end one stitch length past it. Backstitch at both ends so the repair does not pull open. A sewing machine is faster and more durable on woven fabric, but use the same stitch length and do not stretch the fabric as you sew.</p>
<p>Trim loose threads, but leave enough fabric to sew into. If the tear has gone through to the other side, you may need a patch on the inside. Cut a patch slightly larger than the tear, pin it behind the damage, and sew around the edges with a small stitch or a zigzag. A fusible hem tape or a fusible web can hold a patch in place before sewing, but it can stiffen thin fabric. Press the repair flat when you finish.</p>
<p>A tear in a knit is different. A straight stitch can create more runs. Use a stretch stitch or a narrow zigzag, and sew with the fabric relaxed. For a small hole in a sweater, a visible darning or a hidden patch can be a better repair than a line of stitches across the knit. If you are not comfortable with knit structure, take it to a dreher or a tailor.</p>

<h2>Fix a dropped hem</h2>
<p>A hem drops when the stitching lets go or the garment stretches. Measure the drop while the garment hangs naturally, not while you are holding it up. Use a friend or a pins-and-ruler method to keep the hem level. Mark the new length with tailor's chalk or a washable marker. Try the garment on inside out and check the front, back, and both sides before you cut anything.</p>
<p>Baste the new hem first. A basting stitch is long and loose, and it lets you adjust the length. Press the hem to set the crease, then stitch close to the folded edge. Match the existing stitch line if there is one. A blind stitch hides most of the thread on the fold, but it takes more time. A decorative topstitch can be a good choice if the original had one. Press the hem again after stitching, and check the hang.</p>

<h2>Zippers: stuck, split, and missing teeth</h2>
<p>A zipper that sticks is often a fabric twist or a burr, not a broken zipper. Clean the teeth with a soft brush, work the slider back and forth gently, and rub a pencil or a candle stub on the teeth. Do not force the slider. If the slider is bent, a tailor can replace it. If the zipper is split at the bottom, the stop may be missing or the slider may have come off. A stopped zipper can sometimes be reattached, but a replacement is often cleaner.</p>
<p>A missing tooth means the zipper will not close past that point. The slider may still work, but the closure is not secure. A zipper replacement means opening the garment, removing the old zipper, and installing a new one with the same length and the same tape width. That is a real sewing job. A tailor can do it, and it is usually cheaper than replacing the garment.</p>
<p>If the zipper pulls open behind the teeth, the slider is worn. A tailor can replace the slider without replacing the whole zipper in some cases. Bring the garment and the zipper style if you know it. A generic slider may not fit the tape or the teeth. Test the repair by closing and opening the zipper several times before you leave the shop.</p>

<h2>Treat stains before you iron anything</h2>
<p>Act quickly, but do not rub. Blot the stain with a clean cloth from the outside in. Test any product on a hidden seam, especially on a dark or brightly colored garment. Start with the mildest option: cool water and a little mild detergent. For protein stains such as blood, dairy, or egg, cool water is the rule. Hot water can set the stain.</p>
<p>Oil-based stains need a different approach. A small amount of dish soap or a pretreatment made for grease can help. Let it sit for a few minutes, then blot. Do not use hairspray, bleach, or a generic stain remover on silk, wool, or a garment with a careless dye. Rust stains, ink, and some dye bleeds are better handled by a professional dry cleaner or a stain specialist.</p>
<p>Never put a garment in the dryer until the stain is gone. Heat sets many stains. If the stain fades but does not disappear, treat it again with the same method and air dry. If it remains, take the garment to a cleaner and tell them what you already used. A cleaner can sometimes remove a fresh stain that a home treatment has made permanent.</p>

<h2>Repair or replace?</h2>
<p>Compare the cost of the repair with the cost of a new garment, and factor in the value of the repair. A $12 hem on a $120 coat is a good trade. A $12 hem on a $15 shirt is not. A zipper replacement on a jacket may cost as much as a new jacket, but the fit and the memory of the garment can change the math. A simple button or seam is almost always worth fixing.</p>
<p>Structural damage is the harder call. A torn lining, a broken zipper in a coat, or a hole in a structural seam may need a specialist. A tailor can quote the work, and a dry cleaner can often tell you whether the garment is worth saving. If the repair costs more than half the price of a comparable new item and the garment is not special, replace it. If it is a favorite, a good tailor may still bring it back to wear.</p>

<h2>What clothing repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Sewing on a button</td><td>Free to $10 DIY; $10-$20 tailor</td></tr>
<tr><td>Seam or small tear repair</td><td>$15-$40 tailor; often free to $20 DIY</td></tr>
<tr><td>Hem adjustment</td><td>$20-$50 tailor; often free to $25 DIY</td></tr>
<tr><td>Zipper replacement or slider</td><td>$20-$60 tailor, depending on the garment</td></tr>
<tr><td>Patch, darn, or small knit repair</td><td>$20-$60 depending on the work</td></tr>
<tr><td>Professional stain treatment</td><td>$20-$100+ depending on the stain and the fabric</td></tr>
</table>
<p>Prices vary by city and by the complexity of the garment. A simple hem on a shirt is a quick job. A hem on a lined coat or a pair of dress trousers takes longer. Ask whether the quote includes pressing, matching the thread, and any charge if the length is not right. A tailor who will not guarantee the fit is a risk.</p>

<h2>When to stop and take it to a tailor</h2>
<p>Stop if the garment is structured, lined, or made of a fabric you are not confident working with. Suits, coats, leather, suede, silk, and delicate knits are often better in a tailor's hands. So is a zipper replacement on a coat or a garment with a lining. Stop if the repair is on a seam that supports the shape of the garment, such as a shoulder seam or a side seam on a fitted dress. A good repair hides the damage; a bad one changes the fit.</p>
<p>Also stop if you have already tried a heat treatment or a strong chemical and the stain or the fabric is still a problem. A professional can assess the damage before it gets worse. Keep the garment dry and in a bag, and tell the cleaner exactly what you tried. That information is more useful than a clean-looking shirt with a mystery stain.</p>
""",
    "before": "Check the care label and test any heat or product on a hidden seam. Use a needle and thread that match the fabric, and do not iron a stain until you are sure it is gone. Stop at leather, suede, structured coats, and stains you have already treated with a strong product.",
    "faqs": [
        ("How do I sew a button back on?", "Mark the buttonhole position, thread a needle, and sew a few stitches through the button holes. For a shank, wrap the thread under the button before the final stitch, and finish with a knot on the underside. A small backing button or felt pad spreads the load on heavy fabric. Test the buttonhole before you wear the garment."),
        ("Why did my seam split?", "Seams split from stress, worn thread, a stitch that was too long, or fabric that stretched past its limit. Repair it with a backstitch or a machine stitch that matches the original length, and reinforce the ends. If the seam has worn thin, a patch or a new seam is a better repair than sewing the same line again."),
        ("How do I fix a dropped hem?", "Measure the drop while the garment hangs, mark the new length, and baste it in place before you stitch. Press the crease, then stitch close to the fold and match the original stitch line. A blind stitch hides the thread, and a final press keeps the hem flat."),
        ("Can I remove a stain at home?", "It depends on the stain and the fabric. Start with cool water and a little mild detergent, test a hidden seam, and never apply heat until the stain is gone. Protein stains need cool water. Oil stains need a grease-cutting treatment. Silk, wool, ink, and rust are often better handled by a professional, and a heat set stain can be permanent."),
    ],
    "cta_title": "Keep wearing the good stuff",
    "cta_text": "Browse more clothing and fabric guides, or take a lined coat, a leather piece, or a complex zipper to a tailor.",
    "related": [
        ("How to Repair Shoes and Boots: Complete Guide", "page144_footwear-footwear-repair.html"),
        ("How to Repair Fabric: Tears, Holes, and Stretched Seams", "page174_fabric-fabric-repair.html"),
        ("Upholstery Repair: Fix Seams, Cushions, and Worn Fabric", "page114_upholstery-upholstery-repair.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page190_optical-optical-repairs.html",
    "url": "page190_optical-optical-repairs.html",
    "title": "Optical Repairs: Eyeglasses, Contacts, and Lens Care",
    "desc": "Optical repair means adjusting a frame, tightening a hinge, or cleaning a lens. Learn the safe checks and when a scratch or prescription needs new lenses.",
    "h1": "Optical Repairs: Adjust the Frame, Clean the Lens, and Know the Limits",
    "crumb": "Eyewear",
    "img": "img-eyeglasses.jpg",
    "alt": "A pair of eyeglasses with metal temples and a clear lens on a soft cloth",
    "answer": "Most optical repairs are adjustments: a frame that sits crooked, a loose hinge, a nose pad that needs to move, or a lens that has become scratched or coated. The safe work is cleaning, tightening the right screw, and adjusting a frame with the right tool and care. Lens replacement and anything that changes the prescription need an optician. Eye symptoms need an eye doctor, not a repair guide.",
    "body": """
<h2>What optical repair covers</h2>
<p>The work covers frame adjustment, hinge screws, nose pads, temple tips, lens cleaning, and the decision to replace a lens or a frame. It also covers contact lens care, which is different from eyeglass care. A scratched lens is not a frame problem. A broken hinge is not a prescription problem. Mixing up the categories leads to the wrong repair and sometimes to a damaged lens.</p>
<p>Start with the vision question. If your sight has changed, if you see flashes or new floaters, or if your eyes hurt, the answer is an eye exam, not a screwdriver. If the glasses are fine optically but sit wrong on your face, that is an adjustment. If the lens is scratched through the center or the coating is peeling, the lens may need replacing.</p>

<h2>Know what is adjustable and what is not</h2>
<p>Metal frames are usually adjusted with small tools at the temples, the nose pads, and the frame ends. Acetate and other plastic frames are softer and can be adjusted with gentle heat, but the wrong heat can warp the frame or crack the lens. Most people should not adjust a plastic frame with boiling water or a household iron. An optician has the right tools and the experience to make a small change without ruining the frame.</p>
<p>The lenses are the fragile part. A lens can chip, crack, or lose its coating if the frame is bent too far. If a frame is severely bent, stop adjusting it and take it to an optician. A small nose pad change is different from a temple that has been bent out of shape. When in doubt, bring the glasses in. An adjustment is usually free or low cost, and a cracked lens is not.</p>

<h2>Adjust a frame that sits wrong</h2>
<p>Wash and dry your hands, and work over a clean, well-lit surface. Place the glasses on a soft towel. A metal frame can be adjusted at the temple ends and the nose pads, but the lens and the hinge are not places to experiment. If the glasses slide down, the nose pads may need to be widened or the temples may need to be shortened. If the frame sits too tight, the temples may need a slight bend.</p>
<p>Use the tools that come with the glasses if they are proper frame tools. A small flathead or a hex key can tighten a screw, but the screw may be a different size. Overtightening can strip the hinge or crack the lens. If a screw is loose, replace it with the correct size and type. A screw that turns freely in the hinge is stripped, and a larger screw may not fit the hole.</p>
<p>For plastic frames, an optician can soften the temple with controlled heat and bend it slightly. If you try this at home, use the temperature the frame manufacturer recommends, keep the heat away from the lenses, and test on a small area first. Boiling water can warp the frame or damage the lens coating. A small adjustment that feels right in your hand may be too much for the frame.</p>

<h2>Tighten screws and hinges</h2>
<p>A loose hinge is usually a loose screw. Remove the screw with the correct driver, inspect the hole, and replace the screw if it is worn or stripped. If the hole is stripped, a small drop of clear nail polish or a toothpick with a drop of glue can sometimes give the screw something to bite into, but that is a temporary fix. A hinge with a broken screw or a cracked temple needs a replacement part or an optician.</p>
<p>Do not use superglue on a hinge or a lens. It is brittle, it can bond to the lens coating, and it makes the repair permanent. A jeweler's glue or a frame repair adhesive is different, but it is still not a first fix for a structural joint. Take the glasses in if the hinge is part of the frame structure.</p>

<h2>Clean lenses the right way</h2>
<p>Use a clean microfiber cloth and a lens spray that is made for coated lenses, or lukewarm water and a small amount of mild dish soap. Rinse off dust before you wipe, because a dry wipe can grind a speck into the coating. Dry with a clean microfiber cloth. Do not use paper towels, tissues, or a shirt. Those materials can be abrasive, and the lint can leave scratches.</p>
<p>Do not use glass cleaner, ammonia, bleach, or a household cleaner on coated lenses. Ammonia can damage anti-reflective coatings, and alcohol can affect some coatings and frame materials. Hot water can warp a frame and stress a lens. Avoid a dry cloth on a dusty lens. If you do not have spray, rinse the lens under lukewarm water, add one drop of mild soap, rinse, and dry gently.</p>
<p>Contact lenses are a separate routine. Wash and dry your hands before handling them. Use the cleaning and soaking solution the lens maker recommends. Never rinse a lens with tap water or saliva, and never use a solution that is expired. Replace the lens and the case on the schedule your eye doctor gives you. If a lens tears, feels rough, or changes the way it sits, discard it.</p>

<h2>Scratches, coating damage, and lens replacement</h2>
<p>A shallow scratch in the coating can be a nuisance, and a scratch through the lens can blur vision. There is no reliable way to polish a deep scratch out of a lens. Toothpaste, baking soda, and household polish can make the surface worse or remove more coating. A lens with a scratch in the center, a crack, or a peeling coating that lets moisture in is a candidate for replacement.</p>
<p>Lens replacement is an optician job. The optician measures the prescription, the pupillary distance, and the frame shape, then edging the lens to fit. The cost depends on the material, the prescription, the coating, and whether the lens is single vision or progressive. A basic single-vision lens is much cheaper than a progressive lens with a premium coating. Ask for the price with the coatings included, and ask about the warranty on the lens and the frame.</p>
<p>If the frame is cracked or the lens is loose, stop wearing the glasses until they are repaired. A loose lens can fall out and scratch an eye. A cracked lens can break. If the glasses are your only pair, ask the optician about a temporary pair or a repair that keeps them safe. Do not tape a cracked lens and keep using it for driving or work.</p>

<h2>Contact lenses and eye symptoms</h2>
<p>Contact lenses are medical devices. The right lens, the right fit, and the right care schedule matter more than the repair. A lens that feels dry, scratchy, or uncomfortable should come out. If the discomfort continues after you remove it, call your eye doctor. Do not sleep in a lens unless your eye doctor has prescribed it. Do not use a lens that has fallen on the floor without a proper cleaning and disinfecting routine, and do not use a lens that has been stored in water instead of solution.</p>
<p>Get an eye exam for sudden vision loss, a curtain or shadow in your vision, new flashes of light, a sudden increase in floaters, eye pain, redness, or a foreign object that does not wash out. Those are eye health symptoms, not optical repair problems. An optometrist or ophthalmologist can evaluate them. An optician can adjust and dispense glasses, but an optician is not the person for an eye exam or an eye disease.</p>

<h2>What optical repairs cost</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Frame adjustment or nose pad replacement</td><td>Free to $30, often free with a purchase</td></tr>
<tr><td>Hinge screw or small frame part</td><td>$5-$30 depending on the part</td></tr>
<tr><td>Lens replacement, single vision</td><td>$50-$150 per lens, depending on material and coating</td></tr>
<tr><td>Lens replacement, progressive or premium coating</td><td>$150-$400+ per lens, depending on the prescription</td></tr>
<tr><td>Frame replacement with new lenses</td><td>Varies widely, from a basic pair to a designer frame</td></tr>
<tr><td>Contact lens exam and fitting</td><td>$50-$150+ depending on the practice and the lenses</td></tr>
</table>
<p>Prices vary by location and by the practice. An adjustment that comes with a frame purchase is often free. A lens replacement is priced with the prescription and the coatings, so ask for a written total. If a shop quotes only the lens, ask what the edging, the coating, and the warranty add. A cheap lens without the right coating or the right fit may cost more in the long run.</p>

<h2>When to stop and see an optician or an eye doctor</h2>
<p>Stop and take the glasses in if the frame is cracked, a lens is loose, a hinge is broken, or the temple is bent. Stop if the damage is near a lens or a hinge and you are not sure the repair will hold. Stop if you have a vision change, an eye injury, pain, redness, or new flashes or floaters. Those need an eye exam. An optical repair guide is for frames, lenses, and care, not for eye disease.</p>
<p>If the glasses are under warranty, ask about the repair before you pay out of pocket. Some frames cover lens scratches for a period, and some do not. Keep the receipt and the warranty card. A repair that preserves the fit is usually better than a new frame with a different shape, especially if the prescription is strong and the lenses are expensive.</p>
""",
    "before": "Work over a clean surface with the glasses on a soft cloth. Use the correct screwdriver and stop if a screw is stripped or a hinge is cracked. Do not use boiling water, superglue, or household cleaners on lenses or frames. Stop at a vision change, eye pain, or a cracked lens.",
    "faqs": [
        ("Can I adjust plastic eyeglass frames myself?", "It is risky. Plastic frames can be softened with controlled heat, but household heat can warp the frame or damage the lens. An optician has the right tools and can make a small adjustment safely. A metal frame is often easier to adjust at the temples and nose pads, but the correct tools still matter."),
        ("How do I clean a coated lens?", "Rinse off dust with lukewarm water, add a drop of mild soap if needed, rinse, and dry with a clean microfiber cloth. Use a lens spray if you prefer. Do not use paper towels, tissues, glass cleaner, ammonia, or alcohol on a coated lens. Never wipe a dry, dusty lens."),
        ("How much does it cost to replace eyeglass lenses?", "A basic single-vision lens often runs $50 to $150 per lens, and a progressive or premium coated lens can run $150 to $400 or more per lens. The price depends on the prescription, the material, the coating, and the frame. Ask for a written total that includes edging and any warranty."),
        ("Why does my glasses frame feel loose or twisted?", "A loose frame is often a loose hinge screw, worn nose pads, or a temple that needs a slight adjustment. Check the screws first, then bring the glasses to an optician if the frame still sits wrong. A twisted frame can stress the lenses and the hinges, so it is worth correcting rather than living with."),
    ],
    "cta_title": "See clearly and comfortably",
    "cta_text": "Browse more eyewear and small-repair guides, or bring the glasses in for an adjustment when a screw or a nose pad is the problem.",
    "related": [
        ("How to Repair a Watch: Battery, Strap, and Crystal", "page170_watch-watch-repairs.html"),
        ("How to Repair Jewelry: Complete Guide", "page204_jewelry-jewelry-repair.html"),
        ("How to Repair a Mobile Device: Complete Guide", "page264_mobile-mobile-repair.html"),
        ("How to Repair Shoes and Boots: Complete Guide", "page144_footwear-footwear-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
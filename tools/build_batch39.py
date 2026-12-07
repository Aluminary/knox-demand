"""Batch 39: boiler, toilet, and footwear repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page43_hvac-boiler-repair.html",
    "url": "page43_hvac-boiler-repair.html",
    "title": "Boiler Repair: Diagnose Pressure, Noise, and No-Heat Faults",
    "desc": "A boiler that loses pressure, makes noise, or will not heat often has a leak or a failed part. Check the gauge and visible fittings before calling a pro.",
    "h1": "How to Repair a Boiler: Diagnose the Fault Before You Call",
    "crumb": "HVAC",
    "img": "img-boiler.jpg",
    "alt": "A gas boiler in a utility closet with its front panel open and a pressure gauge visible",
    "answer": "A boiler that loses pressure, makes noise, or will not heat usually has a leak or a failed part. Check the gauge, the visible fittings, the thermostat, and the power before you touch anything gas-related. If the boiler will not fire, a control, igniter, or vent problem may be at work, and that is a technician job.",
    "body": """
<h2>What a boiler repair covers</h2>
<p>A boiler heats water and moves it through the house. Most residential boilers are hydronic, circulating hot water to radiators or radiant floor tubing. A few setups use a boiler with a forced-air coil. Either way, the main parts are the burner, the heat exchanger, the circulator pump, the expansion tank, the pressure relief valve, the fill valve, the controls, and the gas valve.</p>
<p>Repair covers the parts that wear out or fail. That can mean adjusting the pressure, repairing a leak, replacing an expansion tank or a circulator, fixing an ignition or control problem, or replacing a heat exchanger. It does not cover a new gas line, a chimney reline, or a whole-house repipe. Those are different jobs with different trades.</p>
<p>The job depends on where the system stops. A boiler that loses pressure but still heats usually has a leak or an expansion tank problem. A boiler that heats and then shuts off may be tripping a high-limit or pressure switch. A boiler that never fires may have no power, no call, or an ignition failure. The gauge and the visible fittings tell you a lot before you open a panel.</p>

<h2>Start with the symptom</h2>
<p>Write down what happens. Does the boiler heat and then stop? Does it never start? Is the pressure low at the gauge, or does it climb when the burner runs? Where is the noise coming from? A boiler that heats but loses pressure overnight is bleeding down through a leak or a failed expansion tank. A boiler that heats and shuts off after a few minutes may be tripping a limit or pressure switch. A boiler that clicks and hums but never fires may have a control or ignition problem.</p>
<p>Note the water temperature if the gauge shows it, and listen at the boiler with the system running. Kettling or rumbling can mean scale in the heat exchanger. Banging or knocking can mean trapped air, a failing circulator, or water hammer. A hum from the pump room points to the circulator. A clicking relay is often the control board or a thermostat switch. None of these noises tell you the exact part, but they narrow the list.</p>

<h2>Check pressure and visible leaks</h2>
<p>Find the pressure gauge, usually on the boiler or on a pipe near the fill valve. A residential system often sits around 12 to 15 psi when cold, but the manual is the authority because the right range depends on the system and the building. If the gauge is below that range, the system has lost water. Top it off only through the fill valve and only a little, then watch the gauge for ten to fifteen minutes. If it drops again, there is a leak or a tank problem, and topping it off becomes a repeating job.</p>
<p>Look at the fittings, the circulator, the expansion tank, and the pressure relief valve. A weep or a crust of white mineral deposits at a fitting points to a slow leak. A pressure relief valve with water under the pipe or a drip at the discharge is a serious sign. That valve is a safety device, and a leaking one should be replaced by a technician, not ignored. Check the expansion tank. A tank that is waterlogged or has no air charge can cause pressure swings and make the fill valve cycle. If the tank feels heavy or the pressure changes when the burner runs, the tank or its bladder may need service.</p>
<p>Do not loosen the fill valve or the relief valve to hunt for a leak. Do not add water to fix a problem that keeps returning. If you smell gas, leave the house and call the gas utility from outside. If a carbon monoxide alarm sounds, leave and call for help.</p>

<h2>Noise, flame, and ignition checks</h2>
<p>Turn the boiler off at the thermostat and the breaker before you open a panel. A hot surface igniter can crack and still glow briefly. A flame sensor can get coated with dust or soot and stop proving the flame. A pressure switch can lose its tube or its contact. A limit switch can trip from high air temperature or a blower problem. These are diagnostic steps for a technician with a meter, but you can look for the easy stuff: a burnt-out igniter, a disconnected pressure tube, a loose wire, or a clogged vent.</p>
<p>Check the vent outside for a blockage, a bird nest, or a disconnected pipe. A blocked flue can shut the boiler down for safety and can push combustion gases back into the house. Do not clear a chimney or a flue if you are not sure what you are looking at. If the flame is lazy, rolling, or yellow when it should be steady, stop. That is a combustion problem, not a tuning problem.</p>

<h2>Circulator and expansion tank work</h2>
<p>A circulator pump moves water through the boiler and the distribution loops. A failed pump can make the boiler fire with no heat at the radiators, or it can make a loud hum or rattle. Replacing a circulator is often a several-hundred-dollar job because it involves draining, disassembling, and bleeding the system. An expansion tank absorbs the water's expansion as it heats. A failed bladder lets the tank fill with water, and the pressure swings or the relief valve discharges. Both parts are common culprits when a boiler loses pressure or heats unevenly, and both usually need a technician who can test the system before and after.</p>
<p>If you have a hydronic system with zone valves or a circulating pump, check that the zones are calling and that the valves are open. A closed zone valve can make one side of the house cold while the boiler runs fine. That is a quick check, not a repair.</p>

<h2>Thermostat, controls, and the gas side</h2>
<p>Confirm the thermostat is in HEAT, the setpoint is above the room temperature, and the schedule is not waiting for a later period. Replace batteries on a battery model. Check the breaker and the disconnect at the boiler. A tripped breaker or a flipped disconnect can look like a dead boiler, and a power problem can make a good ignition system fail.</p>
<p>The gas valve, the burners, and the heat exchanger are not DIY territory. A gas valve that will not open, a cracked heat exchanger, or a burner that needs cleaning and adjustment requires a licensed technician. Do not bypass the flame sensor, the limit switch, or the pressure switch. Those devices exist to keep combustion gases out of the house. If the boiler locks out repeatedly, a reset will not fix a fault that is still there.</p>

<h2>What boiler repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Service call and diagnosis</td><td>$100-$250</td></tr>
<tr><td>Pressure adjustment and fill</td><td>$100-$300</td></tr>
<tr><td>Expansion tank replacement</td><td>$400-$900</td></tr>
<tr><td>Circulator pump replacement</td><td>$400-$900</td></tr>
<tr><td>Pressure relief valve replacement</td><td>$200-$500</td></tr>
<tr><td>Thermostat or control board</td><td>$150-$600</td></tr>
<tr><td>Heat exchanger replacement</td><td>$1,500-$3,500+</td></tr>
<tr><td>Boiler replacement</td><td>$3,000-$8,000+ depending on the system</td></tr>
</table>
<p>Prices vary by access, the size of the system, and whether the work is a swap or a full repair. A pressure adjustment is cheap. A heat exchanger or a new boiler is a different decision. Ask for the failed part and the meter reading or the fault code that supports the diagnosis. A quote that says only boiler repair without a cause is not useful.</p>

<h2>When to stop and call a boiler technician</h2>
<p>Stop at the gas valve, the burners, the heat exchanger, or any repair that opens the combustion side. Stop if you smell gas, if a carbon monoxide alarm sounds, or if the boiler keeps locking out after a reset. Stop if the pressure keeps dropping after you top it off, if the relief valve is discharging, or if the flue is blocked. A technician can test the combustion, the venting, and the controls, and can tell you whether the boiler is worth repairing. If the repair costs more than half of a comparable new boiler, compare the options before you approve the work.</p>
""",
    "before": "Turn the boiler off at the thermostat and the breaker before you open a panel. Do not loosen gas fittings, move the flue, or bypass a safety. If you smell gas or a carbon monoxide alarm sounds, leave the house and call the gas utility or the fire department.",
    "faqs": [
        ("Why does my boiler keep losing pressure?", "Usually a leak or a failed expansion tank. Check visible fittings and the relief valve, then watch the gauge after you top it off. If it drops again, stop adding water and have the system tested."),
        ("What should boiler pressure be?", "Many residential systems sit around 12 to 15 psi when cold, but the right range depends on the system and the manual. Use the gauge and the manufacturer's range, and treat a steady drop as a leak rather than a normal top-off."),
        ("Can I bleed radiators myself?", "Yes on many systems. Turn the heating off, let the system cool, put a towel and a cup under the valve, and open it slowly until water comes out. Bleed from the highest points, then check the pressure and top off if the manual allows it."),
        ("How much does boiler repair cost?", "Service calls run about $100-$250, an expansion tank or circulator often $400-$900, and a heat exchanger or a new boiler $1,500-$8,000+. Access and the failed part change the price, so ask for a written diagnosis before approving work."),
    ],
    "cta_title": "Get the boiler working again",
    "cta_text": "Browse more HVAC and home repair guides, or call a boiler technician if the pressure keeps dropping, the flue is blocked, or the repair needs the gas or combustion side.",
    "related": [
        ("How to Repair a Boiler: Complete Guide", "page27_hvac-boiler-repair.html"),
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
        ("How to Repair a Water Heater: Complete Guide", "page56_hvac-water-heater-repair.html"),
        ("How Your HVAC System Works: Complete Guide", "page09-hvac-system.html"),
        ("How to Repair a Furnace: Complete Guide", "page36_hvac-furnace-repair.html"),
    ],
})

PAGES.append({
    "file": "page260_toilet-toilet-repairs-near-me.html",
    "url": "page260_toilet-toilet-repairs-near-me.html",
    "title": "Toilet Repair: Fix a Running Tank, Weak Flush, and Base Leak",
    "desc": "A running toilet or a base leak usually comes from the flapper, fill valve, or wax ring. Shut off the water, test each part; know when to replace the toilet.",
    "h1": "How to Repair a Toilet: Diagnose the Running Tank and the Base Leak",
    "crumb": "Plumbing",
    "img": "img-toilet.jpg",
    "alt": "A two-piece toilet in a bathroom with the tank lid removed and a wrench nearby",
    "answer": "Most toilet problems come from the flapper, the fill valve, the chain, or a loose supply connection. Turn off the water, drain the tank, and test each part in order. Replace the cheap seals first, and replace the toilet when the bowl, tank, or wax ring is damaged.",
    "body": """
<h2>What a toilet repair covers</h2>
<p>A toilet has a tank, a bowl, a fill valve, a flapper, a supply line, and a wax ring that seals it to the floor. Repair covers the tank parts, the supply line, the mounting bolts, and the seal at the base. It does not cover a clogged drain in the wall or a broken vent stack, which is a different job. Most repairs are small. A flapper costs a few dollars, a fill valve a little more, and a wax ring less than a new toilet.</p>
<p>Two-piece toilets are the common type, with a tank that lifts off the bowl. One-piece toilets are smoother but harder to service because the tank and bowl are joined. If the tank is cracked or the bowl is cracked, replacement usually makes more sense than repair. Check the age and the condition of the porcelain before you buy parts.</p>

<h2>Diagnose the symptom</h2>
<p>A toilet that runs constantly is usually a flapper that does not seal, a chain that is too short or caught, or a fill valve that does not shut off. Put a few drops of food coloring in the tank and wait ten minutes without flushing. If color appears in the bowl, water is leaking past the flapper. A flush that is weak or incomplete can be a clogged rim, a worn flapper, a fill valve set too low, or a partial clog in the drain. A leak at the base can be a loose bolt, a worn wax ring, or a cracked flange. A leak between the tank and the bowl often points to the spud washer or the tank bolts.</p>
<p>Check the supply valve and the line for moisture. Dry everything with a towel, then run water and watch the connections for a few minutes. A slow leak can be harder to see than a steady one. If the toilet rocks, tighten the mounting bolts evenly and check the floor. A toilet that rocks after the bolts are snug may have a failed wax ring or a loose flange.</p>

<h2>Shut off the water and drain the tank</h2>
<p>Turn the supply valve clockwise until it stops. Flush the toilet to drain the tank, then hold the handle down to keep the tank empty. Use a sponge to remove the last water. Disconnect the supply line from the valve and put a towel or a small bucket under the connection. Old supply lines can crack when they are moved, so have a replacement on hand before you start. If the valve will not turn or it leaks when you touch it, stop and call a plumber.</p>
<p>Remove the tank lid and set it somewhere safe. Lift the tank straight up and off the bowl if you need to replace the tank parts from the top. Keep the hardware in a cup so it does not get lost. Do not pry at the porcelain or drop the lid.</p>

<h2>Replace the flapper and adjust the chain</h2>
<p>Unhook the chain from the lever and lift the old flapper off the overflow tube. Some flappers slide off the tube, and some use a clamp or a hinge. Compare the new flapper with the old one before you install it. The size and shape have to match the seat. Seat the new flapper on the overflow tube, reconnect the chain with a little slack, and lower the tank onto the bowl. Turn the water on and let it fill. Flush several times and watch the seal. If the flapper is rubbing or the chain is pulling it out of position, adjust the chain.</p>
<p>If the new flapper still leaks, check the seat for mineral buildup or damage. A rough seat can be cleaned with a cloth, but a cracked seat needs a new flapper with a different seal or a new toilet. Do not force a flapper that does not fit.</p>

<h2>Replace the fill valve</h2>
<p>Shut the water off and drain the tank as before. Disconnect the supply line and remove the old fill valve. Most models have a locknut underneath and a nut on top. Note the height before you remove it, or buy a valve that adjusts to your tank. Set the new valve so the overflow tube extends about an inch above the water line. Install the gasket and the locknut, connect the supply line, and turn the water on slowly. Adjust the float so the water stops about an inch below the top of the overflow tube. Let it run for a minute and check for leaks at the connections.</p>
<p>If the valve hisses or the water runs to the overflow, the float or the seal needs adjustment. A fill valve that does not shut off can waste water all day. Replace it rather than adjusting a seal that is worn through.</p>

<h2>Fix a base leak or a wobbly toilet</h2>
<p>Shut the water off and drain the tank. Remove the mounting nuts at the base and rock the toilet gently to see how much it moves. If the bolts are snug and the toilet still rocks, the wax ring may have failed. Scrape off the old wax, check the flange and the floor for cracks or rot, and install a new wax ring with the toilet centered. Set the toilet back, press it down to compress the ring, and tighten the bolts evenly in small steps. Do not overtighten; cracked porcelain is permanent. Run water and check for a leak under the base before you use the toilet heavily.</p>
<p>If the floor around the base is soft, the flange is cracked, or the toilet leaks again after a new wax ring, stop. That can be a floor or subfloor problem that needs a plumber. A toilet that leaks at the base can damage the floor and grow mold.</p>

<h2>What toilet repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Flapper replacement</td><td>$10-$40 for the part, or free to $50 installed</td></tr>
<tr><td>Fill valve replacement</td><td>$15-$75 for the part</td></tr>
<tr><td>Supply line replacement</td><td>$10-$30</td></tr>
<tr><td>Wax ring replacement</td><td>$15-$50 for the part, plus $150-$400 installed</td></tr>
<tr><td>Tank or bowl repair</td><td>Usually replacement if the porcelain is cracked</td></tr>
<tr><td>Toilet replacement</td><td>$200-$600+ installed depending on the model</td></tr>
<tr><td>Service call</td><td>$100-$250</td></tr>
</table>
<p>Prices vary by the type of toilet, the parts, and whether you do the work yourself. A flapper is a cheap fix that solves most running toilets. A wax ring replacement is more work because the toilet has to come off the floor. Ask for the part name and the reason for the repair before you approve a quote.</p>

<h2>When to stop and call a plumber</h2>
<p>Stop if the water supply valve will not close or it leaks when you turn it, if the bowl or tank is cracked, if the floor around the base is soft, or if the toilet leaks again after a new wax ring. Stop if the clog is in the drain rather than the tank, if you smell sewage, or if the toilet is on a system you do not understand. A plumber can check the drain, the flange, and the water supply, and can tell you whether a repair or a replacement makes sense.</p>
""",
    "before": "Turn off the water at the supply valve and drain the tank before you remove anything. Do not force a stuck supply line or over-tighten the closet bolts. If the floor around the base is soft or the toilet rocks after the bolts are snug, stop and call a plumber.",
    "faqs": [
        ("Why does my toilet run constantly?", "The flapper is the usual cause. It may be worn, misaligned, or held open by a chain. Put dye in the tank and check the bowl. If color appears, replace the flapper or adjust the chain and the seal."),
        ("How do I fix a weak flush?", "Check the rim jets for clogs, make sure the fill valve fills to the right level, and replace a worn flapper. A weak flush is often a partial clog or a flapper that does not seal, not a reason to use a stronger cleaner."),
        ("Should I replace the wax ring or the whole toilet?", "Replace the wax ring when the toilet is solid and the leak is at the base. Replace the toilet when the bowl or tank is cracked, the floor is damaged, or the toilet is old and repeatedly leaking."),
        ("How much does it cost to repair a toilet?", "A flapper or fill valve is often $10-$75 for parts. A wax ring replacement usually runs $150-$400 installed, and a new toilet $200-$600+ depending on the model and the area."),
    ],
    "cta_title": "Stop the leak and the running water",
    "cta_text": "Browse more plumbing and home repair guides, or call a plumber if the supply valve will not close, the floor is soft, or the toilet leaks again after a new wax ring.",
    "related": [
        ("How to Repair a Toilet: Complete Guide", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair Guide: Diagnose Before You Shop", "page254_toilet-toilet-repair-guide.html"),
        ("How to Fix a Leaky Faucet: Complete Guide", "page03-leaky-faucet.html"),
        ("How to Unclog a Sink: Complete Guide", "page05-unclog-sink.html"),
        ("How Much Does Toilet Repair Cost in 2026?", "page256_toilet-toilet-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page150_footwear-footwear-repairs.html",
    "url": "page150_footwear-footwear-repairs.html",
    "title": "Shoe and Boot Repair: Soles, Seams, and Heels at Home",
    "desc": "Shoes and boots fail at the soles, heels, seams, and upper. Learn which repairs you can do at home, when to use a cobbler, and what each repair costs.",
    "h1": "How to Repair Shoes and Boots: What a Cobbler Can Fix",
    "crumb": "Footwear",
    "img": "img-shoes.jpg",
    "alt": "A worn leather boot with a separating sole resting on a workbench",
    "answer": "Shoes and boots fail in predictable places: soles, heels, seams, and the upper. Minor stitching and adhesive repairs can be done at home, but sole replacement and structural work belong with a cobbler. Match the repair to the material and the damage before you buy anything.",
    "body": """
<h2>What shoe and boot repair covers</h2>
<p>A shoe has an upper, a lining, an insole, a midsole, an outsole, and sometimes a heel and a welt. Repair covers the parts that wear or separate: the outsole, the heel, the stitching, a seam, a small hole, or a separated sole. Cobblers resole shoes, replace heels, stitch seams, and patch leather. A shoe repair shop may do the same work with less specialized equipment.</p>
<p>Not every shoe is worth repairing. A cemented sneaker with a worn midsole may be cheaper to replace. A welted or stitch-down boot can often be resoled multiple times. The construction matters as much as the damage. If you do not know how the shoe is built, ask the cobbler before you commit to a repair.</p>

<h2>Assess the shoe first</h2>
<p>Look at where the wear is. Thin tread on the outsole is a resole candidate. A heel that has worn down to the top of the lift needs a new heel or tip. A sole that is separating from the upper at the welt is a more serious repair. A crack in the upper, a torn lining, or a collapsed midsole may not be fixable. Check the inside for wear through the insole, and test the flex point where the shoe bends. If the shoe bends only in one spot, the structure may be failing.</p>
<p>Compare the repair cost with the cost of a comparable new pair. A simple seam stitch may be worth it on a good boot. A full resole on a cheap cemented shoe often is not. Bring the shoe to a repair shop and ask for a quote before you do anything.</p>

<h2>Clean and dry the shoe before you work</h2>
<p>Remove the laces and the insoles. Brush off dirt and use a mild soap and water for the upper. Dry the shoe away from direct heat, and let it dry completely before you apply glue or stitch. Heat can warp leather and soften adhesives. Condition leather after it is clean and dry, but do not oil a suede or nubuck shoe unless the product is made for it. A shoe that is still damp will not glue well.</p>

<h2>Stitch and seam repairs at home</h2>
<p>Small seam repairs and a few stitches can be done at home. Use a heavy needle and strong thread made for leather or canvas. Wax the thread so it slides through the material. Mark the tear with a pin, start with a backstitch, and work the needle through from the inside so the knot stays hidden. Pull the stitches snug but not so tight that the leather puckers. Finish with a backstitch and a knot. A drop of fabric or leather glue can hold the edges while the stitches do the work.</p>
<p>Patch a hole with a piece of leather or heavy canvas that is slightly larger than the tear. Clean both surfaces, apply a glue made for the material, press the patch on, and weight it while it cures. Do not use superglue on a surface you plan to resole or clean later. Test a small area first, especially on a light-colored upper.</p>

<h2>Sole and heel repairs that need a cobbler</h2>
<p>A resole means separating the old sole, replacing the midsole or outsole, and reattaching the upper. That takes a lasting form, a stitching machine, and experience. A cobbler can do it on a welted or stitch-down shoe. A heel tip or a lift is a smaller job that some shops do quickly. If the sole is only worn at the edge, a tap-down or a partial resole may be enough.</p>
<p>Do not try to glue a split sole back together and walk on it. The glue may hold for a step and fail under load. A split sole can also let water into the lining. If the damage is small and the shoe is cheap, replace the shoe. If it is a good boot, take it to a cobbler.</p>

<h2>Care that extends the life of a shoe</h2>
<p>Clean the shoes after they get dirty, and let them dry naturally. Use shoe trees to hold the shape and absorb moisture. Rotate pairs so each one dries between wears. Store them out of damp places and away from direct heat. For leather, condition it once or twice a year and use a waterproofing product made for the material. For mesh and knit shoes, a cleaning brush and a mild soap are usually enough. Replace insoles when they flatten, and lace them so the eyelets do not rub.</p>

<h2>What shoe and boot repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Seam stitch or small patch</td><td>$15-$50</td></tr>
<tr><td>Heel tip or lift replacement</td><td>$10-$40</td></tr>
<tr><td>Full heel replacement</td><td>$30-$100</td></tr>
<tr><td>Resole a casual shoe</td><td>$40-$120</td></tr>
<tr><td>Resole a boot</td><td>$75-$200</td></tr>
<tr><td>Midsole or structural repair</td><td>Often not worth it on a low-cost shoe</td></tr>
<tr><td>Replacement shoe</td><td>Varies widely; compare before you repair</td></tr>
</table>
<p>Prices vary by the shop, the material, and the size of the job. A heel tip is a quick fix. A full resole is a real repair. Ask whether the cobbler has replaced that style before, and whether the warranty covers the work.</p>

<h2>When to stop and go to a cobbler</h2>
<p>Stop and take the shoe to a cobbler if the upper is cracked, the sole is split through the welt, the midsole is collapsed, or the shoe loses its shape. Also go if the repair cost is close to the price of a new pair, if the shoe is under warranty, or if you are not comfortable working with leather and adhesives. A cobbler can tell you whether the repair will hold and what it will cost before you commit.</p>
""",
    "before": "Work on clean, dry shoes with the laces and insoles out. Do not apply adhesive to a surface you have not tested, and do not force a sole that is bonded to the midsole. Take the shoe to a cobbler if the upper is cracked, the sole is split through the welt, or the repair cost is close to a new pair.",
    "faqs": [
        ("Can I resole shoes myself?", "A simple heel tip or a stitch repair can be a home job, but a full resole needs a lasting form and a stitching machine. Cemented shoes may not be worth resoling at all. Ask a cobbler to assess the construction first."),
        ("How do I stop a sole from separating?", "Clean the edges, apply a glue made for shoes, press the sole back into place, and weight it while it cures. Do not use superglue. If the separation is at the welt or the damage is through the midsole, use a cobbler."),
        ("When should I replace shoes instead of repairing them?", "Replace them when the upper is torn through, the midsole is collapsed, the shoe no longer supports you, or the repair costs close to a new pair. A good welted boot is usually worth repairing."),
        ("How much does it cost to repair shoes?", "A seam stitch or patch is often $15-$50, a heel tip $10-$40, and a full resole $40-$200 depending on the shoe. Get a quote before the work, and ask what the warranty covers."),
    ],
    "cta_title": "Get more life out of your shoes",
    "cta_text": "Browse more footwear and home repair guides, or take a good boot to a cobbler if the sole is split through the welt or the upper is cracked.",
    "related": [
        ("How to Repair Shoes and Boots: Complete Guide", "page144_footwear-footwear-repair.html"),
        ("Footwear Repair Guide: Fix Soles, Seams, and Heels", "page156_footwear-footwear-repair-guide.html"),
        ("Footwear Repair Tips: 10 Mistakes to Avoid", "page148_footwear-footwear-repair-tips.html"),
        ("Footwear Repair Checklist: What to Check First", "page152_footwear-footwear-repair-checklist.html"),
        ("Footwear Repair Cost: Resoles, Heels, and Stitches", "page158_footwear-footwear-repair-cost.html"),
    ],
})

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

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
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
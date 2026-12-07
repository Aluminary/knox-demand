"""Batch 31: garbage disposal, chimney, and pool repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page328_garbage-garbage-repairs.html",
    "url": "page328_garbage-garbage-repairs.html",
    "title": "How to Fix a Garbage Disposal: Leaks, Clogs, and Jams",
    "desc": "Fix a garbage disposal that leaks, hums without spinning, or drains slowly. Test the mount, flywheel, and drain line, and learn when to replace the unit.",
    "h1": "Fix a Garbage Disposal That Leaks, Hums, or Won't Drain",
    "crumb": "Garbage Disposal",
    "img": "img-garbage-disposal.jpg",
    "alt": "A garbage disposal under a kitchen sink with the drain pipe disconnected for inspection",
    "answer": "A disposal that hums but does not turn is usually jammed. A leak often starts at the sink flange, the dishwasher connection, or the drain pipes. Slow drainage points to a clog below the unit, not inside it. Turn off the power before you reach under the sink. Clear jams with the hex key or by hand after the power is off, and replace parts that are cracked or worn.",
    "body": """
<h2>Start with the symptom</h2>
<p>A disposal can fail in a few distinct ways. Humming without turning usually means the flywheel is stuck, often on a piece of glass or bone. Leaks appear at the sink flange, the dishwasher hose connection, the drain pipe, or the bottom of the housing. Slow drainage points to a clog below the unit, not inside it. A disposal that runs and drains but rattles may have a loose mounting plate or a worn shredder ring.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Hums, does not turn</td><td>Jammed flywheel or foreign object</td><td>Power off, hex key from underneath</td></tr>
<tr><td>Leaks at the sink bowl</td><td>Worn flange gasket or loose screws</td><td>Dry the area, tighten or replace the gasket</td></tr>
<tr><td>Leaks at the discharge pipe</td><td>Loose slip nut or worn washer</td><td>Tighten by hand, then a quarter turn</td></tr>
<tr><td>Water backs up when it runs</td><td>Clog in the trap or the line beyond</td><td>Clean the trap, snake the line</td></tr>
<tr><td>Runs but drains slowly</td><td>Partial clog or worn shredder</td><td>Check the trap and the draining path</td></tr>
<tr><td>Rattles or chatters</td><td>Loose plate or worn shredder ring</td><td>Look for loose parts, then inspect the ring</td></tr>
</table>

<h2>Shut off the power first</h2>
<p>Unplug the disposal or turn off the breaker. Under-sink outlets are often on a GFCI or a shared circuit, and a live unit can start if someone flips a switch. Put a bucket under the trap and towels on the cabinet floor. Never put your hand into the disposal, even when it is unplugged. The blades are guarded, but the flywheel and the cutout can still move if the unit is powered.</p>

<h2>Clear a jam</h2>
<p>Turn the power off at the breaker, not just at the wall switch. Look down the drain with a flashlight. Remove objects that are reachable with pliers, tongs, or a hook. Do not use your fingers. If the unit hums, the flywheel is likely locked.</p>
<p>From underneath, insert the hex wrench or Allen key into the center socket on the bottom of the disposal and turn it back and forth until the flywheel moves free. Then turn it the other way. Once the wheel turns, restore the breaker or press the reset button on the bottom of the unit. Run cold water and test with a few scraps of material.</p>
<p>If it hums again, stop. The jam may be deeper, or the shredder ring may be broken. Repeat the hex-key check only with the power off. A disposal that will not turn after the wheel moves free may have a seized motor or a damaged flywheel, and that usually means a new unit.</p>

<h2>Fix a leak at the sink flange</h2>
<p>The flange is the ring that sits under the sink bowl. Water here usually means the gasket has dried, the mounting screws are loose, or plumber's putty has cracked. Tighten the screws evenly, a little at a time, and check for movement. If the gasket is hard or cracked, pull the disposal, clean the surface, and fit a new gasket or a fresh ring of putty. Reuse the same mounting hardware if it is not corroded.</p>
<p>Run water and check with a dry paper towel around the flange. A slow weep shows up as a dark ring. If the leak is under the flange and around the disposal body, the gasket or the flange bolts are the likely source. If the leak is at the top of the housing where the pipes connect, the issue is usually the discharge pipe or its gasket.</p>

<h2>Repair the dishwasher and drain connections</h2>
<p>A dishwasher hose attaches to the disposal's dishwasher inlet or to an air gap on the sink. Tighten the hose clamp, and check that the hose is not kinked or pinched behind the cabinet. If the connection is at the disposal's side, the rubber gasket may have slipped. Re-seat it and tighten the clamp.</p>
<p>Drain leaks often come from the P-trap or the slip nuts. Tighten the slip nuts by hand, then with pliers only a quarter turn. Replace a cracked trap or a hardened washer. If water backs up into the sink when the disposal runs, the line beyond the trap may be clogged. Snake the line or call a plumber.</p>

<h2>Deal with grinding and poor drainage</h2>
<p>A grinding sound usually means a hard object is caught in the shredder. Turn the power off, use the hex key to turn the flywheel by hand, and remove the object with pliers. Do not run the disposal to clear it. A worn shredder ring can also cause chatter and poor grinding; replace it if it is missing teeth.</p>
<p>If water drains slowly, check the trap for a clog and the drain hose for a blockage. A disposal that drains but the sink gurgles may have a vent problem or a partially blocked line. If the unit is old and the housing is cracked, the bottom seal is worn, or the leak is from the body, replacement is usually the better spend.</p>

<h2>When to replace the disposal</h2>
<p>Most disposals last ten to fifteen years. A unit that leaks from the body, has a cracked housing, needs a new motor, or jams repeatedly is often cheaper to replace than to repair. Compare the cost of a new unit with the price of the repair. A basic batch or continuous feed unit runs $80 to $250, and installation adds labor if you do not do it yourself.</p>
<p>Call a plumber if you cannot stop the leak, if the drain line is backing up, if the disposal is wired into a circuit you cannot identify, or if the unit is under warranty. Do not overtighten the flange bolts or the drain compression nuts. If the sink and disposal share a drain that is partly blocked, clearing the disposal alone will not fix the backup.</p>

<h2>Costs and when to call a plumber</h2>
<p>A replacement gasket or putty ring runs $5 to $20. A new flange kit or drain assembly may run $15 to $40. A plumber may charge a service call plus labor, often $150 to $400 for a common repair. A new disposal runs $80 to $250, and installed runs more depending on the unit and the sink.</p>
<p>Call a plumber if the leak returns after you reseat the gasket, if the unit is still jammed after two clears, or if you are not comfortable working under a sink with water and wiring nearby. If the disposal is more than twelve years old and the housing is cracked, replacement is often the better spend.</p>
""",
    "before": "Unplug the disposal or turn off the breaker before you reach under the sink. Put a bucket and towels under the trap. Never put your hand into the disposal, even when it is unplugged. Know where the breaker panel is before you start.",
    "faqs": [
        ("Why does my garbage disposal hum but not spin?", "A jam is the usual cause. Turn off the breaker, remove any object you can reach with pliers, then turn the flywheel by hand with the hex key from underneath. Restore power and reset the unit. If it hums again, stop and check for a deeper jam or a broken shredder ring."),
        ("Why is my garbage disposal leaking under the sink?", "Most leaks start at the sink flange, the dishwasher hose connection, or the discharge pipe. Dry the area, run water, and watch where the water appears. Tighten loose mounting screws or slip nuts, replace a cracked gasket, and reseat the dishwasher hose. A leak from the housing body usually means replacement."),
        ("How do I clear a jammed garbage disposal safely?", "Turn off the power at the breaker. Look with a flashlight and remove reachable objects with pliers or tongs, not your fingers. Insert the hex key into the center socket under the unit and turn it back and forth until the flywheel moves free. Then reset the unit and test with cold water."),
        ("How much does it cost to replace a garbage disposal?", "A basic disposal runs $80 to $250, and installed costs depend on the unit and the sink. A gasket or flange kit often runs $5 to $40. A plumber may charge $150 to $400 for a common repair. Compare the quote with the price of a new unit before you approve the work."),
    ],
    "cta_title": "Compare garbage disposal repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between repairing the disposal and replacing it.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Garbage Disposal", "page322_garbage-garbage-repair.html"),
        ("How to Fix a Leaky Faucet", "page03-leaky-faucet.html"),
        ("How to Fix a Sink: Drains, P-Traps, Leaks, and Clogs", "page228_sink-sink-repairs.html"),
        ("How to Repair Common Appliances: Washers, Dryers, and More", "page134_appliances-appliance-repair.html"),
    ],
})

PAGES.append({
    "file": "page308_chimney-chimney-repairs.html",
    "url": "page308_chimney-chimney-repairs.html",
    "title": "How to Repair a Chimney: Crown, Flue, and Masonry Cracks",
    "desc": "Repair a cracked chimney crown, loose mortar, or a damaged flue. Inspect from the ground and roof, plan the masonry work, and know when to call a chimney pro.",
    "h1": "Repair a Chimney Before the Masonry Gives Way",
    "crumb": "Chimney",
    "img": "img-chimney.jpg",
    "alt": "A brick chimney with a damaged crown and a missing cap, viewed from the side",
    "answer": "Chimney problems are mostly water and masonry. A cracked crown lets rain into the flue and the house. Deteriorated mortar joints let water move through the stack. A damaged flue tile or liner can let heat and gases escape. Inspect from a distance, use a camera or a pro for the flue, and repair the crown and cap first when the masonry is sound.",
    "body": """
<h2>Inspect from a safe distance first</h2>
<p>Start with the ground. Walk the property and look at the chimney from several angles, including the roofline if you have a clear view. Look for a crown that is cracked, crumbling, or pulling away from the bricks, a cap that is missing or loose, bricks that are spalling or hollow-sounding, and mortar joints that are sanded away. A lean in the stack is a serious sign and needs a professional.</p>
<p>Do not climb the roof alone. Roof work needs a secure anchor, a harness, and a helper, and wet or icy shingles are a bad surface. If you are not set up for roof work, hire someone for the roof inspection and do the ground-level checks yourself. A camera on a long pole or a phone with a zoom lens can show the flue and the interior without the climb.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Cracks in the crown</td><td>Age, freeze-thaw, or poor original pouring</td><td>Width, depth, and whether the crown is separating</td></tr>
<tr><td>White powdery staining</td><td>Water moving through the masonry</td><td>Where the water enters and how often</td></tr>
<tr><td>Missing or loose cap</td><td>Weather damage or loose fasteners</td><td>Whether the flue is open and capped</td></tr>
<tr><td>Water in the firebox</td><td>Cracked crown, bad cap, or failed flashing</td><td>When it happens and how much appears</td></tr>
<tr><td>Loose mortar joints</td><td>Weathering and age</td><td>How deep the joints are and whether bricks move</td></tr>
<tr><td>Leaning or bulging stack</td><td>Structural failure or frost damage</td><td>Do not touch it; call a pro</td></tr>
</table>

<h2>Repair a cracked crown</h2>
<p>The crown is the concrete slab at the top of the chimney. It sheds water away from the flue. Small cracks can be cleaned out and filled with an epoxy mortar or a concrete crack repair product. Prepare the crack, remove loose material, and follow the product's curing time. Do not just smear mortar over a wide crack.</p>
<p>A crown that is crumbling, wide open, or separated from the bricks usually needs a new crown. That is a larger job because it involves cutting back the masonry, building a form, and pouring the new crown with the right slope. If the crown is failing, water is reaching the bricks and the flue. Replacing the crown early is often cheaper than rebuilding the stack later.</p>
<p>After the repair, check the slope. Water should run off the crown and away from the flue. A crown that slopes toward the chimney can feed water back into the structure. Seal the flue opening with a proper cap, and make sure the cap does not block the draft.</p>

<h2>Re-point loose mortar joints</h2>
<p>Re-pointing means removing the old, crumbling mortar from the joints and filling them with fresh mortar. Choose a mortar mix that is a little softer than the brick, so the brick takes the load instead of the joint. Pre-mix the mortar to a firm, peanut-butter consistency, and dampen the joints before you fill them so the brick does not pull moisture from the mortar.</p>
<p>Scrape out the joint to a uniform depth, about three-quarters of an inch, and remove dust. Fill the joint in stages, press the mortar in with a joint tool, and strike it flush. Work in short sections so the mortar does not dry before you tool it. Keep the mortar off the face of the brick and the flue.</p>
<p>Let the mortar cure slowly. Hot, windy weather can dry it too fast and cause it to crack. Do not water or cover a mortar repair that the manufacturer says should cure on its own. If the joints are deep and the bricks are loose, stop and have the masonry checked. Re-pointing will not fix a stack that is moving.</p>

<h2>Check the flue and the liner</h2>
<p>The flue carries exhaust up and out. A cracked terra cotta tile can let heat and gases escape into the wall or the room. Look for cracked tiles, a collapsed liner, or a flue that is blocked with creosote or debris. A mirror or a camera inspection can show the tiles from below. If you cannot see the flue clearly, hire a chimney sweep or a chimney inspector.</p>
<p>A damaged liner often means a stainless steel liner insert, which is sized to the flue and the appliance. That is a job for a technician because it involves measuring, cutting, flashing, and securing the liner. Do not run a fireplace or a furnace vent through a cracked flue. If the flue is the only heat source for the house, keep the appliance out of service until it is repaired.</p>

<h2>Replace the cap, flashing, and missing pieces</h2>
<p>A chimney cap keeps rain and animals out of the flue. Replace a bent or missing cap with one that matches the flue size and allows draft. Check the fasteners and the mounting brackets. If the cap is held by the crown, make sure the new cap does not sit in a spot where water collects.</p>
<p>Flashing is the metal that seals the roof where the chimney passes through. If it has pulled away or is corroded, water can enter the roof and the wall. Re-flashing usually means tearing off the roof covering, which is a larger repair. Sealants can buy time, but they are not a substitute for proper flashing.</p>

<h2>When to call a chimney professional</h2>
<p>Call a chimney mason or inspector if the stack is leaning or bulging, if bricks are spalling in numbers, if the flue is cracked or collapsed, if the crown is separating, or if you see water inside the firebox after rain. A professional can camera-inspect the flue, check the foundation, and quote the structural work.</p>
<p>Also call if you smell smoke or burning when the fireplace is not in use, if you find creosote buildup beyond normal sweeping, or if the chimney serves a furnace or water heater vent. Those are different systems and need different clearances. Do not seal a flue that is part of a venting system without knowing what is below it.</p>

<h2>Costs and when to call a pro</h2>
<p>A crown crack repair often runs $300 to $1,500. Repointing a chimney commonly runs $5 to $15 per square foot, or a few hundred to about $1,000 for a small chimney. A new crown may run $1,000 to $3,000. A stainless liner insert often runs $2,000 to $5,000 or more, depending on height and access.</p>
<p>Call a pro before you start if the chimney is taller than two stories, if the work is above the roof line, if the flue is part of a gas or oil vent, or if you see any sign of structural movement. Chimney work combines roofing, masonry, and fire safety. A small crack on the ground floor is a different job from a crown replacement at the top of a tall stack.</p>
""",
    "before": "Do not climb the roof without a harness, anchor, and a helper. Keep the fireplace and any appliance venting through that chimney out of service until the flue is checked. Wear eye protection and a dust mask when you chip old mortar. Have a bucket and a tarp ready for falling debris.",
    "faqs": [
        ("How do I know if my chimney needs repair?", "Look for a cracked or crumbling crown, missing mortar, spalling bricks, a loose cap, and water inside the firebox. White staining and a leaning stack are signs of water or structural problems. If you cannot see the flue, have it camera-inspected."),
        ("Can I repair a chimney crown myself?", "Small cracks can be cleaned out and filled with an epoxy mortar or crack repair product. A crumbling or wide-open crown usually needs a new crown, which is a larger masonry job. Call a pro if the work is above the roof line or if the crown is separating from the bricks."),
        ("How much does it cost to repair a chimney?", "A crown crack repair often runs $300 to $1,500. Repointing commonly runs $5 to $15 per square foot. A new crown may run $1,000 to $3,000, and a stainless liner insert often runs $2,000 to $5,000 or more. Get a quote that separates the inspection, the masonry, and the flue work."),
        ("Why is water coming into my fireplace?", "Water can enter through a cracked crown, a missing cap, failed flashing, or loose mortar. It can also mean a cracked flue tile or a blocked chimney. Dry the firebox, find where the water enters, and keep the fireplace out of use until the source is fixed."),
    ],
    "cta_title": "Compare chimney repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between a crown repair, repointing, and a full chimney rebuild.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Chimney", "page302_chimney-chimney-repair.html"),
        ("How to Repair a Fireplace", "page34_fireplace-fireplace-repair.html"),
        ("How to Repair a Boiler", "page27_hvac-boiler-repair.html"),
        ("How to Repair a Roof Leak", "page10-roof-gut.html"),
    ],
})

PAGES.append({
    "file": "page60_pool-pool-repairs.html",
    "url": "page60_pool-pool-repairs.html",
    "title": "How to Repair a Pool: Pump, Leak, and Heater Problems",
    "desc": "Fix a pool pump that loses prime, find a leak before it wastes water, and troubleshoot a pool heater. Include safety checks and when to call a pool tech.",
    "h1": "Fix a Pool Pump, Leak, or Heater Problem",
    "crumb": "Pool",
    "img": "img-swimming-pool.jpg",
    "alt": "An outdoor pool with the equipment pad and pump visible beside the water",
    "answer": "Pool problems usually start with the pump, the water level, or a leak. A pump that loses prime often has air in the system or a clogged basket. A leak shows up as a drop in water level, wet spots around the equipment, or a crack in the shell or liner. Fix the leak before you buy parts. Heater problems often come from airflow, flow, or a failed element.",
    "body": """
<h2>Find the problem before you buy parts</h2>
<p>Write down the symptom and when it started. A pump that runs but does not move water is different from one that does not run at all. A leak that appears only after the pump runs points to the equipment. A slow drop in water level every week points to a leak in the shell, the fittings, or the pool walls.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Pump runs, no water flow</td><td>Air in the system, closed valve, or clogged basket</td><td>Water level, valves, strainer basket</td></tr>
<tr><td>Pump loses prime quickly</td><td>Suction air leak or worn seal</td><td>Lids, unions, and the pump seal</td></tr>
<tr><td>Water level drops daily</td><td>Leak in the shell, liner, or fittings</td><td>Mark the level and watch it for a day</td></tr>
<tr><td>Pump is loud or vibrating</td><td>Clogged impeller, worn bearings, or misalignment</td><td>Basket, impeller, and mount bolts</td></tr>
<tr><td>Heater does not heat</td><td>Flow, airflow, or a failed element or igniter</td><td>Flow switch, bypass valves, and error code</td></tr>
<tr><td>Water near the equipment</td><td>Leak at a union, valve, or pump housing</td><td>Dry everything and watch where it appears</td></tr>
</table>

<h2>Fix a pump that loses prime</h2>
<p>Priming is about removing air and getting water into the pump. Check the water level in the skimmer and the main drain. A level too low can pull air through the skimmer. Open the valves that feed the pump, and make sure the strainer basket is seated and not cracked.</p>
<p>Open the air bleed valve on the pump housing if it has one. Run the pump and let water sputter from the valve until it runs steady, then close the valve. If the pump still loses prime, look for air leaks on the suction side. A loose union, a bad O-ring, or a cracked lid gasket can pull air. Tighten or replace the gasket, and check the pump seal.</p>
<p>A clogged basket is common after a storm or a long stretch without cleaning. Turn off the pump, remove the basket, rinse it, and check the impeller behind it for leaves or grit. Do not reach into the pump housing with the power on.</p>

<h2>Find a leak before you repair it</h2>
<p>Mark the water level with a pencil or a piece of tape and check it after 24 hours with the pump off. Then check it with the pump running. A drop that happens only when the pump runs may be a return fitting or a plumbing leak. A drop that happens in both conditions may be evaporation, but a large drop still needs a closer look.</p>
<p>Look for wet spots, scale, or green algae around the equipment pad, the return fittings, and the steps. Follow the water back to its source. A dye test near a fitting can show movement. For a shell or liner leak, a pressure test or a leak detection service is more reliable than guessing.</p>
<p>Do not patch a leak in the shell before you know where it is. A patch can move, and the leak can travel along the wall. If the leak is underground or in the slab, call a pool tech with the right equipment. Patching a visible liner puncture is different from finding a leak in the structure.</p>

<h2>Repair a vinyl liner or plaster surface</h2>
<p>A small puncture in a vinyl liner can often be patched with a peel-and-stick patch or a patch kit. Clean and dry the area, round the corners of the patch, and press it down firmly. Let it cure as the instructions say. Keep the pool out of the repaired area for the recommended time.</p>
<p>A tear along a seam or a large hole usually needs a professional. Plaster that has popped or delaminated can be patched with a plaster repair product, but widespread cracking means the surface is failing. A liner that has shrunk or torn at the seams is a replacement job in most cases.</p>
<p>Check the water level and the equipment while the repair cures. A liner repair will not hold if the water is under the right pressure against a broken fitting. Fix the fitting first if the leak is coming from the plumbing.</p>

<h2>Troubleshoot a pool heater</h2>
<p>A heater that will not heat often has a flow problem before it has a heating problem. Check the flow switch, the bypass valves, and the filter. A dirty filter or a clogged diffuser can reduce flow. Make sure the heater is set to the right mode and that the water is within the operating range.</p>
<p>Electric heaters use elements and a thermostat. Gas heaters use a burner, a heat exchanger, and a control system. Do not open the gas side of the heater. If you smell gas, shut off the supply and call the gas utility or a qualified technician. A heater that trips its breaker or shows an error code may need a service call.</p>
<p>Check the airflow on a gas heater and the venting. A blocked vent or a dirty heat exchanger can be a safety issue. If the heater works for a few minutes and then shuts down, the high-limit switch or a sensor may be tripping. That is a diagnostic job for a pool tech.</p>

<h2>Maintain the equipment and winterize</h2>
<p>Clean the pump basket and the filter on a schedule, and check the oil or grease only if the manufacturer calls for it. Tighten the housing bolts and look for cracks in the pump housing. Keep the equipment pad clear of debris and rake leaves away from the intake.</p>
<p>In freezing weather, shut off the pump, breaker, and the valves that hold water in the lines. Drain the pump, the filter, and the heater as the manufacturer directs. Blow out the lines with air if the system requires it. A freeze crack in a pump or a line is an expensive repair.</p>
<p>If you are away for a long time, lower the water level and cover the pool. A cover that does not fit well can trap water and stress the liner. Check the cover and the equipment when you return, and restart the pump slowly.</p>

<h2>Costs and when to call a pool technician</h2>
<p>A pump replacement often runs $300 to $1,200 installed, depending on the pump and the work. A heater replacement can run $1,500 to $4,000 or more. Leak repair varies widely, from a small patch to a structural repair. A liner replacement is usually a larger project than a patch.</p>
<p>Call a pool tech if the heater is gas or electric and you cannot find a simple flow problem, if the leak is in the shell or the slab, if the pump motor is burnt or the housing is cracked, or if the pool is the only heat source for part of the home. Keep electrical and gas work to qualified people, and shut off power before you open the pump housing.</p>
""",
    "before": "Turn off the pump and the breaker before you open the strainer housing or the pump. Never reach into a pump or filter while it is running. Wear eye protection when you handle chemicals. Know where the main shutoff and the breaker panel are before you start.",
    "faqs": [
        ("Why did my pool pump stop priming?", "Air in the system, a closed valve, a low water level, or a clogged basket are common causes. Check the water level, open the valves, clean the basket, and bleed air from the pump housing. If it still loses prime, look for an air leak on the suction side or a worn pump seal."),
        ("How do I find a leak in my pool?", "Mark the water level and watch it with the pump off and on. Look for wet spots, scale, and algae around the equipment and fittings. A dye test can show movement at a joint. For a shell or slab leak, use a pressure test or call a pool tech."),
        ("Can I repair a vinyl pool liner myself?", "A small puncture can often be patched with a proper liner patch. A tear along a seam, a large hole, or a liner that has shrunk usually needs a professional. Fix any leaking fitting first, and follow the patch's cure time before you use the pool."),
        ("How much does it cost to repair a pool pump or heater?", "A pump replacement often runs $300 to $1,200 installed. A heater replacement can run $1,500 to $4,000 or more. Leak repair depends on the location and the access. Get a quote that lists the diagnosis, the parts, and the labor."),
    ],
    "cta_title": "Compare pool repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between repairing the pool equipment and calling a pool tech.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Pool", "page54_pool-pool-repair.html"),
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
        ("Home Maintenance Checklist", "page15-checklist.html"),
        ("How to Reduce HVAC Energy Use and Fix Common Problems", "page62_hvac-energy-repair.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        t, d = p["title"], p["desc"]
        print(p["file"], "title", len(t), "desc", len(d))
        assert 50 <= len(t) <= 60, (p["file"], "title", len(t), t)
        assert 150 <= len(d) <= 160, (p["file"], "desc", len(d), d)
        html = render(p)
        body = html.split("<body>", 1)[1].split("</body>", 1)[0]
        text = re.sub(r"<[^>]+>", " ", body)
        words = len(text.split())
        assert words >= 550, (p["file"], "body words", words)
        assert "—" not in html, (p["file"], "em dash")
        low = html.lower()
        ai_words = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive",
                    "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry",
                    "realm", "paradigm", "embark", "beacon", "testament", "game-changer",
                    "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities",
                    "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely",
                    "symphony", "load-bearing", "moreover", "furthermore", "additionally",
                    "streamline", "cutting-edge", "groundbreaking"]
        found = [w for w in ai_words if w in low]
        assert not found, (p["file"], "ai words", found)
        assert "not AI." not in html, (p["file"], "blob marker")
        assert "<li>C</li>" not in html, (p["file"], "garbled list")
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("  wrote", len(html), "bytes, body words", words)
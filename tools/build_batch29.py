"""Batch 29: sink repair, flooring repair, and refrigerator repair."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page228_sink-sink-repairs.html",
    "url": "page228_sink-sink-repairs.html",
    "title": "How to Fix a Sink: Drains, P-Traps, Leaks, and Clogs",
    "desc": "Clear a slow drain, replace a P-trap, and stop a leak under the kitchen cabinet. Parts, costs, and the fixes worth doing yourself in Knoxville homes today.",
    "h1": "Fix a Clogged or Leaking Sink Before the Cabinet Floods",
    "crumb": "Sink",
    "img": "img-kitchen-sink.jpg",
    "alt": "A kitchen sink with the cabinet opened to show the drain trap underneath",
    "answer": "A sink can drain slowly, gurgle, drip, or smell, and each symptom points to a different part. Work from the strainer and the trap outward, replace worn washers and the trap itself when they are cracked, and keep water moving so the trap never dries out. A leak that only appears when the disposal runs usually means a loose drain connection, not the disposal body.",
    "body": """
<h2>Start with the symptom</h2>
<p>A sink can drain slowly, drain fine but gurgle, drip under the cabinet, smell, or leak only when the disposal runs. Each one points to a different place. A slow drain usually means a partial clog in the trap or the branch line. A gurgle means air cannot pass, often from a blocked vent or a drain that is not vented properly. Water under the cabinet points to a slip joint, a supply line, the drain connection, or the disposal. A smell is usually biofilm in the trap or a trap that has run dry.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Slow drain</td><td>Partial clog in the trap or branch</td><td>Strainer, trap, and a plunger</td></tr>
<tr><td>Gurgling after use</td><td>Air cannot escape, blocked vent</td><td>Other fixtures and the floor drain</td></tr>
<tr><td>Water under the cabinet</td><td>Slip joint, supply line, or drain fitting</td><td>Dry the area and watch where it appears</td></tr>
<tr><td>Sewer smell</td><td>Dry trap or blocked vent</td><td>Run water in every fixture</td></tr>
<tr><td>Leak only with the disposal</td><td>Loose drain connection or worn gasket</td><td>Run water and watch the joint</td></tr>
</table>

<h2>Clear a slow drain without making it worse</h2>
<p>Start with the plug and the strainer. Remove what is sitting in the basin, then work with a plunger. Fill the basin with enough water to cover the plunger cup, and plunge with short, firm strokes. If the water drops, the clog is likely in the trap or the nearby drain. If it does not move, the blockage is further down the line.</p>
<p>A handheld drain snake or a zip tool can pull hair and debris out of the trap. Put a bucket underneath, then unscrew the P-trap by hand or with pliers. Set the trap in the bucket, clean it, and check the dip tube and the wall fitting for a buildup. Reassemble with new washers if the old ones are hard or flattened. Run water and check for a leak before you close the cabinet.</p>
<p>Avoid repeated chemical drain cleaners. They can damage older plastic, leave residue in the trap, and make the next repair messier. If you have already used one, flush the line with water before you open anything, and wear gloves and eye protection.</p>

<h2>Replace the P-trap and the drain parts</h2>
<p>The P-trap is the U-shaped section that holds water and blocks sewer gas. It is also where many clogs sit. You will need a bucket, a rag, pliers, a screwdriver, and new slip washers or a new trap if the current one is cracked. Note how the parts are oriented before you remove them, especially if a dishwasher branch or a cleanout is attached.</p>
<p>Shut off the water under the sink if a supply line will move, though a trap replacement usually does not need the water off. Put the bucket below, unscrew the two slip nuts, and let the trap fall away. Clean the new trap and the fitting. Slide the washers on with the taper facing the correct way, thread the nut, and hand-tighten. Then snug it with pliers for about a quarter turn. Do not crank it down; a crushed washer leaks.</p>

<h2>Fix a leak at the drain, the disposal, or a supply line</h2>
<p>Water that appears only when the disposal runs is often a loose drain connection or a worn gasket. Tighten the bolt or the slip nut a little at a time, and check the mounting ring and the sink flange. If the leak is at the disposal body, the gasket may have hardened. A replacement gasket is cheap, but the unit has to come out of the sink.</p>
<p>A supply line leak is usually a fitting or a braided line. Close the shutoff valve, drain the line, and replace the washer or the line. If the valve itself is the source, stop and call a plumber, because a bad shutoff can turn a small repair into a flood. Use tape on threaded metal connections only, not on a compression fitting or a push-to-connect joint.</p>

<h2>Stop the smell and the gurgle</h2>
<p>A sewer smell usually means the trap is dry or the vent is blocked. Run water in every fixture, including the floor drain and the spare sink, to refill the traps. If a trap is dry because the fixture is rarely used, add water and cover it. A blocked vent lets air rush past the trap and can cause gurgling and slow drains. That is a roof or soffit problem, not a sink problem.</p>
<p>Gurgling after the disposal runs can also come from a dishwasher hose that is not looped high above the drain. The hose should rise above the disposal connection so dirty water cannot siphon back. Check the hose and the air gap if the model has one.</p>

<h2>Costs and when to call a plumber</h2>
<p>A P-trap and washers usually cost under $20 in parts. A disposal runs $80 to $250 depending on the model, and a plumber may charge a service call plus install. A snake or a professional drain cleaning often runs $100 to $300. A vent or main line problem is more involved and can run several hundred dollars or more.</p>
<p>Call a plumber if water is coming through the ceiling, if you cannot find the source after checking the trap and the supply lines, if the main drain backs up in more than one fixture, or if the shutoff valve will not close. If you smell gas near the kitchen, leave the area and call the gas utility.</p>
""",
    "before": "Shut off the water under the sink before you disconnect a supply line. Put a bucket and towels down, and open the faucet to drain the line. Wear gloves and eye protection, and do not use chemical drain cleaner right before you open the trap. Clear the cabinet first so you have room to work. Know where the main shutoff is before you start.",
    "faqs": [
        ("Why does my sink drain slowly but still drain?", "A partial clog is usually sitting in the trap or the short branch just past it. That is why water still moves, just slowly. Clear the strainer, plunge, and then pull the trap to check for hair and grease. If only one fixture is slow, the clog is local. If several drains are slow, the problem is farther downstream."),
        ("Can I fix a leaking P-trap myself?", "Most of the time, yes. A cracked trap or a hard washer is a simple swap. Shut off the supply if you are moving a line, put a bucket under the joint, and replace the washer or the trap. Hand-tighten the nut, then snug it with pliers for a quarter turn. If the nut will not close or the fitting is stripped, stop and call a plumber."),
        ("Why does my sink smell like sewer?", "A dry trap lets sewer gas into the room, and a blocked vent can do the same. Run water in every fixture, including the floor drain, and see if the smell clears. If it returns, the vent is likely blocked. That is usually a roof or soffit repair, not something you can fix with a drain cleaner."),
        ("How much does it cost to fix a sink?", "A trap and washers are often under $20 in parts. A disposal runs $80 to $250 depending on the model. Drain cleaning usually runs $100 to $300, and a vent or main line repair can run several hundred dollars or more. Get a quote that separates parts, labor, and the service call."),
    ],
    "cta_title": "Compare sink repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you compare a sink repair with a plumber visit.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Sink Faucet", "page222_sink-sink-repair.html"),
        ("How to Fix a Bathroom Sink Leak", "page17-bathroom-sink.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html"),
    ],
})

PAGES.append({
    "file": "page288_flooring-flooring-repairs.html",
    "url": "page288_flooring-flooring-repairs.html",
    "title": "How to Fix Flooring: Lifts, Gaps, and Damaged Boards",
    "desc": "Fix a squeaky or lifted board, close a gap that should not be there, and replace one damaged plank or tile. Tools, fasteners, and costs for Knoxville homes.",
    "h1": "Repair Flooring Problems Before They Spread",
    "crumb": "Flooring",
    "img": "img-wood-floor.jpg",
    "alt": "A wood floor with a few planks pulled back to show the subfloor and fasteners",
    "answer": "The repair depends on the floor. Solid hardwood can be sanded and refinished and individual boards can be replaced. Engineered wood is replaced plank by plank. Laminate is floating and clicks together, so a damaged plank is pulled and replaced. Tile is set in thin-set and grout, and a cracked tile comes out one at a time. Find the type first, then treat the cause, because a patch over a loose subfloor will fail again.",
    "body": """
<h2>Start with the floor type</h2>
<p>The repair depends on what sits on the subfloor. Solid hardwood can be sanded and refinished, and individual boards can be replaced. Engineered wood has a thin wear layer and is usually replaced plank by plank. Laminate is floating and clicks together, so a damaged plank is pulled and replaced. Tile is set in thin-set and grout, and a cracked tile is replaced one at a time. Vinyl plank is either glued or clicks, and each type follows a different path.</p>
<table>
<tr><th>Floor type</th><th>Common problem</th><th>Typical fix</th></tr>
<tr><td>Solid hardwood</td><td>Squeak, loose board, water damage</td><td>Fasten, glue, or replace the board</td></tr>
<tr><td>Engineered wood</td><td>Lift, gap, worn surface</td><td>Replace the plank or sand the top</td></tr>
<tr><td>Laminate</td><td>Chipped edge, water-swollen plank</td><td>Replace the floating plank</td></tr>
<tr><td>Tile</td><td>Cracked tile, loose grout, lippage</td><td>Replace the tile and regrout</td></tr>
<tr><td>Vinyl plank</td><td>Peel, dent, lifted seam</td><td>Glue down or replace the plank</td></tr>
</table>

<h2>Find the cause before you patch</h2>
<p>A squeak is usually friction between a board, the subfloor, or the joist. A lift or a soft spot usually means water, a loose fastener, or a subfloor that has moved. A gap that opens in winter and closes in summer is normal expansion. A gap that stays open in humid weather may mean the boards were too narrow or the acclimation was short. Do not fill a gap that is supposed to move.</p>
<p>Press on the floor in several places. A soft or springy spot means the subfloor or the joist is the problem. Tap with a knuckle or a small hammer and listen for a hollow sound. Look underneath if you have a crawlspace or a basement access, and check for pipes, a downspout discharge, or a slow leak under the house.</p>

<h2>Stop a squeak</h2>
<p>Squeaks often come from a board that moves against the subfloor. From above, you can drive a screw through the board into the joist, but you will see the head. Fill it with wood filler and sand it, or color-match the filler. From below, a bead of construction adhesive or a shim between the joist and the subfloor often quiets the noise without a visible hole.</p>
<p>Work in short runs and test as you go. If the squeak returns, the fastener was not into solid wood, or the movement is above the subfloor. A squeak in one spot may be a furniture leg or a rug edge, not the floor.</p>

<h2>Replace a damaged board or plank</h2>
<p>For a floating laminate plank, click the damaged plank out from the ends and lift it. Check the subfloor underneath, clean it, and install a new plank cut to fit. Use the same brand and lot if you can, because dye and texture vary. For solid hardwood, cut out the damaged section with a circular saw, leaving the joists intact, and fit a new board. Apply adhesive to the subfloor and the tongue, and drive finish nails or staples through the face if the floor is nailed.</p>
<p>For tile, use a grout saw to free the grout around the tile, then break the tile with a cold chisel. Work from the edges inward so the surrounding tiles do not crack. Vacuum the dust, mix thin-set, and set the new tile with the same spacing. Press it into place, check the level, and let it cure before you grout.</p>

<h2>Close gaps without trapping moisture</h2>
<p>Small gaps between planks can be normal in a dry winter. If the gap is wide and stays open, check the indoor humidity and how long the flooring had to acclimate. A gap along a doorframe or a wall is often an expansion gap that should stay open. Do not caulk it shut.</p>
<p>For a gap in the middle of a room, a wood filler or a seam cover can make it less visible, but it does not fix the movement. If the floor is bowing or the gap is growing, the subfloor or the joist may need attention. That is a better job for a flooring contractor.</p>

<h2>Costs and when to call a flooring contractor</h2>
<p>A few boards or tiles usually run $10 to $40 in materials, plus adhesive or nails. A professional replacement of a small area often runs $150 to $400, and a full refinish is a larger job that depends on square footage and finish. A subfloor repair can run from a few hundred dollars to several hundred or more.</p>
<p>Call a contractor if the floor is soft, if the squeak returns after you fasten and glue, if there is water damage or mold, or if the subfloor is not flat. If the floor sits over a radiator or a plumbing wall, look for a leak before you spend money on new boards.</p>
""",
    "before": "Let the new flooring acclimate in the room before you install it, and follow the manufacturer's gap directions at the walls. Wear eye protection and a dust mask when you cut fiber or laminate, and use a sharp blade with a fresh score line. Keep children and pets out of the work area, and clean up the dust before you close the room.",
    "faqs": [
        ("Why does my floor squeak when I walk on it?", "Most squeaks come from a board rubbing against the subfloor or a joist. Drive a screw through the board into the joist and fill the head, or work from below with adhesive or a shim. Test after each run. A squeak that returns usually means the fastener missed the framing."),
        ("Can I replace a single hardwood board myself?", "Yes, if you can cut out the damaged section without damaging the neighbors. Leave the joists intact, fit a new board, and secure it the way the surrounding boards are attached. Match the species, stain, and wear layer as closely as you can. A mismatched board may show in strong light."),
        ("Why are there gaps in my new floor?", "Gaps that open in dry weather are usually expansion gaps doing their job. Gaps that stay open in humid weather may mean the floor was too narrow or did not acclimate. Do not caulk a gap that is supposed to move. Check the humidity and the install instructions before you fill anything."),
        ("When should I replace the whole floor instead of repairing it?", "Replace when the damage is spread across many boards, when the subfloor is soft or rotten, or when the cost of repeated repairs approaches a refinish or replacement. A localized problem is usually worth fixing. Ask for a quote that includes the subfloor, the transition pieces, and the disposal."),
    ],
    "cta_title": "Compare flooring repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you compare a floor repair with a refinish or a replacement.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Flooring", "page282_flooring-flooring-repair.html"),
        ("Carpet Repair: Stains, Wrinkles, and Tears", "page262_carpet-carpet-repair.html"),
        ("Railing Repair: Fix Loose Posts and Boards", "page114_railing-railing-repair.html"),
        ("Home Safety Checklist", "page13-safety.html"),
    ],
})

PAGES.append({
    "file": "page188_refrigerator-refrigerator-repairs.html",
    "url": "page188_refrigerator-refrigerator-repairs.html",
    "title": "How to Fix a Refrigerator: Cooling, Defrost, and Ice",
    "desc": "A fridge that warms up, ices over, or stops making ice. Test the fan, sensors, and defrost parts, clean the coils, and learn which repairs need a technician.",
    "h1": "Fix a Refrigerator That Warms, Ices Over, or Stops Making Ice",
    "crumb": "Refrigerator",
    "img": "img-refrigerator.jpg",
    "alt": "A refrigerator with the rear panel removed to show the compressor and condenser coils",
    "answer": "A refrigerator is a high-voltage appliance with a sealed refrigerant system, so the first jobs are the ones you can see and clean: airflow, the coils, the door seals, and the defrost cycle. A warm box with a running compressor and a moving fan often points to airflow, a sensor, or a control problem. A warm box with a silent compressor points to power, the compressor, or the refrigerant, and that is a technician job.",
    "body": """
<h2>Start with safety and the symptom</h2>
<p>Unplug the refrigerator before you open the back panel or work near electrical parts. Do not puncture the refrigerant lines or the compressor area. If the unit is under warranty, check the terms first, because some warranties are voided by unauthorized repair. Write down what the unit is doing before you take anything apart.</p>
<p>Is the compressor running? Is the evaporator fan moving? Is the freezer cold while the fridge is warm, or is the whole box warm? Does it cool for a while and then stop? A warm fridge with a running compressor and a moving fan often points to a control, a sensor, or an airflow problem. A warm fridge with a silent compressor points to power, the compressor, or the refrigerant.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Warm fridge, cold freezer</td><td>Evaporator fan, defrost, or block</td><td>Fan movement and frost on the evaporator</td></tr>
<tr><td>Whole box warm, compressor silent</td><td>Power, compressor, or refrigerant</td><td>Breaker, plug, and compressor sounds</td></tr>
<tr><td>Ices over, poor cooling</td><td>Defrost heater, thermostat, or timer</td><td>Frost pattern and the defrost parts</td></tr>
<tr><td>No ice, water fine</td><td>Fill tube, inlet valve, or freezer temp</td><td>Water supply and ice maker arm</td></tr>
<tr><td>Water inside the fridge</td><td>Clogged defrost drain or inlet valve</td><td>Drain tube and the pan below</td></tr>
</table>

<h2>Check airflow and the coils first</h2>
<p>A blocked condenser coil makes the compressor work longer and can raise the box temperature. Pull the unit out, vacuum the coils, and check the fan blades for dust or a broken blade. Leave space around the unit so air can move, and make sure the door seals close and the vents inside are not blocked by food.</p>
<p>Listen for the evaporator fan. It should run when the compressor runs. If the fan is dead, the freezer can stay cold while the fridge warms, and frost can build up. Unplug the unit before you touch the fan or any wire. A blade that is loose or bent usually means the motor or the mount needs attention.</p>

<h2>Fix icing and defrost problems</h2>
<p>Ice on the evaporator or a block in the freezer means the defrost cycle is not working. The parts are the defrost heater, the defrost thermostat or bi-metal, the timer or control board, and the door gasket. A gasket that does not seal lets warm, moist air in, and that moisture freezes. Clean the gasket with warm soapy water, check for cracks, and test the seal with a piece of paper that should pull out with resistance.</p>
<p>If the defrost heater or the thermostat is open, replace the exact part for the model and test it with a multimeter on continuity. Do not bypass the defrost thermostat. It exists to melt the ice and protect the evaporator.</p>

<h2>Check the sensors, the fan, and the control</h2>
<p>Modern fridges use thermistors to report temperatures. A failed sensor can make the fridge run too long or too short, and the control may show an error code. The code and the test points are in the service manual for the model. Write the code down before you disconnect anything.</p>
<p>The compressor should run for a while and then cycle off. If it runs constantly, check the coils, the door seals, and the room temperature. If the compressor runs but the fridge is warm, the problem may be the condenser fan, the defrost system, or the refrigerant. A sealed-system repair is not a DIY job.</p>

<h2>Water, ice, and the inlet valve</h2>
<p>Water inside the fridge or a puddle underneath can come from a clogged defrost drain. Clear the drain tube with warm water and a syringe or a small wire, and check the drain pan below. A leaking inlet valve can drip onto the floor or into the freezer. Unplug the fridge, close the water supply, and replace the valve with the correct part.</p>
<p>If the ice maker is not making ice, check the water supply, the fill tube, and the freezer temperature. Most ice makers need the freezer at or below 10 degrees Fahrenheit to produce ice. A clogged fill tube or a stuck ice maker arm is often the simple fix.</p>

<h2>Costs and when to call a technician</h2>
<p>Cleaning the coils and replacing a drain hose are cheap, often under $50 in parts. A defrost heater or a thermistor usually runs $30 to $100. An ice maker inlet valve can run $30 to $80. A compressor or a sealed-system repair is much more expensive and can approach the value of a new unit. A service call may add a diagnostic fee.</p>
<p>Call a technician if you hear hissing or buzzing, if the compressor is hot and not running, if you see oil at the lines, or if the fridge is still warm after you have checked the coils, the fan, and the defrost system. If the unit is old and the repair is close to half the cost of a new one, compare the two before you commit.</p>
""",
    "before": "Unplug the refrigerator before you open any panel, and wait for the compressor and the capacitors to cool. Do not puncture the refrigerant lines or the compressor area. Check the warranty before you open the unit, and keep the old parts until the repair is confirmed. If you smell electrical burning or see oil at the lines, stop and call a technician.",
    "faqs": [
        ("Why is my fridge warm but the freezer cold?", "The evaporator fan, a blocked airflow path, or a defrost problem can cool the freezer but not the fridge. Check that the fan runs and that vents are not blocked by food. If the fan is silent, unplug the unit and check the fan and its mount. A failed fan or a stuck defrost cycle usually needs a part swap."),
        ("Why does my refrigerator ice over?", "Ice on the evaporator usually means the defrost cycle is not running. The heater, the defrost thermostat, the timer, or the control board can be the cause. A door gasket that does not seal also lets moist air in and freezes. Test the defrost parts with a multimeter and replace the exact one for the model."),
        ("How do I know if my refrigerator needs a technician?", "Call a technician for hissing, a hot compressor that is not running, oil at the lines, or a sealed-system problem. You can safely clean the coils, clear the drain, test the fan and sensors, and replace the defrost parts if you have the model's service information. If the repair is close to half the cost of a new unit, compare the two."),
        ("How much does it cost to fix a refrigerator?", "Coil cleaning and a drain hose are usually under $50 in parts. A defrost heater or thermistor often runs $30 to $100, and an ice maker inlet valve can run $30 to $80. A compressor or sealed-system repair can approach the value of a new unit. Get a quote that separates parts, labor, and the diagnostic charge."),
    ],
    "cta_title": "Compare refrigerator repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between a refrigerator repair and a replacement.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Refrigerator", "page194_refrigerator-refrigerator-repair-guide.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("How to Repair a Clothes Dryer", "page162_dryer-dryer-repair.html"),
        ("Home Safety Checklist", "page13-safety.html"),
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
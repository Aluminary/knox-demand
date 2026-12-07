"""Batch 30: water heater, appliances, and deck repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page61_hvac-water-heater-repair.html",
    "url": "page61_hvac-water-heater-repair.html",
    "title": "How to Fix a Water Heater: Noises, Leaks, and No Hot Water",
    "desc": "Diagnose a water heater that makes noise, leaks, or runs out of hot water. Test the thermostat, element, and anode, and learn which parts you can replace.",
    "h1": "Fix a Water Heater That Makes Noise, Leaks, or Runs Out of Hot Water",
    "crumb": "Water Heater",
    "img": "img-water-heater.jpg",
    "alt": "A water heater with the front panel removed to show the heating elements and thermostats",
    "answer": "Most water heater problems fall into three groups: no hot water, not enough hot water, and noise or leaks around the tank. A failed element or thermostat can leave one half of a two-element unit cold. Sediment makes the tank rumble and shortens the life of the element. A failing anode lets the tank rust from the inside. Start with power and the controls, then the elements, then the anode and the tank. A leak from the tank or a gas smell means stop and call a plumber or the gas utility.",
    "body": """
<h2>Start with the symptom</h2>
<p>A water heater can fail in ways that look alike but point to different parts. No hot water at all usually means power, gas, or a failed control. Hot water that runs out fast usually means sediment, a small tank, or a weak element. A rumbling or popping sound usually means sediment packed against the bottom of the tank. A leak at a fitting is a repair. A leak from the tank itself is usually the end of the unit's life.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>No hot water, electric</td><td>Tripped breaker, failed upper thermostat or element</td><td>Breaker, reset button, power to the unit</td></tr>
<tr><td>No hot water, gas</td><td>Pilot out, gas valve, or thermocouple</td><td>Pilot flame and gas supply</td></tr>
<tr><td>Hot water for a while, then cold</td><td>Lower element or sediment</td><td>Run a tap and time the recovery</td></tr>
<tr><td>Rumbling or popping</td><td>Sediment</td><td>Drain a bucket from the bottom and listen</td></tr>
<tr><td>Rusty or discolored water</td><td>Anode rod worn or tank corrosion</td><td>Anode condition and a water sample</td></tr>
<tr><td>Water under the heater</td><td>Drain valve, T&amp;P valve, fittings, or tank</td><td>Dry everything and watch where it appears</td></tr>
</table>

<h2>Shut off the power or the gas before you open anything</h2>
<p>Electric units: turn off the breaker that feeds the water heater, not just the switch on the unit. Check the breaker box for a label, and test the wires with a non-contact voltage tester before you touch them. Gas units: do not try to relight the pilot if you smell gas. Leave the area, shut off the gas at the shutoff if you know how, and call the gas utility or a licensed technician.</p>
<p>Let the tank cool before you drain it. A water heater can hold water at 120 degrees or more, and that water can scald. Put a bucket under the drain valve and run cold water into a sink for a few minutes if you need to lower the temperature. Wear gloves and eye protection. Know where the main water shutoff is before you start.</p>

<h2>Check power, the reset, and the thermostats</h2>
<p>On an electric unit, the upper thermostat controls power to the lower thermostat and both elements. If the upper part fails, the whole heater can stay cold. If the lower part fails, you may get hot water for the first few inches of the tank and then cold. Look for a tripped breaker first. Then check the reset button on the upper thermostat. A reset that keeps tripping points to a sticking element, a wiring problem, or a failing thermostat.</p>
<p>With the power off, remove the access covers and the insulation. Take a photo of the wiring before you disconnect anything. Test the thermostats and elements with a multimeter on the resistance setting. A good element usually reads close to its resistance at 240 volts. A thermostat that reads zero voltage when it should be closed is open. Compare the new part's rating with the label on the tank. Do not install a 3,800-watt element on a unit rated for 4,500 watts, and do not guess at the voltage.</p>

<h2>Replace a heating element</h2>
<p>Turn off the breaker and shut off the cold water supply to the heater. Attach a hose to the drain valve and open it. Open a hot faucet somewhere in the house to let air into the tank. Drain the tank until the water stops coming out, or until it is low enough to clear the element.</p>
<p>Disconnect the wire from the element terminals, then remove the element with an element wrench or a socket. Wrap a rag around the new element's gasket, coat the gasket with a thin smear of plumber's grease, and thread the new element in by hand. Tighten it firmly, but do not over-torque it and crack the tank flange. Connect the wires to the same terminals they came off, and secure the wire so it cannot touch the tank or the elements.</p>
<p>Fill the tank completely before you turn the power back on. A dry element can burn out in seconds. Open a hot faucet to let air escape, wait until the water runs steady, then restore power. Check for leaks at the element and the drain valve, and run a hot tap for a few minutes to clear air.</p>

<h2>Flush sediment and check the anode</h2>
<p>Sediment settles at the bottom of the tank. It traps heat against the metal, makes the heater work harder, and causes the rumbling sound. Drain the tank through the drain valve and flush it by opening the valve and letting water run through for a few minutes. If the water is very dirty, close the cold inlet, open the drain, and refill quickly to stir up the sediment, then drain again.</p>
<p>The anode rod is a sacrificial metal rod that protects the tank from corrosion. Check it through the hot water outlet or a dedicated port. If the rod is mostly consumed or the core wire is exposed, replace it. A new rod can add years to the tank's life, but it does not fix a tank that is already leaking through the wall. Use the size and thread the manufacturer specifies, and get help if the port is stuck.</p>

<h2>Fix a leak at a fitting, not the tank</h2>
<p>Dry the whole area and watch where the water appears. A leak at the drain valve often means the washer or the packing is worn. A leak at the T&amp;P valve often means the valve is faulty or the system pressure is too high. A leak at a pipe fitting usually needs a new compression fitting or a repair coupling.</p>
<p>Do not tighten a T&amp;P valve to stop a leak. That valve is a safety device, and a stuck or over-tightened valve can fail when you need it. If the T&amp;P discharge pipe is leaking or the valve weeps constantly, replace the valve or have a plumber check the expansion tank and the supply pressure. A leak from the tank shell, with rust around the seam or a wet spot that returns after you dry it, means replacement.</p>

<h2>Gas water heater checks</h2>
<p>A gas unit has a pilot flame, a thermocouple, a gas valve, and a flue. If the pilot is out, follow the manufacturer's lighting instructions exactly, and make sure the area is ventilated. If the pilot will not stay lit, the thermocouple is a common cause, but that is a repair for a technician unless you are comfortable with gas work. Check the flue for blockage and make sure the draft is clear. A clogged flue can send combustion gases into the house.</p>
<p>Do not ignore a gas smell. Leave the house, call the gas utility from outside, and do not flip switches or use a phone inside. If the heater is old, the gas valve is corroded, or you cannot see the flame clearly, stop and call a licensed plumber or gas technician.</p>

<h2>Costs and when to call a plumber</h2>
<p>A replacement heating element usually costs $15 to $40 in parts. A thermostat runs $20 to $50. An anode rod runs $30 to $80. A plumber may charge a service call plus labor, often $150 to $400 for a common repair. A new tank runs $800 to $1,500 or more installed, depending on size and efficiency.</p>
<p>Call a plumber if the tank is leaking, if you smell gas, if the T&amp;P valve is leaking, if the breaker trips again after a reset, or if you cannot find the source after checking the elements and fittings. If the unit is more than ten years old and the tank is leaking, replacement is often the better spend.</p>
""",
    "before": "Turn off the breaker or the gas supply before you open the panel, and let the tank cool. Put a bucket and towels under the heater, and wear gloves and eye protection. Do not work on a gas unit if you smell gas. Know where the main water shutoff and the breaker panel are before you start.",
    "faqs": [
        ("Why is my water heater not getting hot?", "Check the breaker and the reset button first. On an electric unit, a failed upper thermostat can stop power to the lower element, and a failed lower element leaves you with only the first few inches of hot water. On a gas unit, an out pilot or a bad thermocouple can stop the burner. If the breaker trips again after a reset, stop resetting and call a technician."),
        ("How can I tell if a heating element is bad?", "A weak element usually shows up as hot water that runs out faster than it should, or as one half of a two-element unit staying cold. Turn off the power, drain below the element, and test the element for continuity with a multimeter. An open element reads infinite resistance. Compare the new element's wattage and voltage with the label on the tank."),
        ("Can I replace a water heater element myself?", "Yes, if it is an electric unit and you are comfortable working with power off. Shut off the breaker and the cold water supply, drain the tank below the element, disconnect the wires, and swap the element with a new gasket. Fill the tank before you restore power. If you are not sure about the wiring or the drain, call a plumber."),
        ("How much does it cost to replace a water heater?", "An element and a thermostat often run $15 to $90 in parts. A plumber may charge a service call plus labor, often $150 to $400 for a common repair. A new tank runs $800 to $1,500 or more installed. Ask for a quote that separates parts, labor, and the service call."),
    ],
    "cta_title": "Compare water heater repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between a water heater repair and a replacement.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Water Heater", "page56_hvac-water-heater-repair.html"),
        ("How to Repair a Furnace", "page36_hvac-furnace-repair.html"),
        ("How to Repair an Air Conditioner", "page40_hvac-ac-repair.html"),
        ("How to Repair a Heat Pump", "page31_hvac-heat-pump-repair.html"),
    ],
})

PAGES.append({
    "file": "page134_appliances-appliance-repair.html",
    "url": "page134_appliances-appliance-repair.html",
    "title": "How to Repair Common Appliances: Washers, Dryers, and More",
    "desc": "Fix a washer that will not drain, a dryer that will not heat, or a fridge that warms up. Test the common parts, replace what fails, and know when to stop.",
    "h1": "Fix Common Appliance Problems Before You Replace the Machine",
    "crumb": "Appliances",
    "img": "img-appliance.jpg",
    "alt": "A laundry area with a washer and dryer open to show the lint filter and drain hose",
    "answer": "Most appliance repairs come down to a few switches, belts, seals, and boards. Washers fail in the drain pump, lid switch, or control board. Dryers fail in the heating element, thermal fuse, belt, or drum rollers. Refrigerators fail in the defrost system, the evaporator fan, or the door seals. Ovens fail in the bake element, the igniter, or the control. Start with power, the display, and the error code, then test the part that matches the symptom. A cheap fuse or element often beats a service call.",
    "body": """
<h2>Start with the symptom and the error code</h2>
<p>Plug the appliance back in and read the display. Many units show a code that names the failing circuit or the sensor. Write the code down and look it up in the manual or the manufacturer's site. A code that points to a sensor is usually cheaper than a code that points to the main board, but a board can still be the real problem.</p>
<table>
<tr><th>Appliance</th><th>Symptom</th><th>Likely part</th><th>First check</th></tr>
<tr><td>Washer</td><td>Will not drain or spin</td><td>Drain pump, lid switch, control board</td><td>Filter, hose, lid switch</td></tr>
<tr><td>Dryer</td><td>Will not heat</td><td>Heating element, thermal fuse, gas valve</td><td>Element and fuse with a meter</td></tr>
<tr><td>Refrigerator</td><td>Warm box, cold freezer</td><td>Evaporator fan, defrost system, door seal</td><td>Fan, frost pattern, gasket</td></tr>
<tr><td>Oven</td><td>Will not heat</td><td>Bake element, igniter, control</td><td>Element and igniter resistance</td></tr>
<tr><td>Dishwasher</td><td>Will not fill or drain</td><td>Inlet valve, drain pump, filter</td><td>Hose, filter, valve</td></tr>
</table>

<h2>Washers: drain, fill, and spin</h2>
<p>A washer that will not drain usually has a clogged filter or a blocked drain hose. Pull the filter from the front or bottom of the machine, empty it into a bucket, and rinse it. Check the drain hose for a kink or a clog, and make sure the standpipe is clear. If the pump runs but water stays, the pump may be weak or the impeller may be jammed with a sock or a pin.</p>
<p>A washer that will not spin often has a lid switch or a control problem. Press the lid down and listen for the click. If the switch is loose or broken, replace it. A machine that fills but does not agitate may have a broken drive belt or a bad motor coupling. Check the manual before you order a part, because the same model can use different belts across years.</p>

<h2>Dryers: heat, tumble, and belt</h2>
<p>A dryer that runs but does not heat is usually a failed heating element, an open thermal fuse, or a gas problem. Unplug the unit, or turn off the gas at the valve if you are comfortable doing that safely. Test the heating element for continuity. A good element reads a low resistance; an open element reads infinite. Test the thermal fuse while it is in place, but remember that a blown fuse can be a symptom of overheating, not just a failure.</p>
<p>If the dryer will not tumble, check the belt, the drum rollers, and the idler pulley. A belt that has slipped off the drum often means a broken belt or a seized idler. A dryer that overheats or stops heating needs a clean vent and a clean lint path before you replace parts. Gas dryers use an igniter and a gas valve. Do not work on the gas side unless you are qualified.</p>

<h2>Refrigerators: cooling, defrost, and ice</h2>
<p>A fridge that is warm in the box but cold in the freezer often has a failed evaporator fan or a defrost problem. A whole box that is warm usually points to power, the compressor, or the condenser coils. Check the coils behind the unit, the fan blades, and the door gasket. Clean the coils and test the fan before you call a repair tech.</p>
<p>Ice maker and water dispenser problems often come from the inlet valve, the fill tube, or the freezer temperature. A clogged fill tube or a stuck arm is a common fix. The refrigerator guide in this section covers the defrost system and the sealed system in more detail.</p>

<h2>Ovens and ranges: bake, broil, and igniters</h2>
<p>An oven that will not bake usually has a failed bake element or a control problem. Test the element for continuity with the power off. A smooth-top coil may look intact but still be open inside. A gas oven that will not light may have a failed igniter or a gas supply problem. The igniter should glow and then open the gas valve. A weak igniter can light the burner and then let the gas out.</p>
<p>Check the burner caps and the igniter electrodes for soot or food spills. A burner that lights on one turn but not another may need a new cap or a cleaner electrode. Do not work around a gas leak. If you smell gas, shut off the supply and call the utility.</p>

<h2>Dishwashers: fill, drain, and spray</h2>
<p>A dishwasher that will not fill often has a stuck float, a clogged screen, or a failed inlet valve. Check the filter and the sump, and make sure the water supply is open. A dishwasher that will not drain often has a clogged filter or a blocked drain hose. Run a cycle with a cup of vinegar in the bottom to cut grease, but do not use it as a substitute for cleaning the filter.</p>
<p>A dishwasher that leaks underneath may have a worn door gasket, a loose hose clamp, or a cracked tub. Check the hose connections and the drain pump. If the leak is at the door, replace the gasket before you replace the machine.</p>

<h2>When the repair does not pay</h2>
<p>Compare the repair quote with the cost of a new machine. A repair that costs more than half the price of a comparable new unit, or a repair that needs a board or a sealed system on an old appliance, is usually a replacement. Check the parts list for the model. If the part is no longer made, that settles it.</p>
<p>Do not put a capacitor, a gas line, or a sealed refrigerant system in the hands of a DIY repair unless you have the tools and the training. Capacitors can hold a charge after the unit is unplugged. A sealed system that leaks refrigerant needs recovery equipment and a licensed technician.</p>

<h2>Costs and when to call an appliance technician</h2>
<p>Common parts are cheap. A thermal fuse may run $10 to $25, a heating element $25 to $80, a drain pump $30 to $100, and a door gasket $15 to $40. A service call often runs $75 to $150, and a technician may add $100 to $300 in labor. A control board can run $150 to $400.</p>
<p>Call a technician if the appliance is under warranty, if you smell gas, if you see scorch marks or burning, if the repair needs a sealed system, or if the part is not available. If the unit is old and the quote is close to the cost of a new one, replace it instead.</p>
""",
    "before": "Unplug the appliance before you open a panel, and wait for the capacitors to discharge. Turn off the gas at the valve before you work on a gas dryer or range. Wear eye protection and keep the area clear. Check the warranty before you open the unit, and keep the old parts until the repair is confirmed.",
    "faqs": [
        ("Why does my washer not drain?", "Most often the drain filter or the drain hose is clogged. Clean the filter, check the hose for a kink, and make sure the standpipe is clear. If the pump runs but water stays, the pump or its impeller may be damaged. A machine that will not spin may also have a bad lid switch or control board."),
        ("How do I know if my dryer heating element is bad?", "A dryer that tumbles but stays cold is the classic sign. Unplug the unit and test the element for continuity. An open element reads infinite resistance. A blown thermal fuse can cause the same symptom, but a fuse that keeps blowing points to an overheating or vent problem that needs attention first."),
        ("Why is my refrigerator warm but the freezer cold?", "A failed evaporator fan or a blocked defrost cycle can cool the freezer but not the fridge. Check that the fan runs and that vents are not blocked by food. If the fan is silent, unplug the unit and check the fan and its mount. The refrigerator guide in this section covers the defrost parts and the sealed system."),
        ("How much does it cost to repair an appliance?", "Common parts are often $10 to $100. A service call may run $75 to $150, and labor may add $100 to $300. A control board can cost $150 to $400. If the quote is more than half the price of a new unit, or the part is no longer available, replacement is often the better choice."),
    ],
    "cta_title": "Compare appliance repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between an appliance repair and a new machine.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("How to Fix a Refrigerator", "page188_refrigerator-refrigerator-repairs.html"),
        ("How to Repair a Clothes Dryer", "page162_dryer-dryer-repair.html"),
        ("How to Fix a Dead Outlet or a Tripping Breaker", "page06-electrical.html"),
    ],
})

PAGES.append({
    "file": "page128_deck-deck-repairs.html",
    "url": "page128_deck-deck-repairs.html",
    "title": "How to Repair a Deck: Boards, Joists, and Loose Rails",
    "desc": "Fix a wobbly rail, a split board, or a soft deck board. Check the ledger and joists first, then replace the damaged wood and fasten it back together securely.",
    "h1": "Repair a Deck Before the Rot Reaches the House",
    "crumb": "Deck",
    "img": "img-wooden-deck.jpg",
    "alt": "A wooden deck with a rail being checked for looseness and a board pulled back to show the joist below",
    "answer": "Deck problems usually come from water, loose connections, or both. A rail that moves means the post or the ledger is not solid, and tightening a bolt will not fix it. A soft board means rot or moisture trapped under the deck. Fix the source, cut out the damaged wood, and fasten the new piece into solid framing. If the ledger is pulling away from the house or the posts are soft, stop and call a deck contractor.",
    "body": """
<h2>Inspect the deck from the top down</h2>
<p>Walk the deck and press on every board with the flat of your hand. A soft or springy spot means water has gotten under the surface. Probe suspicious areas with a screwdriver or an awl. Wood that gives way or crumbles is rotted. Look at the joists from below if you have a basement or crawlspace access, and check the ledger where the deck meets the house.</p>
<p>Look for the cause before you cut. Water should drain away from the house and the deck should slope down at the edges. Check the flashing at the ledger, the gap between the deck and the house, and the grading around the foundation. A deck that stays wet is a deck that will rot again no matter how many boards you replace.</p>
<table>
<tr><th>Problem</th><th>Likely source</th><th>First fix</th></tr>
<tr><td>Soft board</td><td>Rot or trapped moisture</td><td>Find the source, replace the board</td></tr>
<tr><td>Wobbly rail</td><td>Loose post or ledger connection</td><td>Rebuild the post-to-frame connection</td></tr>
<tr><td>Split board</td><td>Dried wood or fastener pull-out</td><td>Replace or splint the board</td></tr>
<tr><td>Sagging deck</td><td>Rotted joist or loose hanger</td><td>Sister the joist or replace it</td></tr>
<tr><td>Rust streaks</td><td>Fastener corrosion</td><td>Replace the fasteners and treat the wood</td></tr>
</table>

<h2>Fix a loose or wobbly rail</h2>
<p>A rail that moves at the post is a structural problem. The post may be loose in the footing, the post base may be rusted through, or the post may not be bolted to the rim joist. Check the post-to-footing connection and the post-to-frame connection. If the post base is corroded, cut the post off and rebuild the base with a new post and a proper footing, or call a contractor.</p>
<p>For a rail that is loose at the frame, use the hardware the manufacturer specifies. Lag screws through the post into the rim joist are better than deck screws. If the rail is attached only to the deck boards, it is not a real railing. Rebuild the post and the bracket, and check the rail height and the baluster spacing. A typical guard rail needs to be about 36 inches tall, and the gaps between balusters should be narrow enough to keep a child from getting a head through.</p>

<h2>Replace a damaged deck board</h2>
<p>Find the boards that hold the damaged board in place. Most deck boards run perpendicular to the joists. Cut the damaged board out with a circular saw set just below the surface, and remove the fasteners. If the board is screwed down, back the cut out slowly so you do not hit a joist or a hidden fastener.</p>
<p>Cut a new board to fit, using the same thickness and species if you can. Leave a small gap between boards for drainage, and check the manufacturer's spacing. Pre-drill near the ends to avoid splitting. Fasten the new board with screws or hidden fasteners that go into the joist, not just the deck board below. If the board sits over a joist that is soft or rotted, sister the joist or replace it before you install the new board.</p>

<h2>Fix a split or cracked board</h2>
<p>A small split in a sound board can be splinted with a straight board and screws or brackets. Cut a cleat that matches the thickness of the deck, position it over the split, and fasten it to the joist or to the board on each side. This buys time and keeps the split from opening. If the wood is soft or the split goes through the board, replace it.</p>
<p>Seal the cut ends of any repaired board with a wood preservative or a stain. End grain absorbs water quickly. Do not caulk a joint that is meant to drain. If the deck is pressure-treated, let it dry as the manufacturer directs before you stain it.</p>

<h2>Repair a joist or the ledger</h2>
<p>A joist that is soft at the middle or at the hanger needs attention. Sistering means adding a new piece of lumber alongside the damaged joist and fastening them together. Use the same depth and a length that spans the damage, and fasten through the existing joist with structural screws or bolts. If the joist is rotted at the hanger or at the ledger, the repair is more involved.</p>
<p>The ledger is the board that fastens the deck to the house. It must be flashed so water cannot get behind it. If the ledger is pulling away from the house, if there is no flashing, or if the wood is soft at the connection, stop. That is a structural repair and a common point for water damage. Call a deck contractor or a structural engineer if you are not sure.</p>

<h2>Fix stairs and railings</h2>
<p>Check the stringers, the treads, and the newel posts. A stringer that is soft or cracked should be replaced, not patched. The treads need support at the front and the back, and the rail needs a post that is attached to the stringer or the framing, not just the tread.</p>
<p>Test the stair rail by pulling on it firmly. It should not move more than a little. Replace loose hardware with the correct size, and check the balusters for gaps. If the stairs are uneven or the stringers are visibly rotted, have a contractor inspect the work.</p>

<h2>Stain, seal, and maintain the deck</h2>
<p>Clean the deck with a brush and a mild cleaner, then let it dry completely. Apply a stain or sealer that is made for the wood type and the weather. A water-based stain is easier to clean up, and an oil-based stain may last longer on bare wood. Follow the manufacturer's coverage and dry times.</p>
<p>Inspect the deck once or twice a year. Look for loose fasteners, soft wood, and cracked boards. Replace missing fasteners, tighten the rail, and touch up worn areas. Keep plants and furniture from trapping moisture against the wood, and check the ground for standing water after rain.</p>

<h2>Costs and when to call a deck contractor</h2>
<p>A replacement deck board may cost $2 to $10 in material, plus fasteners. A joist sister often runs $100 to $300 in labor. A rail repair runs $200 to $600 depending on the posts and the hardware. A full deck replacement runs $3,000 to $10,000 or more, depending on size, material, and access.</p>
<p>Call a contractor if the ledger is loose or rotted, if the posts are soft at the base, if the deck is sagging, if you see structural cracks, or if the repair requires permits or engineering. If the deck is attached to the house and the connection is the problem, do not wait for the deck to fall.</p>
""",
    "before": "Check the weather and have a helper for anything above head height. Wear eye protection and a dust mask when you cut or sand pressure-treated wood. Keep children and pets out of the work area. Do not work alone on a ladder or on a ladder that is not secured.",
    "faqs": [
        ("How do I know if my deck is safe to use?", "Look for soft or spongy boards, a rail that moves when you push it, a sagging deck, or rusted and missing fasteners. Check the ledger where the deck meets the house. If you find any of these, keep people off the deck until a contractor inspects it. A deck that is pulling away from the house is an emergency."),
        ("Can I replace a single deck board myself?", "Yes, if the board is loose or cracked but the joist below is sound. Cut the board out, measure the opening, and fit a new board of the same thickness and species. Leave the drainage gap, pre-drill the ends, and fasten into the joist. If the joist is soft, sister it or replace it first."),
        ("Why is my deck rail loose?", "The rail is usually loose at the post or at the ledger, not at the balusters. Check the post-to-footing and post-to-frame connections. Deck screws in the deck boards will not hold a railing. Rebuild the post and bracket with the correct lag screws or structural hardware, and have a contractor look if the post base is rotted."),
        ("How much does it cost to repair a deck?", "A single board runs $2 to $10 in material. A joist sister often runs $100 to $300 in labor. A rail repair runs $200 to $600. A full replacement runs $3,000 to $10,000 or more. Get a quote that separates materials, labor, and any structural work."),
    ],
    "cta_title": "Compare deck repair options",
    "cta_text": "Browse more home repair guides, or use these checks when you decide between a deck repair and a replacement.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Deck", "page122_deck-deck-repair.html"),
        ("Deck Repair Tips: 10 Mistakes to Avoid", "page126_deck-deck-repair-tips.html"),
        ("Deck Repair Guide: Inspect, Plan, Fix It", "page134_deck-deck-repair-guide.html"),
        ("How Much Does Deck Repair Cost in 2026?", "page136_deck-deck-repair-cost.html"),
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
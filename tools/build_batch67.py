"""Batch 67: finish the thermostat, dryer, and chimney pages.

Each page is expanded from its own notes with the standard article template:
one image, four FAQs, a 14-row cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page35_hvac-thermostat-installation.html",
    "url": "page35_hvac-thermostat-installation.html",
    "title": "How to Install a Thermostat: A Knoxville Homeowner Guide",
    "desc": "Turn off power, match the old thermostat wires, and install a new thermostat safely at home. Costs, C-wire needs, and when to call a pro in Knoxville.",
    "h1": "How to Install a Thermostat",
    "crumb": "Thermostat Installation",
    "img": "img-thermostat.jpg",
    "alt": "A wall thermostat with its cover removed so the wiring terminals are exposed",
    "answer": "Most thermostat swaps are DIY jobs if you turn off power at the breaker, match the wires by label rather than by color, and choose a thermostat that works with your system. Smart models may need a C-wire, a power adapter, or a professional setup. If the wiring is unfamiliar or the equipment is old, stop and call a technician.",
    "body": """
<h2>Start with the plan, not the box</h2>
<p>A thermostat controls heat, cool, and fan. It is not the heater or the air conditioner, so replacing it will not fix a compressor, a failed burner, or a blocked duct. The job is to match the new thermostat to the wires and the equipment already in the walls. Before you buy anything, decide what you want: a basic thermostat with a few buttons, a programmable model with a schedule, or a smart thermostat that you control from a phone. Each choice changes the wiring, the power requirements, and the setup time.</p>
<ul>
<li><strong>Basic or programmable.</strong> Works with most older systems. Usually needs no common wire, but you lose app control and remote sensing.</li>
<li><strong>Smart.</strong> Often needs a C-wire for constant power. Some models can share the wire with a transformer, and some need an adapter. Check the compatibility list for your furnace, air conditioner, and heat pump before you order.</li>
<li><strong>Heat pump or dual fuel.</strong> These systems may use an O or B terminal for reversing valve control and may have aux heat stages. A standard thermostat that assumes a straight cool and heat system can run the wrong mode.</li>
<li><strong>High voltage or low voltage.</strong> Most home thermostats are low voltage, 24 volts. A line-voltage thermostat, common in baseboard and some older heaters, is a different job with different safety rules.</li>
</ul>

<h2>Safety first, because you are opening a wired wall</h2>
<p>Turn off the HVAC system at the thermostat, then turn off the breaker that feeds the air handler or furnace. If you are not sure which breaker it is, turn off the main HVAC disconnect and test at the thermostat. A thermostat screen can stay lit for a while after the breaker is off, and the transformer can still feed a small amount of power. Test the wires with a non-contact tester and then a multimeter if you have one.</p>
<p>Photograph the old thermostat before you remove it. Shoot the whole face, then a close-up of the wire labels and the terminal block. Tape a small piece of paper to each wire and label it with the terminal letter it came from. Do not rely on wire colors. Blue, white, and red can mean different things on different equipment, and a manufacturer may use a color that means something else in another system.</p>
<p>Keep the wires from touching each other or from falling into the wall. Wrap the ends around a screwdriver handle or a scrap of board. If a wire is nicked or the insulation is cracked, replace the wire or call a technician. Do not work on a system with a gas leak, a burning smell, or a cracked heat exchanger. Those are repair jobs, not thermostat swaps.</p>

<h2>Remove the old thermostat carefully</h2>
<p>Pop off the faceplate. Some hold with a tab, some with a screw, and some just lift off. If the face is stuck, wiggle it gently rather than pulling hard. Underneath, you will see a base plate with terminals and usually a small amount of wire in a backplate. Note how many wires are present and where they go.</p>
<p>Disconnect the wires one at a time and keep each one with its label. If a wire is attached with a screw, loosen the screw and lift the wire out. If it is a push-on connector, release the tab. Do not pull on the wire by the conductor; pull by the connector. If a wire is stubborn because it is buried in insulation, cut it back only if you have enough length to reconnect it later, and tape the end.</p>
<p>Remove the old base plate and check the wall opening. If the new thermostat has a different backplate, you may need to patch a small hole or use the mounting plate that came with the unit. Keep the old plate if the new one does not cover the opening. Do not bury loose wires behind the wall.</p>

<h2>Wire the new thermostat by terminal label</h2>
<p>Match the letter on the old terminal to the letter on the new thermostat. The common labels are R for power, W for heat, Y for cool, G for fan, C for common, and O or B for a heat pump reversing valve. Some thermostats use A for heat, B for cool, or X for aux heat. Follow the wiring diagram that comes with the new unit.</p>
<ul>
<li><strong>R or Rc or Rh.</strong> Power from the heating or cooling side. A system with both may have two separate wires. Do not connect Rc to Rh unless the thermostat says they can be jumpered.</li>
<li><strong>W.</strong> Heat call. Connect it to the heat terminal on the new thermostat and to the heat relay or control on the equipment.</li>
<li><strong>Y.</strong> Cool call. Same idea for the cooling circuit.</li>
<li><strong>G.</strong> Fan call. Use it for fan only if you want the blower to run on a thermostat signal.</li>
<li><strong>C.</strong> Common wire. It gives the thermostat a steady return path. A smart thermostat often needs it. If your system does not have a spare wire, use the manufacturer's adapter or add a C-wire with a technician.</li>
<li><strong>O or B.</strong> Reversing valve for a heat pump. The letter depends on the brand. Connect it only if the new thermostat is configured for a heat pump and the old wire was labeled for that function.</li>
</ul>
<p>Keep the wires straight and push them into the terminals firmly. A wire that is not fully seated can make the thermostat read wrong temperatures or drop out. Tighten the screw until the wire is snug, not crushed. If a terminal is loose, the screw may be stripped; stop and use the correct screw or a small piece of shim.</p>

<h2>Mount, configure, and test</h2>
<p>Level the base plate before you attach the thermostat. A thermostat that sits crooked may still work, but the sensor can read differently if it is not level or if it is next to a draft, a sunny window, or a supply register. Follow the manual for the mounting height and the location. Avoid hallways, kitchen counters, and above the furnace.</p>
<p>Attach the thermostat, restore power, and let it start up. Many smart models run a commissioning step that checks for a C-wire, a heat pump configuration, and a load calculation. Follow the prompts. If the thermostat reports no power, check the breaker and the wire connections before you blame the thermostat.</p>
<p>Test each mode. Set it to heat and wait for the warm air. Set it to cool and wait for the cold air. Set it to fan only and confirm the blower runs. If you have a heat pump, test the aux heat and the reversing operation if the manual allows it. Check that the fan runs at the speed you expect and that the system does not short cycle.</p>
<p>Configure the schedule or the app after it works on the wall. Set a realistic wake, away, and sleep schedule, and confirm the time and the daylight saving setting. If the thermostat has a filter reminder or a humidity control, set the values that match your home. Write down the model number and the wiring setup in case you need service later.</p>

<h2>Common problems and what they mean</h2>
<p><strong>No power or a blank screen.</strong> Check the breaker, the wire at the C terminal, and the transformer. A thermostat that is loose on its wire can look dead.</p>
<p><strong>Heats but does not cool.</strong> Check the Y wire, the cooling circuit, and the thermostat's mode. A system with a heat pump and a reversing valve needs the right configuration.</p>
<p><strong>Cools but does not heat.</strong> Check the W wire, the heat circuit, and the aux heat settings. A heat pump may need the reversing valve set correctly.</p>
<p><strong>Runs the fan all the time.</strong> Check the G wire and the fan setting. A thermostat set to fan on will run the blower continuously.</p>
<p><strong>Reads the wrong temperature.</strong> Move it away from a register, a window, or a heat source, and level it. If it still reads wrong, the sensor may be bad or the location is the problem.</p>
<p><strong>Short cycles.</strong> Check the filter, the register, and the thermostat location. A thermostat that is too close to the equipment will think the house is already at set point.</p>

<h2>What it costs to install a thermostat</h2>
<p>Prices are for a typical Knoxville job. The part is often the largest cost on a smart thermostat, while the labor is usually a few hours if the wiring is simple. A C-wire install or a new run of wire can add to the price.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and wiring check</td><td>$100 to $250</td><td>Whether the visit includes the install</td></tr>
<tr><td>Basic thermostat replacement</td><td>$100 to $300</td><td>Part, wiring, and mounting</td></tr>
<tr><td>Programmable thermostat replacement</td><td>$150 to $450</td><td>Program features and setup time</td></tr>
<tr><td>Smart thermostat replacement</td><td>$200 to $600</td><td>Model, app setup, and programming</td></tr>
<tr><td>Install a C-wire</td><td>$150 to $500</td><td>Distance, wall access, and whether a new run is needed</td></tr>
<tr><td>Install a power adapter</td><td>$150 to $450</td><td>Model and compatibility</td></tr>
<tr><td>Replace a thermostat with a heat pump setup</td><td>$250 to $800</td><td>System type and reversing valve wiring</td></tr>
<tr><td>Repair a damaged wire or terminal</td><td>$150 to $500</td><td>Access and whether the wire must be replaced</td></tr>
<tr><td>Replace a thermostat base plate or wall patch</td><td>$100 to $350</td><td>Wall material and opening size</td></tr>
<tr><td>Add a second thermostat for zoning</td><td>$300 to $900</td><td>Zone valves, wiring, and controls</td></tr>
<tr><td>Calibrate or reset a thermostat</td><td>$100 to $300</td><td>Whether the unit supports it</td></tr>
<tr><td>Replace a thermostat after a water leak</td><td>$200 to $600</td><td>Damage and drying time before repair</td></tr>
<tr><td>Install a smart thermostat with an app and schedule</td><td>$250 to $700</td><td>Model, setup, and any wiring work</td></tr>
<tr><td>Full HVAC service call with thermostat replacement</td><td>$300 to $1,000</td><td>Diagnosis, parts, and access</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The wiring is unfamiliar, the labels do not match, or you cannot identify the heat pump terminals.</li>
<li>The system has no C-wire and you are not prepared to add one or use an adapter.</li>
<li>The breaker will not stay on, the wires are nicked, or you smell burning.</li>
<li>The thermostat works on the wall but the system does not heat or cool.</li>
<li>You have a high-voltage thermostat, a line-voltage system, or a utility-owned meter.</li>
<li>A smart thermostat needs a load calculation, a zoning change, or a compatibility upgrade.</li>
</ul>
<p>A technician can test the transformer, the control board, and the equipment wiring, and can configure a smart thermostat that matches your system. That is worth the call when the wiring is old or the equipment is mixed, because a small mistake can leave a system running in the wrong mode.</p>
""",
    "faqs": [
        ("Can I install a thermostat myself?",
         "Often yes if the power is off and the wires match the new labels. If the system has no C-wire for a smart thermostat, or the wiring is old and unclear, a technician can do the work quickly and safely."),
        ("Why is my new thermostat not working?",
         "Check the breaker, the wire at each terminal, and the mode. A loose wire or a missing C-wire is common. If the screen is blank, confirm the thermostat is receiving power before you replace it."),
        ("Do I need a C-wire for a smart thermostat?",
         "Many smart thermostats do, because they need steady power for the display and the radio. Some can work with an adapter or by sharing the existing wire, but check the compatibility list for your equipment."),
        ("How do I know whether the thermostat or the system is the problem?",
         "Set the fan to on. If the blower runs, the thermostat and its wiring are probably getting power. If the blower does not run, the problem may be the breaker, the transformer, or the equipment control."),
    ],
    "before": "Turn off the HVAC breaker and test the wires before you touch them. Photograph the old wiring, label each wire by its terminal, and keep the ends from touching. Do not work on a gas smell, a burning smell, or a cracked heat exchanger, and do not guess at a heat pump reversing valve.",
    "cta_title": "Get a thermostat install quote before you buy",
    "cta_text": "Describe the thermostat model, the number of wires, and whether the system is a heat pump. A quick wiring check tells you whether the job is a simple swap or needs a C-wire.",
    "related": [
        ("HVAC System Basics: What a Homeowner Should Know", "page09-hvac-system.html"),
        ("How to Repair a Heat Pump", "page31_hvac-heat-pump-repair.html"),
        ("How to Repair a Furnace", "page36_hvac-furnace-repair.html"),
        ("How to Repair a Boiler", "page27_hvac-boiler-repair.html"),
        ("How to Repair an Air Conditioner", "page40_hvac-ac-repair.html"),
    ],
})

PAGES.append({
    "file": "page162_dryer-dryer-repair.html",
    "url": "page162_dryer-dryer-repair.html",
    "title": "How to Repair a Clothes Dryer: No Heat and Poor Drying",
    "desc": "Most dryer no-heat and poor-drying problems are airflow, power, or a failed thermal fuse. Check the vent, test the parts, and know when to stop. Costs included.",
    "h1": "How to Repair a Clothes Dryer",
    "crumb": "Dryer Repair",
    "img": "img-clothes-dryer.jpg",
    "alt": "A clothes dryer with the front panel removed and the drum and belt visible",
    "answer": "Most dryer problems start with lint, a blocked vent, or power. A dryer that runs but will not heat often has a thermal fuse, a heating element, or a gas igniter problem. Clean the airflow first, test the simple parts, and stop before gas lines or sealed refrigerant-style components.",
    "body": """
<h2>Start with the symptom</h2>
<p>A dryer that will not heat, one that tumbles but does not dry, one that will not start, and one that stops mid-cycle are different problems. Note what the dryer does, how long it takes, and whether the vent outside is moving air. Write down the error code if the control panel shows one. That information points to the part you need and keeps you from swapping parts at random.</p>
<ul>
<li><strong>No heat.</strong> Power, a tripped breaker or unplugged cord, a thermal fuse, a heating element, a gas igniter, or a gas supply problem.</li>
<li><strong>Tumbles but does not dry.</strong> A lint filter, a vent hose, an outside vent, a blower, or a clogged duct is the usual cause.</li>
<li><strong>Will not start or will not tumble.</strong> Door switch, start switch, thermal fuse, belt, motor, or a control board.</li>
<li><strong>Overheats or shuts off.</strong> A blocked vent, a failing thermostat, a limiter, or a motor that is overheating.</li>
<li><strong>Noise or a tripped breaker.</strong> A drum support, a belt, a motor, or a wiring problem. A tripping breaker is a stop-and-call signal.</li>
</ul>

<h2>Safety and the lint fire risk</h2>
<p>Unplug the dryer or turn off the breaker before you open it. A dryer can have 120 or 240 volts, and the motor and element can still hold charge in some circuits. If you smell burning or the outside of the dryer is hot, stop using it and unplug it. Do not bypass a thermal fuse or a limiter to make a dryer heat again. Those parts exist to stop a fire, and a dryer that overheats can ignite lint.</p>
<p>Clean the lint filter before every load. Pull it out and remove the lint by hand, then wash the filter if the manual says it is washable and let it dry completely. A clogged filter reduces airflow, makes the dryer work longer, and raises the heat inside the cabinet. Check the vent hose while the dryer is not running. A crushed, kinked, or disconnected hose can cause the same problem as a full filter.</p>
<p>For a gas dryer, do not test the igniter, open the gas valve, or disconnect a gas line. Gas work needs a licensed technician and the right tools. If you smell gas, leave the area and call the gas utility or the fire department. Do not use a phone or a light switch near the appliance.</p>

<h2>Clear the airflow first</h2>
<p>Most poor-drying calls are airflow problems. Pull the dryer out, unplug it, and check the vent hose from the back of the dryer to the wall or outside. Look for lint buildup inside the hose and at the outside hood. Replace a crushed or torn hose with a rigid metal duct if the run allows it. Do not use a plastic accordion hose as a permanent vent.</p>
<p>Check the outside vent hood. A bird nest, a stuck flap, or a blocked screen can choke the airflow. Remove lint from the hood and make sure the flap opens and closes freely. If the dryer runs and the vent does not move air, the problem is not the heating element. Fix the vent first, then test the dryer.</p>
<p>Run a load with the filter clean and the vent open, and measure the time. A dryer that was taking 90 minutes and now takes 45 is a good sign that airflow improved. If the clothes are still damp, the next checks are the heating parts on an electric dryer or the igniter on a gas dryer.</p>

<h2>Electric dryer checks</h2>
<p>Confirm the breaker is a double-pole breaker that is fully on, and that the cord is plugged into the correct outlet. A dryer that will not heat on a 240-volt circuit may have one leg of the breaker tripped, which can leave the drum running with no heat. Test the outlet with a multimeter if you are comfortable doing so. Do not work with the cover off and the power on.</p>
<p>The thermal fuse is a small, one-time fuse in the air path. It blows when the dryer overheats, often because the vent is blocked. If it is blown, replace it with the exact part and fix the airflow before you run the dryer again. A new thermal fuse on a dryer with a blocked vent will blow again.</p>
<p>The heating element is the coil that makes heat. A bad element often shows no continuity with a multimeter, or the dryer simply runs without heat. Turn off the breaker, unplug the dryer, and follow the manual to reach the element. Test it with the power off and the element disconnected. Replace it with the same wattage and the same part number.</p>
<p>The cycling thermostat and the high-limit thermostat control heat. A failed thermostat can make the dryer run hot, run cold, or shut off. The motor and the belt control tumbling. A stretched or broken belt can stop the drum while the motor still hums. The door switch can stop a cycle when the door is open or when the switch is worn. Test the simple switches and the belt before you buy a control board.</p>

<h2>Gas dryer checks</h2>
<p>A gas dryer has a burner, an igniter, a gas valve, and a vent system. The igniter glows and then the gas valve opens. If the igniter is weak, the burner may not light, and the dryer will time out. Do not keep resetting it. A gas problem is a technician job, and a dryer that does not light should not be used until the cause is found.</p>
<p>Check the vent and the motor first, because those are the same airflow issues as an electric dryer. If the airflow is clear and the burner will not light, the igniter, the gas valve, or the gas supply is the likely area. A technician can test the igniter current and the valve with the right meters. Do not test for gas with a match or a lighter.</p>

<h2>A check order that saves a visit</h2>
<ol>
<li>Clean the lint filter and check the vent hose and outside hood.</li>
<li>Confirm the breaker is on and the dryer is plugged in.</li>
<li>Run a load with the door closed and listen for the motor and the drum.</li>
<li>Check the error code and the door switch.</li>
<li>If it runs but does not heat, test the thermal fuse and the heating element on an electric dryer.</li>
<li>If it is a gas dryer, stop at the igniter and call a technician.</li>
<li>Replace only the part that tests bad, and fix the airflow that caused the heat problem.</li>
</ol>

<h2>What it costs to repair a dryer</h2>
<p>Prices are for a typical Knoxville repair. A vent cleaning is cheap, while a motor, control board, or gas component can be expensive. The diagnostic fee may be applied to the repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Clean the vent and duct</td><td>$100 to $300</td><td>Run length, access, and how clogged it is</td></tr>
<tr><td>Replace the lint filter or filter housing</td><td>$20 to $100</td><td>Model and whether it is washable</td></tr>
<tr><td>Replace the thermal fuse</td><td>$150 to $400</td><td>Access and whether the vent is fixed</td></tr>
<tr><td>Replace the heating element</td><td>$150 to $450</td><td>Model and access to the element</td></tr>
<tr><td>Replace the cycling thermostat or limiter</td><td>$200 to $500</td><td>Model and whether both are bad</td></tr>
<tr><td>Replace the belt</td><td>$150 to $400</td><td>Access and whether drum supports are worn</td></tr>
<tr><td>Replace the drum support or roller</td><td>$200 to $500</td><td>Axle condition and wear</td></tr>
<tr><td>Replace the motor</td><td>$300 to $800</td><td>Type, belt condition, and access</td></tr>
<tr><td>Replace the door switch or latch</td><td>$150 to $400</td><td>Model and whether the panel comes off easily</td></tr>
<tr><td>Replace the control board</td><td>$400 to $900</td><td>Model, availability, and programming</td></tr>
<tr><td>Replace the gas igniter</td><td>$250 to $700</td><td>Gas access and safety testing</td></tr>
<tr><td>Repair or replace a gas valve</td><td>$400 to $1,200</td><td>Part and whether a licensed tech is required</td></tr>
<tr><td>Replace the dryer with a new unit</td><td>$600 to $1,800</td><td>Size, features, venting, and delivery</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The dryer is gas, or the problem is in the gas line, gas valve, or burner.</li>
<li>The breaker trips, the dryer smells burning, or the outside of the cabinet gets hot.</li>
<li>The thermal fuse blows again after you replace it and clear the vent.</li>
<li>The drum will not turn, the belt is broken, or the motor does not run.</li>
<li>The control board needs programming or the part is model-specific.</li>
<li>The repair costs more than half the price of a new dryer.</li>
</ul>
<p>A technician can test the element, the thermal fuse, the motor, and the gas components with the right tools. That is worth the call when the dryer is your main way to clean clothes, especially in winter, and when the repair is small compared with a new unit.</p>
""",
    "faqs": [
        ("Why is my dryer not heating?",
         "Check the breaker, the cord, and the vent first. An electric dryer often has a blown thermal fuse or a failed heating element. A gas dryer may have an igniter or gas supply problem, which is a technician job."),
        ("How do I fix poor drying?",
         "Clean the lint filter and the vent path. A blocked vent is the most common cause. If the clothes are still damp with clear airflow, test the heating parts or the igniter."),
        ("Can I replace the thermal fuse myself?",
         "Often yes on an electric dryer if you can reach it and match the part. Unplug the dryer, fix the airflow first, and install the exact replacement. A thermal fuse is a safety part, not a bypass."),
        ("When should a dryer be replaced instead of repaired?",
         "Replace it when the repair costs more than half of a new unit, the drum or motor is failing, the control board is unavailable, or the dryer is old and the energy savings are large."),
    ],
    "before": "Unplug the dryer or turn off the breaker before you open it. Clean the lint filter and check the vent path first. Do not bypass a thermal fuse or a limiter, and do not test gas components or disconnect a gas line. Stop if the breaker trips or you smell burning.",
    "cta_title": "Get a dryer repair quote before you replace the machine",
    "cta_text": "Describe the symptom, the error code, and whether the dryer is electric or gas. A clear test tells you whether the vent, a fuse, or a heating part is the real problem.",
    "related": [
        ("Dryer Tips: 10 Things Homeowners Get Wrong", "page166_dryer-dryer-repair-tips.html"),
        ("Dryer Checklist: What to Inspect Before You Start", "page170_dryer-dryer-repair-checklist.html"),
        ("Complete Guide to Dryer for Homeowners", "page174_dryer-dryer-repair-guide.html"),
        ("How Much Does Dryer Repair Cost in 2026? (Real Ranges)", "page176_dryer-dryer-repair-cost.html"),
        ("Dryer Services: What to Expect and How to Choose", "page178_dryer-dryer-repair-services.html"),
    ],
})

PAGES.append({
    "file": "page302_chimney-chimney-repair.html",
    "url": "page302_chimney-chimney-repair.html",
    "title": "How to Repair a Chimney: Draft, Creosote, and Liner Work",
    "desc": "Smoke in the room, weak draft, or a cracked liner points to a specific chimney problem. Sweep, inspect, and repair with safety limits and costs before you burn.",
    "h1": "How to Repair a Chimney",
    "crumb": "Chimney Repair",
    "img": "img-chimney.jpg",
    "alt": "A masonry chimney with a metal cap and a clean flue opening",
    "answer": "Chimney problems usually come down to draft, blockage, creosote, or damage to the cap, crown, or liner. Cleaning and an inspection are the first steps. Structural work, a cracked liner, and heavy creosote need a certified sweep or a mason, and a blocked flue should not be burned through.",
    "body": """
<h2>Start with the symptom</h2>
<p>A chimney that smokes into the room, a weak draft, animal noise, water inside the firebox, or a cracked cap can have different causes. The smoke path and the flue are the first things to check. A chimney that worked last winter and does not work this winter often has a blockage, a cap problem, or a creosote buildup that has changed the flow.</p>
<ul>
<li><strong>Smoke into the room.</strong> A blocked flue, a closed damper, a bad cap, or a draft problem.</li>
<li><strong>Weak draft.</strong> Creosote, a downdraft, a restriction, or a fireplace that is too cold.</li>
<li><strong>Animal noise or debris.</strong> A nest, a leaf, or an animal in the flue.</li>
<li><strong>Water inside or stains on the ceiling.</strong> A leaking cap, crown, flashing, or masonry.</li>
<li><strong>Cracked or missing liner.</strong> A heat or gas path that is not safe to burn.</li>
<li><strong>Spalling bricks or a crumbling crown.</strong> Structural damage that needs a pro.</li>
</ul>

<h2>Safety and the burn test</h2>
<p>Do not burn a fire in a chimney that is blocked, cracked, or has a damaged liner. Smoke and carbon monoxide can enter the room, and a flue that is not drawing can spill combustion gases. If you smell smoke when the fireplace is off, or the room feels stuffy after a fire, stop using it and get it inspected.</p>
<p>Creosote is flammable. A glazed, heavy buildup can ignite in a chimney fire, which shows up as a roaring sound, intense heat in the chimney, and smoke that does not go up the flue. If you suspect a chimney fire, get everyone out and call the fire department. Do not try to put it out with a garden hose.</p>
<p>Look at the chimney from the ground only if it is safe. Do not climb a ladder near power lines, and do not reach into the flue from the roof. A inspection from the roof or from the firebox with a camera is a technician job. If you see a crack, a falling brick, or a missing cap, keep the fireplace unused until it is repaired.</p>

<h2>Inspect the parts that fail</h2>
<p>The cap and rain cover keep water and animals out. A cap that is bent, loose, or missing can let debris in and can change the draft. The crown is the concrete top of the chimney. Cracks or a crumbling crown let water in, and freeze-thaw cycles make it worse. Flashing where the chimney meets the roof is a common leak point.</p>
<p>The liner protects the masonry and the house from heat and gases. A cracked or missing liner is a serious problem. The damper closes the flue when the fireplace is not in use, and a stuck or missing damper can hurt draft. The firebox and the hearth should be free of debris and cracks. The masonry should be solid, with no loose bricks, spalling, or white staining that suggests water.</p>
<p>A professional inspection can use a camera and a smoke test. A camera shows the liner and the flue walls. A smoke test shows whether the smoke goes up the chimney or into the room. Those tests are worth it before you buy a cap, a crown, or a new liner, because the fix depends on what is actually wrong.</p>

<h2>Cleaning and creosote</h2>
<p>A chimney sweep removes soot and creosote with brushes, rods, and a vacuum. Light soot is usually a routine cleaning. Glazed creosote is harder and may need a different brush or a pro. The National Fire Protection Association suggests a inspection at least once a year for a fireplace that is used, and more often if you burn soft wood slowly or have a condensation problem.</p>
<p>Do not use a wire brush on a stainless steel liner unless the manufacturer says it is safe. Too much abrasion can thin the liner. Do not use a chemical creosote remover as a substitute for a cleaning. If the flue is full of a nest or an animal, remove the wildlife safely and keep it out with a cap.</p>
<p>After a cleaning, check the draft with a smoke test or a flame test. A small piece of paper held near the firebox opening should be pulled up the flue. If it flutters and falls, the draft is weak. If the paper is pulled up strongly, the flue is moving air. A weak draft can be a cap, a damper, a downdraft, or a sizing problem, and it needs the right diagnosis before you rebuild anything.</p>

<h2>Draft problems and fixes</h2>
<p>A downdraft happens when air flows down the flue instead of up. It can be caused by wind, a nearby chimney or tree, a cap that blocks the flow, or a flue that is too short. A working cap with an proper draft hood or a top-sealing design can help, but the fix depends on the cause. A chimney that is too short for the surrounding buildings may need a extension, which is a pro job.</p>
<p>A closed or sticky damper is a simple fix if the parts are accessible. A damper that is rusted solid may need replacement. A fireplace that is cold can also smoke until the flue warms up; a few fires may clear the glass, but the draft problem still needs attention.</p>
<p>If the fireplace is not used, close the damper and keep the flue sealed with a chimney plug or a cover. That keeps air, animals, and water out. If it is used, do not seal the flue. Match the repair to the usage.</p>

<h2>Liner, crown, and masonry work</h2>
<p>A cracked liner should be replaced or professionally relined. A stainless steel liner or a cast-in-place liner is a major job that involves the firebox, the hearth, and sometimes the roof. Do not fill a crack with mortar and call it fixed. Heat and gases can still get through.</p>
<p>Crown repairs may involve patching small cracks or replacing a section. A failing crown often needs a full replacement, and that work requires scaffolding and the right concrete mix. Masonry repointing removes old mortar and packs new mortar into the joints. It is not the same as painting over spalling brick.</p>
<p>If the chimney is shared with a neighbor, or if it runs through a party wall, coordinate with the other owner. Structural work on a shared chimney can be a legal and cost-sharing issue. Get the scope in writing before work starts.</p>

<h2>What it costs to repair a chimney</h2>
<p>Prices are for a typical Knoxville job. Sweeping is the least expensive step, while a liner or a crown replacement is a major repair. Access, height, and the number of flues move the price more than the materials alone.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Chimney inspection and camera</td><td>$150 to $400</td><td>Access and whether it includes a sweep</td></tr>
<tr><td>Chimney sweep and clean</td><td>$150 to $450</td><td>Height, creosote level, and access</td></tr>
<tr><td>Replace the cap or rain cover</td><td>$100 to $400</td><td>Style, material, and whether the flue is changed</td></tr>
<tr><td>Repair or replace the damper</td><td>$200 to $700</td><td>Type and access from the firebox</td></tr>
<tr><td>Crown patch or crack repair</td><td>$300 to $1,200</td><td>Size of the crack and the surface</td></tr>
<tr><td>Full crown replacement</td><td>$1,500 to $5,000</td><td>Chimney size, height, and access</td></tr>
<tr><td>Repoint masonry and repatch brick</td><td>$1,000 to $5,000</td><td>Number of joints and whether brick is replaced</td></tr>
<tr><td>Replace a flue tile</td><td>$500 to $1,500</td><td>Number of tiles and access</td></tr>
<tr><td>Install a stainless steel liner</td><td>$2,500 to $7,000</td><td>Diameter, length, and whether the firebox is modified</td></tr>
<tr><td>Cast-in-place reline</td><td>$5,000 to $12,000</td><td>Chimney size and whether the firebox is opened</td></tr>
<tr><td>Fix a leaking cap or flashing</td><td>$400 to $1,500</td><td>Roof access and whether the roof is replaced</td></tr>
<tr><td>Animal removal and exclusion</td><td>$200 to $800</td><td>Type of animal and whether the cap is replaced</td></tr>
<tr><td>Chimney fire cleanup and inspection</td><td>$500 to $2,500</td><td>Damage and whether the liner is tested</td></tr>
<tr><td>New fireplace or insert installation</td><td>$3,000 to $10,000</td><td>Type, venting, and structural work</td></tr>
</table>

<h2>When to call a professional</h2>
<ul>
<li>The flue is blocked, the liner is cracked, or you smell smoke when the fireplace is not in use.</li>
<li>There is heavy creosote, a chimney fire, or a strong draft problem after a cleaning.</li>
<li>The crown, cap, or flashing is damaged, or the masonry is spalling.</li>
<li>The chimney is shared, on a roof you cannot safely access, or taller than two stories.</li>
<li>You are not sure whether the fireplace is safe to use.</li>
</ul>
<p>A certified sweep and a mason can inspect the chimney, test the draft, and quote the repair. That is worth the call when the flue is your only path for smoke and heat, and when a small gap can let combustion gases into the house.</p>
""",
    "faqs": [
        ("Why does my chimney smoke into the house?",
         "Usually a blocked flue, a closed damper, a bad cap, or a draft problem. Get the flue inspected and cleaned before you burn again, and do not use the fireplace if the smoke keeps coming into the room."),
        ("How often should a chimney be swept?",
         "At least once a year if you use the fireplace, and more often if you burn a lot of wood or have heavy creosote. A inspection after a chimney fire or a change in fuel is also wise."),
        ("Can I clean the chimney myself?",
         "Light soot can be handled with the right kit and a safe ladder or a professional from below. Creosote, a damaged liner, and any roof work need a certified sweep or a mason. Do not climb onto a roof unless you are trained and safe."),
        ("What causes a weak draft?",
         "Creosote, a downdraft, a closed damper, a cap that blocks the flow, or a flue that is too short. An inspection and a smoke test can tell you which one is causing it."),
    ],
    "before": "Do not burn in a blocked, cracked, or damaged chimney. Keep the area clear, and do not climb a ladder near power lines. A chimney fire is a call-the-fire-department emergency. Use a certified sweep for heavy creosote and any roof or liner work.",
    "cta_title": "Get a chimney inspection before you burn again",
    "cta_text": "Describe the smoke, the draft, and the fireplace type. A camera inspection and a draft test will show whether the cap, the flue, or the liner is the real problem.",
    "related": [
        ("Chimney Repair Services Near You: How to Choose", "page304_chimney-chimney-repair-near-me.html"),
        ("Chimney Repair Tips: 10 Mistakes to Avoid", "page306_chimney-chimney-repair-tips.html"),
        ("Chimney Repairs: Draft, Creosote, and Masonry", "page308_chimney-chimney-repairs.html"),
        ("Chimney Checklist: What to Inspect Before You Start", "page310_chimney-chimney-repair-checklist.html"),
        ("Chimney Repair Guide: A Project Plan for Homeowners", "page314_chimney-chimney-repair-guide.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        if not (50 <= len(p["title"]) <= 60):
            print("TITLE LENGTH", len(p["title"]), p["title"])
        if not (150 <= len(p["desc"]) <= 160):
            print("DESC LENGTH", len(p["desc"]), p["desc"])
        if "\u2014" in p["body"]:
            print("EM DASH IN BODY", p["file"])
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, "title", len(p["title"]), "desc", len(p["desc"]))
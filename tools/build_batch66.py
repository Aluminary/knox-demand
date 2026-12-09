"""Batch 66: finish the heat pump, oven, and sink faucet pages.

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
    "file": "page31_hvac-heat-pump-repair.html",
    "url": "page31_hvac-heat-pump-repair.html",
    "title": "Heat Pump Repair: Warm Air, Ice, and No Heat Fixes",
    "desc": "A heat pump that blows warm air in winter, forms ice, or stops cooling has a few likely causes. Check filters, defrost, and controls, with cost ranges.",
    "h1": "How to Repair a Heat Pump",
    "crumb": "Heat Pump Repair",
    "img": "img-heat-pump.jpg",
    "alt": "An outdoor heat pump unit with the cover removed and the fan and coil exposed",
    "answer": "Most heat pump problems are airflow, ice, control, or refrigerant issues. A filter, a thermostat setting, a tripped disconnect, or a blocked coil explains many calls. Refrigerant work, the reversing valve, and the compressor need a technician with the right tools and licensing.",
    "body": """
<h2>Start with the symptom, not the part</h2>
<p>A heat pump that will not heat, one that blows cold air in heating mode, one that forms a sheet of ice, and one that runs but never reaches set temperature can share a cause or have three. Write down what the system does before you touch anything. The indoor air temperature, the outdoor unit, the error lights on the thermostat, and when the problem started will narrow the job faster than guessing.</p>
<ul>
<li><strong>No heat or no cool.</strong> Power, thermostat mode, a tripped breaker or disconnect, a failing compressor, or low refrigerant.</li>
<li><strong>Warm air in heating mode.</strong> The reversing valve may be stuck, the outdoor coil may be iced over, or the system may be in cooling mode.</li>
<li><strong>Ice on the outdoor coil.</strong> Defrost cycles, airflow, low charge, or a failing defrost board.</li>
<li><strong>Water or ice near the indoor unit.</strong> A clogged drain, a frozen coil, or a leak in the refrigerant line.</li>
<li><strong>Noise, vibration, or a fan that will not start.</strong> A blocked blower, a bad capacitor, a loose mount, or a failing motor.</li>
<li><strong>Short cycling.</strong> A thermostat that is too close to a supply register, an oversized system, a dirty filter, or a control fault.</li>
</ul>

<h2>Safety first, because these systems run at high voltage</h2>
<p>A heat pump can have a 240-volt feed to the outdoor unit and a 120-volt feed to the indoor air handler. Turn off the breaker and the outdoor disconnect before you open either cabinet. Test the wires with a non-contact tester and then a multimeter if you have one. Do not assume the unit is off because the thermostat is off.</p>
<p>Refrigerant lines hold pressure even when the system is off. Do not crack a line, a service valve, or a component. If you see oil around a joint, that is a leak, and it is a technician job. It is also illegal to vent refrigerant into the air in most places, so a repair that requires opening the refrigerant circuit must be done by a licensed contractor.</p>
<p>Keep the area around the outdoor unit clear. Do not store anything against the sides, and do not block the top with a tarp or a fence. A coil that cannot move air will ice up, and an iced-up coil will make the whole system struggle.</p>

<h2>Check the easy things first</h2>
<p>Change the air filter before you change any part. A clogged filter restricts airflow across the indoor coil, which can cause a coil freeze, high indoor temperatures, and a system that never catches up. Use the filter size and the MERV rating the manufacturer recommends. A filter that is too restrictive can hurt a low-load system, so do not upsize the rating just to catch more dust.</p>
<p>Confirm the thermostat is in the right mode and the set point is realistic. In heating mode, the set point must be higher than the room temperature. Check that the fan setting is auto or on as intended, and look for a schedule or vacation setting that is holding the system back. If the thermostat has a battery, replace it. If it is wired, check that the display is alive and that the breaker for the air handler is on.</p>
<p>Look at the outdoor unit. The fan should be free to turn by hand when the power is off. Leaves, cottonwood fluff, snow, and ice can pack the fins. Hose down the coil from the inside out if you can reach it, and let it dry before you restore power. Do not use a pressure washer on the fins. It flattens them and reduces capacity.</p>
<p>Check the breaker and the outdoor disconnect. A breaker that is warm or buzzing is not a reset-and-forget problem. If it trips again after a reset, stop and call a technician. A failing compressor or a shorted contactor can trip a breaker repeatedly, and repeated resets can start a fire.</p>

<h2>Fix airflow and coil problems</h2>
<p>Most heat pumps that lose capacity have an airflow problem before they have a refrigerant problem. Check the filter, the supply registers, and the return grilles. Close none of the vents in a room you use, and do not close most of them in the rest of the house. A system with too much restriction in the ductwork will pull more air than the blower can move, and the coil will get colder than it should.</p>
<p>The indoor coil can be coated with dust and lint. If it is visible and you can reach it without breaking a sealed cabinet, clean what you can reach with a soft brush and a no-rinze coil cleaner. If the coil is inside the air handler and you have to cut a panel, stop. A coil that is frozen solid usually needs the air flow fixed first, then the ice to melt, then a check of the charge.</p>
<p>The outdoor coil needs air on both sides. Clear the area, straighten bent fins with a fin comb if you have one, and wash the coil gently. A coil that is iced over in a light frost is normal for a short cycle. A coil that stays solid for hours in above-freezing weather is not. That pattern points to a defrost problem, low charge, or a fan that is not running.</p>

<h2>Defrost and the ice problem</h2>
<p>A heat pump removes heat from the outdoor air in winter. That moisture freezes on the coil, and a controller runs a defrost cycle to melt it. If the defrost cycle is too long, too short, or not happening, ice builds up. You will see ice on the outdoor coil, sometimes on the refrigerant lines, and the indoor unit may stop blowing warm air while the system defrosts.</p>
<p>Do not chip the ice off the coil with a screwdriver or a sharp tool. You can bend the fins or puncture a refrigerant line. If the ice is heavy, turn the system to cooling for a short time if the manufacturer allows it, or turn the outdoor unit off at the disconnect and let it melt. Keep the indoor fan running if the system is still powered, because the indoor coil helps melt the outdoor coil.</p>
<p>A defrost failure is often a control board, a sensor, or a defrost heater. Those are technician jobs unless your service manual gives you a clear test procedure and you are comfortable with high voltage. A reversing valve that is stuck can also leave the outdoor coil iced and the indoor coil warm. That part is not a DIY fix.</p>

<h2>Electrical and control parts</h2>
<p>A capacitor that is bulging or leaking will stop a fan or compressor from starting. It can look innocent. A contactor that is pitted or stuck can leave the outdoor unit running when it should be off, or prevent it from starting. Both are inexpensive parts, but both live in a high-voltage cabinet. If you have experience and a meter, follow the unit's service manual exactly. If not, call.</p>
<p>The thermostat and the control board are the other common failures. A thermostat that is old, out of calibration, or set to the wrong system type can make a good heat pump look broken. Some thermostats need a C wire for power, and some heat pumps need a specific wiring configuration for auxiliary heat. Check the thermostat's compatibility list before you buy a new one.</p>
<p>If the thermostat calls for heat and the outdoor unit runs but the indoor fan does not, the problem may be the blower, the blower capacitor, or the air handler board. If the outdoor unit does not run at all, check the disconnect, the breaker, the contactor, and the compressor. Do not bypass a safety switch or a float switch. Those parts exist to keep water out of the electrical system.</p>

<h2>Refrigerant and compressor work</h2>
<p>Low refrigerant is not a maintenance item. A heat pump that is charged correctly should not lose charge. A low charge usually means a leak, and the leak has to be found and repaired before a top-up. Adding refrigerant without finding the leak just delays the same problem and can damage the compressor.</p>
<p>Signs of a leak include oil stains at fittings, ice on the suction line, and a system that cools less as the charge drops. A technician will use gauges, a micron meter, and an electronic leak detector. They will repair the leak, pressure test the system, and recharge it to the manufacturer's spec. Do not let anyone add refrigerant without a leak search.</p>
<p>The compressor is the heart of the system. A compressor that hums and will not start may have a failed start component or a bad capacitor. A compressor that trips the breaker may have a short or a locked rotor. Either way, the diagnosis is electrical and mechanical, and the repair often means a compressor replacement. Get a second opinion if the quote is large, and ask what part is being replaced and why.</p>

<h2>Noise, vibration, and water leaks</h2>
<p>A rattle or a buzz can be a loose panel, a bent fan blade, or a motor mount. Tighten fasteners, check the fan blade for balance, and make sure the unit sits level. A screech from the blower may be a belt on an older system or a bearing on a blower motor. A gurgling sound in the refrigerant lines can be normal, but a loud gurgle that comes and goes may mean air in the lines.</p>
<p>Water around the indoor unit is often a condensate drain problem. The drain pan can overflow if the line is clogged, the trap is missing, or the drain is not pitched correctly. Clear the line with a wet dry vacuum or a gentle air flush, and check the pan for cracks. If the drain freezes, the airflow or the charge may be the cause.</p>
<p>A leak on the refrigerant line is different from condensate. Refrigerant oil has a faint oily smell and can leave a residue. Water from a leak is usually clear and may be under pressure. If you are not sure, turn the system off and call.</p>

<h2>A check order that saves a visit</h2>
<ol>
<li>Change the filter and confirm the thermostat is in the right mode and setting.</li>
<li>Check the breaker, the outdoor disconnect, and the air handler switch.</li>
<li>Look at the outdoor unit for ice, leaves, and a fan that turns freely.</li>
<li>Check the filters, registers, and return path for restrictions.</li>
<li>Note the error code or the thermostat message and look it up in the manual.</li>
<li>If the unit is iced, clear the area and let it melt before you do anything else.</li>
<li>Call a technician if the breaker trips, the coil is still iced, or the system will not run on a known-good power source.</li>
</ol>

<h2>What it costs to repair a heat pump</h2>
<p>Prices are for a typical Knoxville repair. The diagnostic fee is usually the first charge and may be applied to the repair. Outdoor work, refrigerant, and electrical parts move the price more than the thermostat does.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and tune-up</td><td>$100 to $250</td><td>Whether the visit includes a repair</td></tr>
<tr><td>Replace the air filter</td><td>$10 to $40</td><td>Filter size and MERV rating</td></tr>
<tr><td>Clean the outdoor coil</td><td>$150 to $450</td><td>Access and how clogged the coil is</td></tr>
<tr><td>Clear a condensate drain</td><td>$100 to $300</td><td>Whether the pan or the line is damaged</td></tr>
<tr><td>Replace a blower capacitor</td><td>$150 to $400</td><td>Access and whether the blower is affected</td></tr>
<tr><td>Replace a contactor or relay</td><td>$200 to $500</td><td>Panel access and wiring changes</td></tr>
<tr><td>Replace a thermostat</td><td>$150 to $450</td><td>Smart features and wiring requirements</td></tr>
<tr><td>Defrost board or sensor repair</td><td>$300 to $700</td><td>Model and whether the board is available</td></tr>
<tr><td>Fix a refrigerant leak</td><td>$400 to $1,500</td><td>Location and whether the part is common</td></tr>
<tr><td>Recharge the system after a repair</td><td>$200 to $600</td><td>Charge size and whether the leak was repaired</td></tr>
<tr><td>Replace the outdoor fan motor</td><td>$350 to $800</td><td>Motor type and access</td></tr>
<tr><td>Replace the compressor</td><td>$1,500 to $3,500</td><td>System size, part, and warranty</td></tr>
<tr><td>Replace the reversing valve</td><td>$900 to $2,000</td><td>Access and whether the coil is affected</td></tr>
<tr><td>Install a new heat pump system</td><td>$5,000 to $12,000</td><td>Size, ductwork, and electrical work</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The breaker trips, the outdoor unit hums and will not start, or you smell burning.</li>
<li>Ice covers the outdoor coil in above-freezing weather and does not melt.</li>
<li>You see oil, frost, or a valve weeping on the refrigerant lines.</li>
<li>The system short cycles or never reaches the set temperature after the filter and thermostat checks.</li>
<li>The indoor coil is frozen or the air handler is leaking water into the ceiling.</li>
<li>The repair requires opening the refrigerant circuit, the reversing valve, or the compressor.</li>
</ul>
<p>A technician can test the charge, the defrost cycle, and the electrical components with the right tools. That is worth the call when the system is your main source of heat or cool, and it is the only safe path when refrigerant or high-voltage parts are involved.</p>
""",
    "faqs": [
        ("Why does my heat pump blow cold air in winter?",
         "A heat pump in heating mode should not blow cold air, but a reversing valve stuck in cooling mode, a low charge, or a defrost cycle can make the air feel cold. Check the thermostat mode, look for ice on the outdoor coil, and call a technician if it continues."),
        ("How long can a heat pump run in freezing weather?",
         "Most modern heat pumps can heat below freezing, but output drops as the temperature falls. Many systems use auxiliary heat below a certain outdoor temperature. If the unit is running constantly and not reaching set point, the charge, airflow, or capacity may be the problem."),
        ("Why is there ice on the outside of my heat pump?",
         "Some frost is normal during a defrost cycle. Thick ice that lasts for hours usually means a defrost failure, low refrigerant, or restricted airflow. Clear the area, change the filter, and call a technician if the ice does not clear."),
        ("Can I top off the refrigerant myself?",
         "No. Refrigerant is under pressure, and the system must be leak checked and charged to the correct spec. Adding refrigerant without finding the leak can damage the compressor and may violate environmental rules. Use a licensed technician."),
    ],
    "before": "Turn off the breaker and the outdoor disconnect before you open a cabinet, and test the wires before you touch them. Do not crack a refrigerant line or a service valve, and do not use a pressure washer on the coil fins. Keep the outdoor unit clear, and use a stable platform and a helper if you work at height.",
    "cta_title": "Get a heat pump diagnosis before you replace the system",
    "cta_text": "Describe the symptoms, the indoor and outdoor temperatures, and whether the unit ices up. A clear diagnosis tells you whether a filter, a part, or a refrigerant leak is the real problem.",
    "related": [
        ("Boiler Repair: No Heat, Strange Noises, and Pilot Problems", "page27_hvac-boiler-repair.html"),
        ("Air Conditioner Repair: Cool Air That Never Arrives", "page40_hvac-ac-repair.html"),
        ("HVAC System Basics: What a Homeowner Should Know", "page09-hvac-system.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
    ],
})

PAGES.append({
    "file": "page202_oven-oven-repair.html",
    "url": "page202_oven-oven-repair.html",
    "title": "How to Repair an Oven: Heat, Ignition, and Control Issues",
    "desc": "An oven that will not heat, heats unevenly, or loses control has common causes you can test safely. Fix elements, igniters, and sensors, with cost ranges.",
    "h1": "How to Repair an Oven",
    "crumb": "Oven Repair",
    "img": "img-oven.jpg",
    "alt": "A self-cleaning oven with the door open and the interior heating elements visible",
    "answer": "An oven that will not heat usually has a power, element, igniter, or control problem. Check the outlet and the settings first, then test the bake and broil elements. Gas ovens involve fuel and flame, so the gas valve, pilot, and gas line are technician jobs unless you are trained and permitted to work on them.",
    "body": """
<h2>Start with the symptom</h2>
<p>An oven that will not heat, an oven that heats unevenly, an oven that will not reach preheat, and an oven with a dead display can have different causes. Write down what you see: the error code, whether the bake or broil element glows, how long it takes to heat, and whether the problem happens on both settings. That information points to the part you need.</p>
<ul>
<li><strong>No heat at all.</strong> Power, a blown fuse, a bad element, a failed igniter, or a control board.</li>
<li><strong>Heat that is too low or too high.</strong> A bad sensor, a calibration issue, or a element that is not making full contact.</li>
<li><strong>Uneven baking.</strong> Rack position, a worn door gasket, a weak element, or a convection fan problem.</li>
<li><strong>Preheat never finishes.</strong> A sensor or control problem, or an element that is slow to reach temperature.</li>
<li><strong>Dead display or buttons.</strong> A power problem, a loose wire, or a control board.</li>
<li><strong>Burning smell or smoke.</strong> A spill, a failing element, or a wiring problem. Turn it off and let it cool before you investigate.</li>
</ul>

<h2>Safety before you open the oven</h2>
<p>An electric oven can have 240 volts at the range or wall connection, and a gas oven has fuel and gas lines. Turn off the breaker for electric models and shut off the gas supply for gas models before you disconnect anything. If you are not sure which type you have, do not guess. Look for the model plate, and check whether the oven uses a pilot, a spark igniter, or an electronic igniter.</p>
<p>Unplug the range or turn off the breaker and lock it out if you can. A range that is hardwired may still have feed at the terminal block. Test for power with a non-contact tester and a multimeter. Do not work on a hot oven, and do not spray cleaner into an open oven or onto an element. Water and electricity do not mix, and some cleaners leave residue that burns.</p>
<p>If you smell gas, do not flip switches or use a phone near the appliance. Leave the area, ventilate if you can do it safely, and call the gas utility or the fire department. A gas leak is not a repair project.</p>

<h2>Rule out power and settings</h2>
<p>Check the breaker first. A double-pole breaker for a 240-volt range can be half tripped, which gives you a dead element or a dead clock. If the breaker is on, test the outlet or the terminal block for the correct voltage. A range that is plugged into a 120-volt circuit will not heat, and a range that needs 240 volts will not work on a 120-volt plug.</p>
<p>Confirm the oven is set to bake or broil and not to a warm, proof, or sabbath setting. Check the child lock, the control lock, and any delay start. On a smart oven, confirm that the display and the app are connected, and that the clock is set. A clock that is wrong can make the oven run for the wrong amount of time.</p>
<p>Try a known-good outlet or a different circuit only if the range is designed for it. Do not use an extension cord as a permanent fix. If the breaker trips when the oven heats, stop. A tripping breaker can mean a shorted element or a wiring problem, and repeated trips can start a fire.</p>

<h2>Electric elements and the bake problem</h2>
<p>The bake element is the large tube or flat element at the bottom of the oven. The broil element is at the top on many models. A failed bake element often means the oven will not heat at all, while a weak element can heat but not enough. Look for a blister, a crack, or a burn mark. If the element looks broken, replace it.</p>
<p>Turn off the power and unplug the range or switch off the breaker. Remove the oven racks and let the oven cool. The element is usually held by two or four screws and a couple of wires. Take a photo before you disconnect anything, and note which wire goes to which terminal. The wires can be tricky to separate if the element is tight.</p>
<p>Match the new element to the model number and voltage. Do not substitute a different wattage or a different shape. Slide the new element into the mounting holes, reconnect the wires, and test-fit it before you tighten everything. Restore power and run a short cycle to check for leaks or sparks before you bake.</p>
<p>If the bake element is good and the oven still does not heat, the problem may be the broil element, the igniter, the sensor, or the control board. A multimeter can test an element for continuity, but only with the power off and the element disconnected. If you are not comfortable testing live or high-voltage circuits, call a technician.</p>

<h2>Gas ovens, igniters, and fuel</h2>
<p>A gas oven uses an electronic igniter or a pilot to light the burner. A glowing igniter that never lights the burner usually means a weak igniter, a gas supply problem, or a safety interlock. A pilot that stays lit but the burners do not may have a thermocouple or a gas valve problem. These are not parts to swap on a guess.</p>
<p>Do not disconnect a gas line, remove a gas valve, or clean a burner port with a wire that can change the flame pattern unless you know the procedure. A gas leak is a serious hazard, and the repair must meet code. If you are comfortable with the appliance and permitted to work on gas, follow the manufacturer's instructions exactly. If not, call a licensed gas technician.</p>
<p>Check the gas supply before you blame the igniter. A closed valve, a regulator problem, or a long run can reduce pressure. A technician can test the manifold pressure and the igniter current. That is a safer and more accurate diagnosis than swapping parts.</p>

<h2>Temperature, calibration, and uneven baking</h2>
<p>An oven thermometer is the simplest tool for a temperature problem. Put it in the center of the middle rack, preheat the oven, and compare the reading to the display after the oven has been at temperature for a while. If the oven runs 25 degrees low or high, many controls have a calibration offset. The procedure is in the manual, and it usually requires the oven to be at temperature.</p>
<p>Rack position matters. The middle rack is the safest default for most baking. A rack too close to the bottom element can scorch the bottom, and a rack too close to the top can brown the crust before the center sets. If you use convection, reduce the temperature as the manual says and check the food earlier.</p>
<p>A worn door gasket lets heat escape and can cause uneven results. Close the door on a sheet of paper and pull it gently. If the paper slides out easily, the gasket is not sealing. Replace the gasket if the model uses a replaceable one, and check the hinges and the door springs. A door that does not close evenly can press the gasket in the wrong place.</p>
<p>Convection fans and fan motors can fail. If the oven has a convection mode and the food bakes differently, listen for the fan and check the manual for the correct setting. A fan that does not run may not be covered by the convection warranty, so confirm the mode before you blame the fan.</p>

<h2>Controls, sensors, and error codes</h2>
<p>A control board is expensive and often a last resort. Before replacing one, check the simple things: the power, the wiring at the board, the sensor, and the error code. Many codes point to a specific circuit. A sensor that is disconnected or badly calibrated can show an error or an odd temperature.</p>
<p>The oven sensor is a small probe near the back wall. It has a resistance that changes with temperature. A technician can test it with a multimeter against the spec. If the sensor is damaged or the connector is corroded, replacing it is cheaper than a board. If the board is bad, the repair is real, and you should ask for the model and the reason.</p>
<p>If the display is dead but the oven still heats, the problem may be a separate display board or a loose connector. If the display is dead and the oven does not heat, the power or the main control is more likely. Do not keep pressing buttons on a control that is not getting power.</p>

<h2>When the oven needs a new part or a new oven</h2>
<p>An oven can last 13 to 20 years with regular use. Replace it if the frame is rusted through, the door glass is broken, the control board is unavailable, or the repair costs more than half the price of a new unit. A new oven also comes with a newer insulation and safety package, which matters in a small kitchen.</p>
<p>Match the new oven to the opening size, the electrical or gas connection, and the venting requirements. A standard range is not the same as a pro range, and a conversion from gas to electric is not a simple swap. Check the measurements, the circuit, and the manual before you buy.</p>

<h2>What it costs to repair an oven</h2>
<p>Ranges are for a typical Knoxville repair. Electric repairs are usually less than gas repairs because the gas side requires a licensed technician. The diagnostic fee may be applied to the repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes a repair</td></tr>
<tr><td>Replace the bake element</td><td>$150 to $450</td><td>Model and access to the element</td></tr>
<tr><td>Replace the broil element</td><td>$150 to $450</td><td>Location and whether it is under the oven</td></tr>
<tr><td>Replace the oven light</td><td>$50 to $150</td><td>Access and whether the housing breaks</td></tr>
<tr><td>Replace the oven temperature sensor</td><td>$150 to $400</td><td>Access and calibration after the repair</td></tr>
<tr><td>Replace a door gasket</td><td>$150 to $450</td><td>Model and whether the door is removed</td></tr>
<tr><td>Replace the control board</td><td>$400 to $900</td><td>Model, availability, and programming</td></tr>
<tr><td>Replace the igniter on a gas oven</td><td>$250 to $700</td><td>Gas access and safety testing</td></tr>
<tr><td>Repair the gas valve or supply</td><td>$400 to $1,200</td><td>Part and whether a licensed tech is required</td></tr>
<tr><td>Clean the burners and ports</td><td>$150 to $400</td><td>How clogged the burners are</td></tr>
<tr><td>Replace the oven door glass</td><td>$300 to $800</td><td>Size and whether the door comes off</td></tr>
<tr><td>Replace the oven rack or tray</td><td>$50 to $200</td><td>Model and size</td></tr>
<tr><td>Re-calibrate the oven</td><td>$100 to $300</td><td>Whether the control supports it</td></tr>
<tr><td>Replace the oven with a new range</td><td>$700 to $2,500</td><td>Size, fuel, installation, and disposal</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The oven trips the breaker or you smell burning or see smoke.</li>
<li>The oven is gas and you are not trained and permitted to work on the gas side.</li>
<li>The error code points to the control board or the sensor and the simple checks do not solve it.</li>
<li>The oven will not heat on either bake or broil and the elements test good.</li>
<li>The door will not close, the glass is broken, or the frame is damaged.</li>
</ul>
<p>A technician can test voltage, continuity, and gas pressure, and can replace the part that is actually failing. That is worth the call when the oven is your main way to cook and the repair is small compared with a new range.</p>
""",
    "faqs": [
        ("Why does my oven heat but the food is still raw in the center?",
         "Check the rack position, the oven thermometer, and the element condition. A weak bake element, a worn door gasket, or a calibration error can leave the center underdone. Try a lower temperature and a longer bake, and test the temperature with a separate thermometer."),
        ("Can I replace the bake element myself?",
         "Often, if the power is off and you can match the element to the model. Disconnect the wires, note the routing, and install the new element. If the element is under a cabinet or the wiring is difficult, a technician can do it quickly."),
        ("Why is my gas oven not lighting?",
         "A weak igniter, a gas supply problem, or a safety interlock can prevent lighting. Do not keep trying to light it. Check the gas supply and the igniter, and call a licensed technician if the burner will not light."),
        ("How much does it cost to replace an oven control board?",
         "Expect $400 to $900 for the part and labor, depending on the model and whether programming is needed. Ask whether the board is remanufactured or new, and whether the price includes calibration."),
    ],
    "before": "Turn off the breaker or unplug the range before you disconnect any wire, and shut off the gas supply for a gas oven. Do not spray cleaner into the oven or onto an element, and do not work on a hot oven. If you smell gas, leave the area and call the gas utility or the fire department.",
    "cta_title": "Get an oven diagnosis before you replace a part",
    "cta_text": "Tell the technician the error code, which settings heat, and how long the oven takes to preheat. A clear test tells you whether the element, the sensor, or the control is the real problem.",
    "related": [
        ("Oven Repair Services Near You: How to Choose", "page204_oven-oven-repair-near-me.html"),
        ("Oven Repair Tips: 10 Mistakes to Avoid", "page206_oven-oven-repair-tips.html"),
        ("Oven Repairs: Heat, Burn, and Control Problems", "page208_oven-oven-repairs.html"),
        ("Oven Checklist: What to Inspect Before You Start", "page210_oven-oven-repair-checklist.html"),
        ("Oven Repair Guide: A Project Plan for Homeowners", "page214_oven-oven-repair-guide.html"),
    ],
})

PAGES.append({
    "file": "page222_sink-sink-repair.html",
    "url": "page222_sink-sink-repair.html",
    "title": "How to Repair a Sink Faucet: Drips, Leaks, and Weak Spray",
    "desc": "A dripping or leaking faucet is often a worn cartridge, washer, or seal. Shut off the water, identify the type, and replace the part with cost ranges.",
    "h1": "How to Repair a Sink Faucet",
    "crumb": "Sink Faucet Repair",
    "img": "img-kitchen-sink.jpg",
    "alt": "A kitchen faucet with the handle removed and the cartridge exposed",
    "answer": "Most faucet drips come from a worn cartridge, washer, or O-ring, and many can be fixed with a kit after the water is shut off. Identify the faucet type first, because the part is different for compression, ball, cartridge, and ceramic disc models. A cracked body, a corroded valve, or a leak under the sink may need a plumber.",
    "body": """
<h2>Start with the symptom</h2>
<p>A drip from the spout, a leak at the base, water under the sink, a weak spray, and a handle that will not shut off are different problems. The location tells you where to look. A drip that only appears when the handle is off is usually a seat, washer, or cartridge. A leak at the base is often an O-ring or a mounting nut. Water under the sink is often a supply line, a drain connection, or the faucet body.</p>
<ul>
<li><strong>Drips from the spout.</strong> Cartridge, washer, valve seat, or a worn ceramic disc.</li>
<li><strong>Leak at the base or neck.</strong> O-rings, a mounting nut, or a cracked body.</li>
<li><strong>Water under the sink.</strong> Supply lines, the shutoff valves, the drain, or the faucet body.</li>
<li><strong>Weak or uneven spray.</strong> Aerator, cartridge, supply screen, or a clogged spout.</li>
<li><strong>Handle that will not shut off.</strong> A worn cartridge or a damaged valve stem.</li>
<li><strong>Gritty or discolored water.</strong> Sediment, a corroded supply line, or a bad cartridge.</li>
</ul>

<h2>Shut off the water and prepare the work</h2>
<p>Turn off the supply valves under the sink. If the valves are old or stuck, do not force them with a wrench. Turn off the main water supply instead, and open the faucet to drain the lines. Put a bucket under the trap and towels on the cabinet floor. A faucet repair can spill more water than you expect, especially if the supply lines are stiff.</p>
<p>Plug the drain or cover it with a rag. Small parts, screws, and cartridge clips can fall down the drain. Lay a towel in the cabinet and take a photo before you remove the handle. The photo saves you when the wires, springs, or screws are out of place.</p>
<p>Identify the faucet type before you buy a part. Compression faucets use a washer and a screw. Ball faucets use a ball, springs, and seats. Cartridge faucets use a removable cartridge. Ceramic disc faucets use two ceramic discs. The kit is different for each, and a generic kit may not fit your model. Check the brand and model number on the faucet body or the manual.</p>

<h2>Replace a cartridge in a cartridge faucet</h2>
<p>Shut off the water and open the faucet to release pressure. Remove the handle. It may be held by a set screw under a cap, a snap-on cover, or screws. Pry off the cap carefully and remove the screw. Do not pry against the ceramic or the finish.</p>
<p>Use the correct puller or the tool the kit calls for. A cartridge can be stuck, and a pliers that grips the wrong part can crack the faucet body. Pull straight out, and expect some resistance. If the cartridge will not move, stop and look for a retaining clip or a second screw. Do not lever against the valve body.</p>
<p>Take the old cartridge to the store or compare it with the new one. Match the number, the splines, and the stem. Install the new cartridge in the same orientation, and seat it fully. A cartridge that is upside down or not fully seated will drip or leak. Reinstall the handle and tighten the mounting nut evenly.</p>
<p>Turn the water on slowly and check for leaks at the base and under the sink. Run hot and cold water, and test both handles. If the drip is gone, clean the aerator and check the flow. If the cartridge still drips, the valve body may be damaged, and the faucet may need a new cartridge from the manufacturer or a new faucet.</p>

<h2>Compression washers and valve seats</h2>
<p>Compression faucets are common on older sinks. The stop valve has a washer that presses against a seat to stop the flow. A worn washer causes a drip, and a rough or pitted seat can prevent a new washer from sealing. Remove the handle, the packing nut, and the stem. Inspect the washer and the seat.</p>
<p>Replace the washer with the same size and material. If the seat is pitted or scratched, seat it with a seat wrench or replace the valve. Do not file a seat with a coarse file unless you know the profile. A bad seat will make the new washer leak. Replace the stem O-ring or packing if it is cracked or hardened.</p>
<p>Reassemble the faucet in the reverse order, and tighten the packing nut snugly, not gorilla-tight. Turn the water on slowly and check for leaks at the stem and the base. A drip at the packing often means the nut needs a quarter turn, and a drip at the spout means the washer or the seat is still wrong.</p>

<h2>Ball, ceramic disc, and sprayer faucets</h2>
<p>Ball faucets use a metal ball, springs, and rubber seats. The springs are small and easy to lose. Remove the handle, the cap, and the retaining nut, and lay out the parts in the order they came out. Insert the new springs and seats in the same holes, and seat the ball the same way. A ball that is upside down or in the wrong orientation will leak.</p>
<p>Ceramic disc faucets use two ceramic discs that slide to control water. The cartridge or valve body can crack, and the discs can chip if the handle is forced. If the ceramic disc is the problem, replace the cartridge or the valve assembly. Do not try to sand a chip out of a ceramic disc.</p>
<p>A sprayer faucet has a diverter and a hose. Check the hose for cracks and the diverter for lime buildup. A sprayer that only works in one mode may have a stuck diverter or a clogged cartridge. Clean the aerator and the spout, and test the modes with the water off before you reassemble.</p>

<h2>Leaks under the sink and at the base</h2>
<p>Water under the sink is not always the faucet. Check the supply lines, the shutoff valves, the drain tailpiece, and the trap before you open the faucet. A supply line that is corroded or a shutoff that weeps can look like a faucet leak. Dry everything with a paper towel, then run water and check the same spots.</p>
<p>A leak at the base of the faucet is often the O-ring under the handle or the mounting nut. Tighten the mounting nut only as much as the manual says. If the base is cracked or the threads are stripped, the faucet may need to be replaced. A cracked body cannot be repaired with sealant and will keep leaking.</p>
<p>If the leak is at the drain, the problem is the drain, not the faucet. Replace the putty or the plumber's putty, tighten the slip nut, and check the gasket. A drain that drips only when the faucet runs may be a splash or a spray from the aerator.</p>

<h2>Low pressure and weak spray</h2>
<p>Low pressure can come from the aerator, the cartridge, the supply screen, or the shutoff valve. Remove the aerator and rinse it. If the flow is still low, remove the spout and check the screen and the cartridge. Sediment can collect in the cartridge and reduce flow, especially after a plumbing repair or a water main flush.</p>
<p>If only one faucet has low pressure, the problem is likely at that faucet. If the whole house has low pressure, check the main shutoff, the water heater, and the well or municipal supply. A partially closed valve is a common and simple cause. Turn the valve fully open, and check that the handle is not rubbing against a stopped position.</p>
<p>If the sprayer is weak, check the hose for kinks and the diverter for debris. A hose that is kinked behind the cabinet can restrict flow. Replace the hose if it is cracked or bulging.</p>

<h2>When to replace the faucet instead of repairing it</h2>
<p>Replace the faucet if the body is cracked, the threads are stripped, the cartridge is unavailable, or the repair costs more than half the price of a new faucet. A new faucet also lets you upgrade to a better finish, a wider spout, or a motion sensor. Match the new faucet to the sink cutout, the supply hole spacing, and the rough-in.</p>
<p>If the sink has a one-hole or three-hole design, check the deck before you buy. A faucet that does not fit the holes will need an escutcheon or a new sink. Measure the base and the supply connections, and confirm the sprayer or side spray requirements.</p>

<h2>What it costs to repair a sink faucet</h2>
<p>Ranges are for a typical Knoxville repair. The part is often the smallest cost, and labor plus a new faucet can be more than the repair. The diagnostic fee may be applied to the repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes a repair</td></tr>
<tr><td>Replace the cartridge</td><td>$150 to $450</td><td>Kit, model, and access to the faucet</td></tr>
<tr><td>Replace the washer and seat</td><td>$100 to $350</td><td>Faucet type and whether the seat is damaged</td></tr>
<tr><td>Replace the O-rings and packing</td><td>$100 to $300</td><td>How many parts and how worn they are</td></tr>
<tr><td>Replace the aerator or spout screen</td><td>$50 to $200</td><td>Style and whether the spout is removable</td></tr>
<tr><td>Repair the sprayer hose or diverter</td><td>$150 to $450</td><td>Access and whether the hose is replaceable</td></tr>
<tr><td>Replace the supply line</td><td>$100 to $350</td><td>Length, fitting, and shutoff access</td></tr>
<tr><td>Replace a shutoff valve</td><td>$250 to $700</td><td>Type and whether the wall must be opened</td></tr>
<tr><td>Replace the faucet</td><td>$250 to $900</td><td>Style, finish, and installation</td></tr>
<tr><td>Replace the sink or the deck</td><td>$400 to $1,500</td><td>Whether the sink or the counter is replaced</td></tr>
<tr><td>Replace the drain assembly</td><td>$150 to $500</td><td>Whether the trap or the wall drain is involved</td></tr>
<tr><td>Fix a cracked faucet body</td><td>$150 to $500</td><td>Whether a replacement body exists</td></tr>
<tr><td>Re-seat or replace the valve seat</td><td>$200 to $600</td><td>Access and the condition of the seat</td></tr>
<tr><td>Install a new faucet with a new supply</td><td>$400 to $1,200</td><td>Number of supplies and wall work</td></tr>
</table>

<h2>When to call a plumber</h2>
<ul>
<li>Water is leaking under the cabinet or you cannot find the source.</li>
<li>The shutoff valve will not close or it leaks when you turn it.</li>
<li>The faucet body is cracked, the threads are stripped, or the cartridge is unavailable.</li>
<li>The leak is inside the wall or under a slab.</li>
<li>You have replaced the cartridge twice and the drip is still there.</li>
</ul>
<p>A plumber can replace the valve, open the wall if needed, and confirm the repair with water tests. That is worth the call when the leak is somewhere you cannot see or when the faucet is the only one on that wall.</p>
""",
    "faqs": [
        ("Why does my faucet drip only when the handle is off?",
         "That usually means the valve is not sealing. The cartridge, washer, or seat is worn or damaged. Turn off the water, identify the faucet type, and replace the part or the kit that matches the model."),
        ("Can I repair a faucet without replacing the cartridge?",
         "Sometimes. A worn O-ring, washer, or aerator can be replaced without a full cartridge. But a cartridge that is cracked or the wrong size will keep leaking, and the kit should match the faucet exactly."),
        ("How do I know which faucet cartridge I need?",
         "Use the brand and model number on the faucet or in the manual. If you do not have it, remove the cartridge and compare the shape, stem, and number with a new one at the store. A generic kit may fit several brands but not yours."),
        ("What should I do if the faucet leaks under the sink?",
         "Dry the area, run water, and check the supply lines, shutoffs, drain, and the faucet base. If the source is the faucet base or the body, shut off the water and plan a repair or replacement. If you cannot find it, call a plumber."),
    ],
    "before": "Shut off the supply valves under the sink and open the faucet to release pressure. Plug the drain, keep a bucket and towels ready, and photograph the parts before you remove them. Do not force a stuck shutoff valve, and do not use excessive force on a ceramic or polished finish.",
    "cta_title": "Get a faucet repair quote before you replace the fixture",
    "cta_text": "Describe the drip, where it leaks, and the faucet brand and model. A clear diagnosis tells you whether a cartridge, a washer, or a new faucet is the better spend.",
    "related": [
        ("Local Sink Faucet Repair Services: How to Choose", "page224_sink-sink-repair-near-me.html"),
        ("Sink Faucet Repair Tips: 10 Mistakes to Avoid", "page226_sink-sink-repair-tips.html"),
        ("Sink Repairs: Leaks, Drains, and Water Damage", "page228_sink-sink-repairs.html"),
        ("Sink Checklist: What to Inspect Before You Start", "page230_sink-sink-repair-checklist.html"),
        ("Sink Repair Guide: A Project Plan for Homeowners", "page234_sink-sink-repair-guide.html"),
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

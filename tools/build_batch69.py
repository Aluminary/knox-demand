"""Batch 69: finish the air conditioner, water heater, and toilet pages.

Each page is rewritten as a full article with the standard template:
one image, four FAQs, a 14-row cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page40_hvac-ac-repair.html",
    "url": "page40_hvac-ac-repair.html",
    "title": "How to Repair an Air Conditioner: A Homeowner's Guide",
    "desc": "Most AC problems are airflow, a dirty filter, a bad thermostat, or a refrigerant fault. Check the simple causes first, then know what needs a technician.",
    "h1": "How to Repair an Air Conditioner",
    "crumb": "Air Conditioning",
    "img": "img-air-conditioner.jpg",
    "alt": "An outdoor air conditioning unit with a clean condenser coil and clear airflow around the fan",
    "answer": "Most AC problems are airflow, a dirty filter, a bad thermostat, or a refrigerant or component fault. Check the simple causes first, but do not handle refrigerant or open the sealed electrical circuit yourself.",
    "body": """
<h2>Start with the symptom</h2>
<p>Air conditioning problems look alike from the couch, but the cause is usually one of a few things. Write down what the system does, how long it has been doing it, and whether anything changed after you did something. That note saves a service call and helps a technician arrive with the right part.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Blows warm air</td><td>Thermostat set wrong, breaker off, refrigerant fault, or a failed compressor circuit</td><td>Mode, setpoint, breaker, outdoor unit</td></tr>
<tr><td>Blows cold, then stops</td><td>Frozen coil from low airflow or low refrigerant</td><td>Filter, vents, ice, breaker</td></tr>
<tr><td>No air from the registers</td><td>Blower, filter, duct, or thermostat fan setting</td><td>Filter, fan switch, vent airflow</td></tr>
<tr><td>Water inside the air handler</td><td>Clogged condensate drain or a failed drain pump</td><td>Drain line, pan, pump</td></tr>
<tr><td>Ice on the outdoor unit</td><td>Low refrigerant, a restricted coil, or a failing component</td><td>Flow, coil, breaker, call a tech</td></tr>
<tr><td>Humming and will not start</td><td>Capacitor, contactor, or a compressor that will not start</td><td>Sound, fan, breaker, call a tech</td></tr>
<tr><td>Short cycling</td><td>Thermostat location, airflow, capacitor, or a refrigerant fault</td><td>Run time, filter, call a tech if it repeats</td></tr>
<tr><td>Musty or hot smell</td><td>Drain pan, duct, or a dirty coil; a burning smell is different</td><td>Pan, filter, power off if burning</td></tr>
</table>

<h2>Safety and the sealed system</h2>
<p>The outdoor unit has a large capacitor that can hold a charge after the power is off. Treat the electrical side as live until you have tested it and discharged the capacitor. Turn off the breaker at the panel and the disconnect at the unit, then check for power with a non-contact tester before you touch a terminal. Never bypass a float switch, a contactor, or a thermostat wire to force the system to run.</p>
<p>Refrigerant is a different matter. It is a regulated substance, and the lines, the coil, and the compressor form a sealed circuit. Opening that circuit without the right gauges, training, and recovery equipment can hurt you and the environment, and a system that is opened and not properly sealed can lose its charge. Do not crack a line, add refrigerant from a can, or hose ice off a coil with the system running.</p>
<p>If you smell burning, hear scraping, or see a breaker that keeps tripping, turn the system off and call a technician. A burning smell can be a failing motor, a wiring fault, or a overheating component, and those are not DIY repairs.</p>

<h2>Clear the airflow before you buy parts</h2>
<p>Most summer complaints start with the filter. A clogged filter restricts airflow, drops the coil temperature, and can freeze the evaporator coil. Replace a standard filter every one to three months, or sooner if you have pets, dust, or a renovation. Use the size printed on the old filter and a MERV rating that your system can handle; a filter so dense that it chokes the blower causes the same problem as a dirty one.</p>
<p>Open every supply and return vent, and make sure nothing is stacked in front of them. A closed vent in one room can raise pressure elsewhere and reduce total airflow. Check the air handler cabinet for a disconnected return duct or a torn flex duct; a big leak in the return pulls in air from the attic or the crawl space and can make the system work harder without cooling better.</p>
<p>The outdoor condenser coil also matters. Keep plants, dryer vents, and stored items clear of the unit, and wash the coil with a garden hose from the inside out when it is visibly dirty. Do not use a pressure washer; it bends the fins and blocks the airflow you are trying to fix. If the fins are bent, a fin comb can straighten them, and a professional cleaning is the safer option if the coil is matted with dirt.</p>

<h2>Thermostat and controls</h2>
<p>Confirm the thermostat is set to COOL, not HEAT or OFF, and that the setpoint is below the room temperature. Check the batteries if the model uses them, and replace a display that is dim or blank. Set the fan to AUTO while you diagnose, because FAN ON runs the blower continuously and can make the house feel cold but not cooler.</p>
<p>If the thermostat is a smart model, check that it has power and that it is not in a temporary hold or an eco mode that overrides the schedule. A blank screen usually means a dead battery, a bad breaker, or a failed transformer, not a failed thermostat. If the screen works but the system does not respond, the problem may be the wiring, the breaker, or the equipment.</p>
<p>Listen at the outdoor unit. A fan that spins but a compressor that does not is a common pattern. A compressor that hums and trips the breaker may be failing. Either way, those are capacitor, contactor, or compressor tests, and they need a multimeter and the right knowledge.</p>

<h2>The parts that fail first</h2>
<p>The run capacitor is a small cylindrical part that gives the fan and compressor motors a starting push. A weak capacitor is a common reason a system runs but does not cool, or a fan motor hums and stalls. It bulges, leaks, or tests far below its rating. When you replace it, match the microfarad rating within the tolerance the part allows and the voltage rating, and use the same number of terminals. A wrong capacitance can damage the motor.</p>
<p>The contactor is a switch that connects power to the compressor and the outdoor fan. Pitted contacts from years of switching can make the system chirp, hum, or refuse to start. A contactor is relatively inexpensive and a reasonable replacement if the coil and the compressor test good.</p>
<p>The blower motor moves air through the house. A failing motor can make airflow weak, run hot, or stop. The outdoor fan motor is similar. Before replacing either one, confirm the motor is actually bad and not a bad capacitor, a blocked coil, or a loose belt or belt-driven assembly.</p>

<h2>The drain line and the water</h2>
<p>A central air system makes water. The indoor coil condenses moisture, and the drain line carries it to a floor drain, a condensate pump, or outside. Algae and dirt plug the line, and a backup can spill into the ceiling or the cabinet. If you see water near the air handler, shut the system off and find the source.</p>
<p>A clear drain line is often the simplest repair. Use a wet/dry vac at the outdoor stub to pull the clog, or flush the line with a mild vinegar solution and let it run. Keep the drain pan clean, and check the float switch if your system has one; it is meant to shut the system off before water overflows. A leaking pan or a cracked pan is a replacement item, not a cleaning job.</p>

<h2>Refrigerant work is not a DIY job</h2>
<p>If the system is low on refrigerant, something is leaking. Adding charge without finding the leak only buys time, and the charge may be the wrong type or the wrong amount. A technician uses a manifold gauge set, a micron gauge, and a leak detector, and follows the manufacturer's charge chart. Superheat and subcooling are measured to confirm the system is charged correctly.</p>
<p>Federal rules require certification to handle refrigerant, and venting it into the air is illegal. That is not a rule to respect only on paper: it protects the technician and the atmosphere, and it is why a can of refrigerant is not a substitute for a repair. If the system is old and the leak is in the compressor or the coil, the technician will also tell you whether repair or replacement makes sense.</p>

<h2>What it costs to repair an air conditioner</h2>
<p>Prices are for a typical Knoxville job. The diagnostic fee is the cheapest part of the job, and the equipment is the expensive part. A capacitor or a drain clean is a small repair; a compressor or a coil is a replacement-level expense.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Filter and airflow repair</td><td>$0 to $100</td><td>Filter size and whether a duct is involved</td></tr>
<tr><td>Condenser coil cleaning</td><td>$150 to $400</td><td>Access, coil condition, and height</td></tr>
<tr><td>Replace the run capacitor</td><td>$150 to $500</td><td>Part, access, and whether the contactor is also bad</td></tr>
<tr><td>Replace the contactor</td><td>$200 to $600</td><td>Model and whether wiring changes are needed</td></tr>
<tr><td>Replace the blower motor</td><td>$300 to $800</td><td>Motor type, access, and cabinet work</td></tr>
<tr><td>Replace the outdoor fan motor</td><td>$250 to $700</td><td>Model and whether the blade is included</td></tr>
<tr><td>Condensate drain cleaning</td><td>$100 to $300</td><td>Run length, clog severity, and pump access</td></tr>
<tr><td>Install a condensate pump</td><td>$200 to $600</td><td>Distance to the drain and pump type</td></tr>
<tr><td>Refrigerant leak repair</td><td>$400 to $1,500</td><td>Leak location and whether the coil or lines are involved</td></tr>
<tr><td>Refrigerant recharge after a repair</td><td>$150 to $600</td><td>System size, refrigerant type, and leak status</td></tr>
<tr><td>Replace the expansion valve</td><td>$500 to $1,200</td><td>Access and whether the coil must come out</td></tr>
<tr><td>Replace the compressor</td><td>$1,200 to $2,500+</td><td>System size, parts, and labor</td></tr>
<tr><td>Replace the indoor or outdoor coil</td><td>$1,200 to $3,500+</td><td>System size, access, and ductwork changes</td></tr>
<tr><td>Full system replacement</td><td>$4,000 to $12,000+</td><td>Size, efficiency, permits, and ductwork</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The system is low on refrigerant, has ice that returns, or needs any work on the sealed circuit.</li>
<li>The breaker trips, the outdoor unit hums without starting, or you smell burning.</li>
<li>The capacitor, contactor, or motor needs testing with a meter and the right rating.</li>
<li>Water is entering the home from the air handler or the drain pan.</li>
<li>The system cools for a while and then loses cooling after a few hours.</li>
<li>The repair quote is more than about half the cost of a new system, or the unit is past its expected service life.</li>
</ul>
<p>A technician can test the capacitor, the contactor, the compressor, and the refrigerant circuit with the right tools, and can tell you whether the problem is a $150 fix or a $6,000 decision. That distinction is worth a diagnostic visit.</p>
""",
    "faqs": [
        ("Why is my AC running but not cooling?",
         "Usually a dirty filter, closed vents, a low refrigerant charge, a failing capacitor, or a compressor or coil problem. Change the filter, open the vents, and check the thermostat. If the air is still warm, stop guessing and let a technician test the system."),
        ("Can I top off the refrigerant myself?",
         "No. It requires gauges, training, and handling a regulated refrigerant, and adding charge without finding the leak does not fix the problem. A technician will find the leak, repair it, and charge the system to the manufacturer's spec."),
        ("Why is ice forming on my AC?",
         "Low airflow or low refrigerant. Turn the system off and let it thaw, change the filter, and open the vents. Ice that comes back means a refrigerant or airflow problem that needs a technician, and you should not chip at the coil."),
        ("How often should I service an AC?",
         "Once a year, ideally before cooling season, plus a filter change every one to three months. A tune-up before the first hot week catches a weak capacitor or a dirty coil before it becomes a no-cooling call."),
    ],
    "before": "Turn off the breaker and the outdoor disconnect before you open the unit, and test for power. Discharge or treat the capacitor as live. Do not crack refrigerant lines, add refrigerant from a can, or bypass a float switch or contactor. Stop if you smell burning or the breaker trips.",
    "cta_title": "Get an AC diagnosis before you replace the system",
    "cta_text": "Describe the symptom, the age of the unit, and whether it blows warm air, ice, or short cycles. A test tells you whether the fix is a capacitor, a leak, or a compressor, and whether replacement makes more sense.",
    "related": [
        ("How to Fix an AC That Blows Warm Air, Ices Up, or Cools", "page45_hvac-ac-repair.html"),
        ("Heat Pump Repair: Warm Air, Ice, and No Heat Fixes", "page31_hvac-heat-pump-repair.html"),
        ("How to Install a Thermostat: A Knoxville Homeowner Guide", "page35_hvac-thermostat-installation.html"),
        ("How Your HVAC System Works", "page09-hvac-system.html"),
        ("How to Repair a Furnace", "page36_hvac-furnace-repair.html"),
    ],
})

PAGES.append({
    "file": "page56_hvac-water-heater-repair.html",
    "url": "page56_hvac-water-heater-repair.html",
    "title": "How to Repair a Water Heater: Diagnosis and Repair Costs",
    "desc": "No hot water, a leak, or rumbling noise usually points to power, a failed element, sediment, or a valve. Check the simple causes and know when to call a pro.",
    "h1": "How to Repair a Water Heater",
    "crumb": "Water Heater Repair",
    "img": "img-water-heater.jpg",
    "alt": "A water heater with a clear access panel and a visible temperature and pressure relief valve",
    "answer": "Most water heater problems are power, a failed element or thermostat, sediment, or a leaking valve or fitting. Check the simple causes first, but stop before gas work, sealed electrical parts, or a tank that is leaking from the shell.",
    "body": """
<h2>Start with the symptom</h2>
<p>A water heater that does the wrong thing usually does one of a few things. Note whether the problem is no hot water at all, not enough hot water, a leak, a noise, or a smell. Those answers point to different parts, and they keep you from replacing a tank when a $30 element would do.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>No hot water at all, electric</td><td>Breaker, reset button, upper element, or upper thermostat</td><td>Breaker, reset, power at the unit</td></tr>
<tr><td>No hot water at all, gas</td><td>Pilot or ignition, gas supply, or a gas control problem</td><td>Pilot, gas valve, error code</td></tr>
<tr><td>Not enough hot water</td><td>Sediment, an undersized unit, or a failing lower element</td><td>Noise, run time, temperature setting</td></tr>
<tr><td>Water on the floor near the tank</td><td>Fitting, T&amp;P valve, drain valve, or the tank shell</td><td>Where the water is coming from</td></tr>
<tr><td>Rumbling or popping</td><td>Sediment building up on the bottom of the tank</td><td>Flush and listen after</td></tr>
<tr><td>Smell of rotten eggs in hot water only</td><td>Bacteria in the tank or a sulfur problem in the supply</td><td>Cold water test and a professional</td></tr>
<tr><td>Water drips from the T&amp;P valve</td><td>High pressure, a failed valve, or thermal expansion</td><td>Pressure and the valve itself</td></tr>
<tr><td>Discolored or smelly water</td><td>Sediment, a failing anode, or the tank lining</td><td>Cold water comparison and age</td></tr>
</table>

<h2>Safety before you open anything</h2>
<p>An electric water heater can hold 240 volts, and the elements and thermostats are inside a tank that is full of hot water. Turn off the breaker at the panel, not just the switch on the unit, and test at the unit with a non-contact tester before you remove a cover. The water is hot enough to scald, so let the tank cool before you drain it, and wear gloves and eye protection.</p>
<p>A gas water heater is a different job. Do not open the gas circuit, do not test for gas with a flame, and do not adjust the burner or the gas valve unless you are trained and licensed. If you smell gas, shut off the gas at the meter if you can do it safely, open a window, leave the house, and call the gas utility or the fire department.</p>
<p>The temperature and pressure relief valve is a safety device. Never cap it, plug it, or install another valve in its place. If it is leaking continuously, that is a call, not a part to tape. The tank is also heavy and full of water, so drain it before you move or lift anything, and get help if you have to move the unit.</p>

<h2>No hot water on an electric unit</h2>
<p>Check the breaker first. A water heater can have its own double-pole breaker, and one leg that is off can leave the unit with power but no heat. If the breaker is off, turn it fully off and then back on. If it trips again, stop; that is a fault, not a reset.</p>
<p>Look for the reset button, usually a small red button on the upper thermostat. It pops when the high-limit thermostat trips, often because a sticking element, a failed thermostat, or a thermostat that is not making contact. Reset it once. If it pops again shortly, the cause is the element or the thermostat, and resetting it will not fix the problem.</p>
<p>An electric heater usually has two elements and two thermostats. The upper thermostat controls the upper element and tells the lower element when to work. If the upper element or its thermostat fails, the heater may not heat at all. A failed lower element often shows as a tank that heats slowly or runs out of hot water faster than it should.</p>
<p>Power off, drain the tank if you are opening the element covers, and test the element and the thermostats with a multimeter. An element that reads open is failed and should be replaced with the same wattage and voltage. A thermostat that does not make contact at the right temperature is also a replace. Match the part to the model and the voltage, and do not install a higher-wattage element into a tank that is not rated for it.</p>

<h2>No hot water on a gas unit</h2>
<p>Check the pilot or the electronic ignition according to the manufacturer's instructions. A standing pilot that will not stay lit can mean a dirty pilot assembly, a bad thermocouple, or a draft problem. An electronic ignition unit may have an error code or a reset button; follow the label or the manual.</p>
<p>If the pilot lights but goes out, the thermocouple may be failing or the gas may not be reaching the burner. If the burner lights and then goes out, the flame sensor or the gas control may be the issue. Those are technician jobs, and a gas problem is not a place to experiment.</p>
<p>Confirm the gas supply is on and the valve at the unit is open. Check the flue and the draft: a blocked flue or a downdraft can put combustion gases into the room. If the flue is disconnected, blocked, or the room smells of exhaust, leave the area and call for service.</p>

<h2>Not enough hot water</h2>
<p>Sediment is the most common cause of a tank that used to last and now runs out. Hard water leaves minerals on the bottom of the tank, and the burner or element heats the sediment instead of the water. The tank feels full but the hot water is gone sooner. A flush can help, and it is worth doing on an older tank.</p>
<p>Check the first-hour rating against your household. A family of four with two showers, a dishwasher, and a load of laundry can use more hot water in an hour than a 40-gallon tank can supply, especially in winter. A larger tank, a tankless unit, or a point-of-use heater may be a better answer than a repair.</p>
<p>A broken dip tube can also cause a problem. The dip tube sends cold water to the bottom of the tank so it can be heated. If it breaks, cold water can mix into the hot side, and you may notice water that runs hot and then cold quickly. The fix is a new dip tube, and it is a part job on many models.</p>
<p>If the water is hot at the tap but the tank struggles, the heating element or the gas burner may be working at low output. A failing element, a partially blocked flue, or a gas control that is not delivering full output can all reduce recovery. A technician can test the elements and the gas input and tell you which one is the limit.</p>

<h2>Leaks: find the source before you shut everything off</h2>
<p>Water near the base can come from the cold inlet, the hot outlet, the T&amp;P valve, the drain valve, an element gasket, or the tank shell. Dry the area with a towel, then watch and listen. A drip that appears when the water heater runs may be a fitting or the T&amp;P. A drip that appears only when the water is used may be a supply line or a mixing valve problem.</p>
<p>Tighten a leaking fitting by a small amount, but do not over-tighten a plastic fitting or a tank connection. Replace a rubber washer or a supply line if it is the source. A leaking T&amp;P valve often needs a replacement valve, and that is a job that needs the right part and a safe drain.</p>
<p>Water inside the tank or a steady drip from the shell is a failed tank. A tank can be patched in a temporary way, but the steel is corroded and the leak will return. Plan a replacement, and keep the area dry and protected from slipping. If the leak is near electrical wiring, turn off the circuit and call.</p>

<h2>Noise, smell, and the flame</h2>
<p>Rumbling and popping are usually sediment. The water expands and contracts against the layer of minerals, and the noise is the tank working around them. Flushing the tank can reduce the noise and improve recovery. If the noise is a knocking or a banging from the pipes, that is a different problem, often a water hammer or a loose pipe.</p>
<p>A sulfur or rotten egg smell in the hot water only can come from bacteria in the tank or a problem in the cold water supply. A technician can test the cold water and the hot water and advise on treatment. A strong gas smell is an emergency, not a maintenance item.</p>
<p>On a gas unit, the burner flame should be mostly blue with maybe a small yellow tip. A flame that is mostly yellow, lazy, or lifting away from the burner can mean a dirty burner, a supply problem, or an air setting that needs adjustment. Do not adjust the gas air shutter yourself. Call a technician if the flame color is wrong or the burner is noisy.</p>

<h2>Flushing and annual maintenance</h2>
<p>Turn off the power at the breaker or the gas at the control, then shut off the cold water inlet. Attach a hose to the drain valve and run it to a safe drain. Open a hot tap in the house to let air into the tank, then open the drain valve and let it run until the water is clear. Close the drain, turn the cold inlet back on, and let the tank fill before you restore power or gas. Restoring power to a tank that is not full can burn out an electric element.</p>
<p>Flush once a year if your water is hard, and more often if the tank is old and noisy. Test the T&amp;P valve by lifting the lever briefly and letting it snap back. Water should flow and then stop. If it keeps dripping, the valve may need replacement. Replace the anode rod on the schedule in the manual, often every few years, to slow the corrosion that ends the tank's life.</p>
<p>Check the area around the unit for rust, moisture, and loose connections. A small leak caught early is a cheap repair. Keep the combustion air path clear on a gas unit, and do not store boxes or chemicals against the tank.</p>

<h2>What it costs to repair a water heater</h2>
<p>Prices are for a typical Knoxville job. Parts are often modest, and labor plus the water and drain time make up most of the cost. A tank replacement is the largest expense, and it is sometimes the right call on an old unit.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Replace a heating element</td><td>$150 to $450</td><td>Access, part, and whether both elements are bad</td></tr>
<tr><td>Replace a water heater thermostat</td><td>$150 to $500</td><td>Access and whether the element is replaced at the same time</td></tr>
<tr><td>Replace the T&amp;P valve</td><td>$200 to $600</td><td>Access, valve type, and whether the tank is drained</td></tr>
<tr><td>Replace a supply or drain fitting</td><td>$150 to $450</td><td>Access and whether the line must be cut</td></tr>
<tr><td>Flush the tank and check the anode</td><td>$150 to $400</td><td>Tank condition and access</td></tr>
<tr><td>Replace the anode rod</td><td>$200 to $600</td><td>Tank size, rod type, and whether it needs a break to reach</td></tr>
<tr><td>Replace the dip tube</td><td>$150 to $500</td><td>Model and whether the tank must be drained</td></tr>
<tr><td>Repair a gas valve or burner assembly</td><td>$400 to $1,200</td><td>Access, part, and gas safety testing</td></tr>
<tr><td>Replace a gas control valve</td><td>$400 to $1,000</td><td>Model and whether the whole control assembly is replaced</td></tr>
<tr><td>Replace the water heater expansion tank</td><td>$300 to $800</td><td>Size and whether the system needs a check valve</td></tr>
<tr><td>Replace the tank with a new electric unit</td><td>$800 to $2,000</td><td>Size, efficiency, permits, and disposal</td></tr>
<tr><td>Replace the tank with a new gas unit</td><td>$1,000 to $2,500+</td><td>Size, venting, gas work, and disposal</td></tr>
<tr><td>Tankless installation</td><td>$1,500 to $3,500+</td><td>Fuel type, size, venting, and electrical work</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The unit is gas, or the problem is in the gas line, the gas control, or the burner.</li>
<li>You smell gas, see a large leak, or the T&amp;P valve is discharging steadily.</li>
<li>The tank is leaking from the shell, or the floor around it is soft or stained.</li>
<li>The breaker trips or the unit will not power on after the breaker is reset.</li>
<li>The repair estimate is more than half the cost of a new tank, or the unit is at the end of its expected life.</li>
<li>You need a permit, a gas connection, or a replacement that must be vented and sized for the house.</li>
</ul>
<p>A technician can test the elements, the thermostats, the gas components, and the tank, and can tell you whether a $200 part will fix it or whether a $1,500 tank is the honest answer. That call is worth making when the water is the household's main hot water source.</p>
""",
    "faqs": [
        ("Why is my water heater not heating?",
         "Check the breaker and the reset button first. On an electric unit, a failed upper element or thermostat is common. On a gas unit, the pilot or ignition, the gas supply, or the flame sensor may be the cause, and that is a technician job."),
        ("How do I know if the problem is sediment?",
         "Rumbling or popping noise, reduced hot water, and a flush that improves the problem are good signs. Sediment builds on the bottom of the tank and can be flushed, but heavy buildup may need professional cleaning or a replacement."),
        ("Can I replace the heating element myself?",
         "Often yes on an electric unit if you can reach it, turn off the breaker, and match the exact part. Drain the tank, test the old element, and install the same wattage and voltage. Gas units and sealed electrical parts need a technician."),
        ("When should a water heater be replaced?",
         "Replace it when it leaks from the tank, when the repair costs more than about half of a new unit, or when it is past its expected service life and the components are no longer available. A professional tankless install may make sense if you need more hot water."),
    ],
    "before": "Turn off the breaker or the gas before you open the unit, and let the water cool. Test for power, and never cap or plug the T&amp;P valve. Do not open the gas circuit, adjust the burner, or work on a tank that is leaking from the shell. If you smell gas, leave the house and call the gas utility.",
    "cta_title": "Get a water heater diagnosis before you replace the tank",
    "cta_text": "Describe the symptom, the age of the unit, and whether it is electric or gas. A test tells you whether the fix is an element, a valve, or a tank, and whether a new unit makes more sense.",
    "related": [
        ("Fix a Water Heater That Makes Noise, Leaks, or Runs Out", "page61_hvac-water-heater-repair.html"),
        ("How to Repair a Boiler: Pressure, Ignition, and No Heat", "page27_hvac-boiler-repair.html"),
        ("How to Install a Thermostat: A Knoxville Homeowner Guide", "page35_hvac-thermostat-installation.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page242_toilet-toilet-repair.html",
    "url": "page242_toilet-toilet-repair.html",
    "title": "How to Repair a Toilet: Flappers, Fill Valves, and Wax Rings",
    "desc": "A running toilet, a weak flush, or water at the base usually points to the flapper, fill valve, or wax ring. Check those parts and know when to call a plumber.",
    "h1": "How to Repair a Toilet",
    "crumb": "Toilet Repair",
    "img": "img-toilet.jpg",
    "alt": "A bathroom toilet with the tank lid removed and the internal fill valve visible",
    "answer": "Most toilet problems are the flapper, the chain, the fill valve, or a loose connection. Start with those parts, replace what is worn, and stop before a wax ring job, a cracked bowl, or a supply line that will not shut off.",
    "body": """
<h2>Start with the symptom</h2>
<p>Toilets fail in a few recognizable ways. A toilet that runs, one that flushes weakly, one that leaks at the base, and one that leaks under the tank are different problems, and the fix is different for each. Write down what you hear and where the water appears. That keeps you from replacing a whole toilet when a flapper is the answer.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Runs constantly</td><td>Worn or misaligned flapper, a chain that is too long, or a fill valve that will not shut off</td><td>Flapper seal, chain, supply</td></tr>
<tr><td>Flushes weakly</td><td>Clogged rim jets, a partial clog, or a flapper that does not seal</td><td>Rim jets, auger, flapper</td></tr>
<tr><td>Water at the base</td><td>Loose tank bolts, a bad wax ring, or a supply line problem</td><td>Dry the floor, watch the tank bolts</td></tr>
<tr><td>Water under the tank</td><td>Supply line, tank bolts, or an internal gasket</td><td>Supply, bolts, tank seams</td></tr>
<tr><td>Hisses or runs when not in use</td><td>Fill valve or a slow flapper leak</td><td>Supply, flapper, dye test</td></tr>
<tr><td>Clogs often</td><td>Low-flow trapway, a clog, or too little water in the tank</td><td>Auger, water level, flush volume</td></tr>
<tr><td>Cracked bowl or tank</td><td>Structural damage, impact, or age</td><td>Stop using it and call a plumber</td></tr>
<tr><td>Water on the floor outside the toilet</td><td>Supply line, shutoff valve, or a leak behind the wall</td><td>Shut off the supply and trace it</td></tr>
</table>

<h2>Tools and parts</h2>
<p>Keep the job simple. You need an adjustable wrench, a screwdriver or two, a sponge, a bucket, old towels, and gloves. A channel-lock pliers helps with supply lines and closet bolts, and a toilet auger is the right tool for a clog in the trapway. A putty knife and a new wax ring are needed only for a base leak that requires pulling the toilet.</p>
<p>For a flapper, take the old one to the store or measure the seat and the height. Flapper sizes are not universal, and a universal kit can work if it matches the flush valve and the chain attachments. For a fill valve, the model and the tank dimensions matter, and most kits include the gasket and the refill tube. Have the old parts in hand before you buy.</p>

<h2>A running toilet</h2>
<p>A toilet that runs is usually a flapper that is not sealing. Put a few drops of food coloring in the tank and wait fifteen to thirty minutes without flushing. If color appears in the bowl, water is leaking past the flapper. That is the fastest test you have, and it costs nothing.</p>
<p>Check the chain first. It should have about half an inch of slack at the bottom of its travel. Too tight and the flapper cannot seat; too loose or tangled and it may lift the flapper or jam. Rehook the chain and test. If the flapper sits crooked, the seat may be dirty or the flapper may be warped.</p>
<p>Clean the seat with a cloth and a little vinegar if there is mineral buildup, and rinse it. Do not scratch the surface. If the flapper is hard, cracked, or has a ridge that will not flatten, replace it. A flapper that has been in service for years often fails because the rubber hardens, and a new one fixes the running in most cases.</p>
<p>If the flapper seals and the toilet still runs, look at the fill valve. It should shut off completely when the tank reaches the fill line. A fill valve that hisses or drips can be adjusted or replaced. Check the water level against the marked line on the overflow tube; if the level is too high, water can trickle into the overflow and keep running.</p>

<h2>A weak flush</h2>
<p>A weak flush is often a maintenance issue. The rim jets, the holes under the rim that direct water into the bowl, can clog with hard water and toilet paper. Use a small mirror, a stiff wire, and a brush to clear them, or soak the area with vinegar and let it sit. Flush afterward and watch the first few seconds of the flush.</p>
<p>A clog in the trapway can also reduce flush power. Use a toilet auger rather than a plunger alone. The auger reaches the trapway and can clear a plug without hammering the wax seal. Do not use a plunger with excessive force on a toilet that has a loose base, and do not use chemical drain cleaners if you plan to use a auger right away.</p>
<p>Check the flapper seal and the water level. A flapper that leaks down during the flush can leave the bowl with less water, and a tank that fills too low produces a weaker flush. Adjust the float or the fill valve so the water reaches the marked level. If the flush is still weak after those checks, the bowl or the trapway may need a professional inspection.</p>

<h2>Water at the base</h2>
<p>Water at the base of the toilet usually means the seal between the toilet and the floor is not holding, or a bolt or supply line is loose. Shut off the supply valve and flush to drain the tank. Dry the floor and the base, then watch where the water reappears.</p>
<p>Tighten the closet bolts gently, alternating sides, and only as much as the porcelain needs. Overtightening can crack the base. If the toilet rocks, the wax ring is likely the problem, and the fix is a new wax ring. That means removing the toilet, cleaning the flange, setting a new ring, and resetting the bolts. It is a doable job, but it is more work than a flapper, and a poor seal can leak again.</p>
<p>Check the supply line and the shutoff valve while the tank is open. A braided supply line that bulges or a shutoff that will not close can leak quietly. Replace a supply line that is old or corroded, and use the correct connection for the valve. If the shutoff valve is stuck, do not force it; call a plumber.</p>

<h2>Step by step: replace a flapper</h2>
<ol>
<li>Turn off the water supply at the valve behind the toilet and flush to empty the tank.</li>
<li>Sponge out the remaining water so the tank is not full of debris.</li>
<li>Lift the lid and set it somewhere safe, flat, and out of the way.</li>
<li>Unhook the chain from the flush lever, and remove the old flapper from the flush valve.</li>
<li>Match the new flapper to the seat size, the height, and the chain or lever attachments.</li>
<li>Install the new flapper, attach the chain with about half an inch of slack, and test the seal.</li>
<li>Turn the water on slowly and let the tank fill. Check for leaks at the supply and the base.</li>
<li>Flush several times and watch for a running toilet or a weak flush.</li>
</ol>

<h2>Step by step: replace a fill valve</h2>
<ol>
<li>Turn off the supply, flush, and sponge out the tank so it is nearly empty.</li>
<li>Disconnect the water supply and the refill tube, and put a towel under the connections.</li>
<li>Remove the old fill valve from the bottom of the tank, and clean the area.</li>
<li>Install the new valve with its new gasket, and set the height so the top sits above the overflow.</li>
<li>Connect the refill tube to the overflow without letting it drop into the tank.</li>
<li>Turn the water on slowly, check for leaks, and adjust the water level to the marked line.</li>
<li>Flush a few times and listen for hissing or a valve that will not shut off.</li>
</ol>

<h2>What it costs to repair a toilet</h2>
<p>Prices are for a typical Knoxville job. Parts are often cheap, and the diagnostic visit plus labor is the real cost. A flapper is a small repair; a wax ring or a toilet replacement is a much bigger job.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Replace a flapper</td><td>$100 to $300</td><td>Part cost and whether the fill valve is also adjusted</td></tr>
<tr><td>Replace a fill valve</td><td>$150 to $400</td><td>Access, part, and whether the supply line is replaced</td></tr>
<tr><td>Clear a clog with an auger</td><td>$100 to $300</td><td>Clog location and whether the trap needs snaking</td></tr>
<tr><td>Clean the rim jets and flush components</td><td>$100 to $250</td><td>Hard water and how much cleaning is needed</td></tr>
<tr><td>Replace tank bolts and a supply line</td><td>$150 to $400</td><td>Access and whether the shutoff is replaced</td></tr>
<tr><td>Replace a wax ring</td><td>$250 to $700</td><td>Toilet removal, flange condition, and whether a new ring is needed</td></tr>
<tr><td>Replace the shutoff valve</td><td>$250 to $800</td><td>Access, valve type, and whether the line must be cut</td></tr>
<tr><td>Repair a trapway or drain issue</td><td>$400 to $1,500</td><td>Location and whether the line must be opened</td></tr>
<tr><td>Replace a broken bowl or tank</td><td>$400 to $1,200</td><td>Model, removal, and disposal</td></tr>
<tr><td>Install a new toilet</td><td>$300 to $1,200</td><td>Removal, plumbing, and the type of toilet</td></tr>
<tr><td>Replace a toilet with new plumbing</td><td>$400 to $1,800</td><td>Floor, flange, and any rough-in changes</td></tr>
<tr><td>Emergency call after hours</td><td>$250 to $600</td><td>Time, access, and the extent of the leak</td></tr>
<tr><td>Diagnostic and repair plan</td><td>$100 to $250</td><td>Whether the quote is applied to the repair</td></tr>
</table>

<h2>When to call a plumber</h2>
<ul>
<li>Water is under the base, the floor is soft, or the toilet rocks and will not seal.</li>
<li>The bowl or the tank is cracked, or the leak is coming from the tank seam.</li>
<li>The shutoff valve will not close, or the supply line is corroded.</li>
<li>The clog keeps returning after an auger, or the flush is weak after cleaning and adjusting.</li>
<li>The repair estimate is more than the cost of a new toilet, or the unit is old and inefficient.</li>
<li>You need a permit, a new rough-in, or a replacement that must be tied into the drain.</li>
</ul>
<p>A plumber can replace a wax ring, a valve, or the toilet itself, and can test the supply and the drain. That is worth the call when the leak is at the seal or when the repair is close to the price of a new toilet, especially if the water is damaging the floor or the subfloor.</p>
""",
    "faqs": [
        ("Why does my toilet keep running?",
         "Usually a worn flapper, a chain that is too long or tangled, or a fill valve that will not shut off. Do the dye test first, check the chain, and replace the flapper if it does not seal."),
        ("How do I know if my flapper needs replacing?",
         "If it is warped, hard, cracked, or has mineral buildup that keeps it from seating, replace it. A new flapper is inexpensive and fixes most running toilets."),
        ("Can I fix a leak at the base myself?",
         "Sometimes the bolts or the supply line are the cause, but a failing wax ring usually means the toilet has to come off. If the floor is soft or the toilet rocks, call a plumber before the leak spreads."),
        ("Why is my flush weak?",
         "Check the rim jets, the flapper seal, and the water level. A clog in the trapway needs an auger. If the flush is still weak after those checks, the bowl or the vent may need a professional look."),
    ],
    "before": "Turn off the supply and flush before you open the tank, and keep the lid from cracking on a hard floor. Do not overtighten the closet bolts or the supply connections, and do not force a stuck shutoff valve. Stop if the bowl or tank is cracked or the floor is soft.",
    "cta_title": "Get a toilet repair quote before you replace the toilet",
    "cta_text": "Describe the symptom, the age of the toilet, and whether the water is at the base, under the tank, or just running. A test tells you whether a flapper, a wax ring, or a new toilet is the right call.",
    "related": [
        ("Toilet Repair Guide: Diagnose the Problem Before You Buy", "page254_toilet-toilet-repair-guide.html"),
        ("How Much Does Toilet Repair Cost in 2026? in Knoxville", "page256_toilet-toilet-repair-cost.html"),
        ("Toilet Repair Services: When a Plumber Pays Off in Knoxville", "page258_toilet-toilet-repair-services.html"),
        ("Toilet Checklist: What to Inspect Before You Start", "page250_toilet-toilet-repair-checklist.html"),
        ("Toilet Repair Tips: Habits That Save Water and Avoid Calls", "page246_toilet-toilet-repair-tips.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        if not (50 <= len(p["title"]) <= 60):
            print("TITLE LENGTH", len(p["title"]), p["title"])
        if not (150 <= len(p["desc"]) <= 160):
            print("DESC LENGTH", len(p["desc"]), p["desc"])
        if "—" in p["body"] or "—" in p["title"] or "—" in p["desc"]:
            print("EM DASH IN", p["file"])
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, "title", len(p["title"]), "desc", len(p["desc"]))
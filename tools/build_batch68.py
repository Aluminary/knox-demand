"""Batch 68: finish the pool, mobile, and boiler stubs.

Each page is rewritten as a full article from its own notes: one image, four
FAQs, a 14-row cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page54_pool-pool-repair.html",
    "url": "page54_pool-pool-repair.html",
    "title": "How to Repair a Pool: Pumps, Leaks, and Heater Problems",
    "desc": "A pool that loses water, pressure, or heat usually needs the pump, filter, valves, and fittings checked first. Costs, diagnosis, and repair limits included.",
    "h1": "How to Repair a Pool",
    "crumb": "Pool Repair",
    "img": "img-swimming-pool.jpg",
    "alt": "An inground pool with a clear water surface and a skimmer basket visible at the pool edge",
    "answer": "Most pool problems are circulation, pressure, or water level. Check the pump, filter, valves, and leaks first; chemical and structural work needs a professional.",
    "body": """
<h2>Start with the symptom, not the part</h2>
<p>Write down what the equipment does, when it does it, and what changed. A pump that runs but moves no water is a different job from a pump that does not run at all. A leak that appears only after the pump starts points to the equipment side. A drop of a few inches over a week points to the shell, the liner, or a pressure-side fitting.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Pump runs, no water flow</td><td>Air in the system, closed valve, or a clogged basket</td><td>Water level, valves, strainer basket</td></tr>
<tr><td>Pump loses prime within minutes</td><td>Suction air leak or a worn seal</td><td>Lid gasket, unions, pump seal</td></tr>
<tr><td>Water level drops daily</td><td>Leak in the shell, liner, or plumbing</td><td>Mark the level, pump off and on</td></tr>
<tr><td>Pump is loud or vibrating</td><td>Clogged impeller, worn bearings, or a loose mount</td><td>Basket, impeller, mount bolts</td></tr>
<tr><td>Heater will not heat</td><td>Low flow, airflow, or a failed element or igniter</td><td>Flow switch, bypass valves, error code</td></tr>
<tr><td>Water near the equipment</td><td>Leak at a union, valve, or housing</td><td>Dry the area and watch where it returns</td></tr>
<tr><td>Filter pressure climbs fast</td><td>Dirty media or a blockage downstream</td><td>Clean or backwash, then recheck in a day</td></tr>
</table>

<h2>Safety before you open anything</h2>
<p>The pump circuit is usually a dedicated breaker. Turn it off at the panel and, if the panel allows, lock it or tape it so nobody turns it back on while you work. Test at the pump with a non-contact tester before you touch a terminal. A pump capacitor can hold a charge after the power is off, so treat the motor as live until you have discharged it or the technician has.</p>
<p>The filter housing holds water pressure even when the pump is off. Close the valves on both sides and relieve the pressure before you loosen a housing cover. Never stand over an open filter, and never loosen a clamp while the system is pressurised. A burst housing can spray water and debris at face height.</p>
<p>Pool chemicals are a different hazard. Never mix chlorine and acid, and never add them to each other. Add chemicals with the pump running so the water circulates, and follow the label order and the dose. Store them dry and separated, and keep them out of reach of children and pets. If a chemical gets on skin or in the eyes, rinse with water for the time the label says and call poison control if the label directs it.</p>
<p>Do not work alone in a pump room that is below grade or has a loose cover. If the equipment pad is wet, keep the panel cover closed and call an electrician or a pool tech before you reach for anything.</p>

<h2>Fix a pump that loses prime</h2>
<p>Priming is about removing air and getting water into the pump. Check the water level in the skimmer and the main drain. A level too low can pull air through the skimmer opening. Open the valves that feed the pump, and make sure the strainer basket is seated and not cracked.</p>
<p>Open the air bleed valve on the pump housing if it has one. Run the pump and let water sputter from the valve until it runs steady, then close the valve. If the pump still loses prime, look for air on the suction side. A loose union, a bad O-ring, or a cracked lid gasket can pull air. Tighten or replace the gasket, and check the pump seal.</p>
<p>A clogged basket is common after a storm or a long stretch without cleaning. Turn off the pump, remove the basket, rinse it, and check the impeller behind it for leaves or grit. Do not reach into the pump housing with the power on.</p>
<p>If the pump hums but does not move water, the problem may be the impeller, the coupling, or a lock rotor. A pump that hums and does not start can have a bad capacitor or a seized motor. That is a parts-and-diagnosis job, and a motor that is burned out usually needs replacement rather than repair.</p>

<h2>Find a leak before you repair it</h2>
<p>Mark the water level with a pencil or a piece of tape and check it after 24 hours with the pump off. Then check it with the pump running. A drop that happens only when the pump runs may be a return fitting or a plumbing leak. A drop that happens in both conditions may be evaporation, but a large drop still needs a closer look.</p>
<p>Look for wet spots, scale, or green algae around the equipment pad, the return fittings, and the steps. Follow the water back to its source. A dye test near a fitting can show movement. For a shell or liner leak, a pressure test or a leak detection service is more reliable than guessing.</p>
<p>Do not patch a leak in the shell before you know where it is. A patch can move, and the leak can travel along the wall. If the leak is underground or in the slab, call a pool tech with the right equipment. Patching a visible liner puncture is a different job from finding a leak in the structure.</p>
<p>A useful rule: if the water level drops while the pump is off but stays stable while it runs, suspect the plumbing or a fitting. If it drops in both conditions, suspect evaporation, a shell leak, or a refill issue. That narrowing saves a service call.</p>

<h2>Repair a vinyl liner or plaster surface</h2>
<p>A small puncture in a vinyl liner can often be patched with a peel-and-stick patch or a patch kit. Clean and dry the area, round the corners of the patch, and press it down firmly. Let it cure as the instructions say, and keep the pool out of the repaired area for the recommended time.</p>
<p>A tear along a seam or a large hole usually needs a professional. Plaster that has popped or delaminated can be patched with a plaster repair product, but widespread cracking means the surface is failing. A liner that has shrunk or torn at the seams is a replacement job in most cases.</p>
<p>Check the water level and the equipment while the repair cures. A liner repair will not hold if the water is under the right pressure against a broken fitting. Fix the fitting first if the leak is coming from the plumbing.</p>
<p>Winterizing changes the sequence. Drain the equipment and the lines as the manual says, blow out the lines with air, and protect the pump and heater from freezing. A cover that is too tight or left on during a thaw can trap water and cause damage, so follow the cover instructions for your climate.</p>

<h2>Troubleshoot a pool heater</h2>
<p>A heater that will not heat often has a flow problem before it has a heating problem. Check the flow switch, the bypass valves, and the filter. A dirty filter or a clogged diffuser can reduce flow. Make sure the heater is set to the right mode and that the water is within the operating range.</p>
<p>Electric heaters use elements and a thermostat. Gas heaters use a burner, a heat exchanger, and a control system. Do not open the gas side of the heater. If you smell gas, shut off the supply and call the gas utility or a qualified technician. A heater that trips its breaker or shows an error code may need a service call.</p>
<p>Check the airflow on a gas heater and the venting. A blocked vent or a dirty heat exchanger can be a safety issue. If the heater works for a few minutes and then shuts down, a high-limit switch or a sensor may be tripping. That is a diagnostic job for a pool tech.</p>
<p>Heater sizing matters when you replace a part. A heater that is too small for the pool volume will run long and cost more to operate. A heater that is oversized can short cycle and wear faster. Match the replacement to the pool's gallonage and the existing venting.</p>

<h2>Keep the water balanced between services</h2>
<p>Test the water at least once a week during the swim season and after heavy rain. Check total alkalinity, pH, calcium hardness, and the sanitizer level, and adjust in that order. Alkalinity stabilises pH, pH keeps the sanitizer working and the plaster safe, and hardness protects the plaster and the equipment.</p>
<p>Do not shock the pool and add an acid at the same time, and do not mix different chemicals in the same bucket. Add each one separately, with the pump running, and let the water circulate before the next addition. Read the pool volume from the manual or the builder's specs before you dose anything.</p>
<p>If the water is cloudy, test the sanitizer and the chlorine level first. A low sanitizer level lets algae grow, and a high pH or low alkalinity can make the water look dull even when the sanitizer is present. A shock treatment is not a substitute for fixing a circulation problem, and it will not clear water that has a source of contamination.</p>

<h2>What it costs to repair a pool</h2>
<p>Prices are for a typical Knoxville job. Access, pool size, and whether the leak is in the equipment or the structure move the price more than the parts alone. A pump replacement is a normal repair; a slab leak is a different project.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnose a circulation or pressure problem</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Clean or replace the strainer basket</td><td>$0 to $150</td><td>Whether the basket or the gasket is the issue</td></tr>
<tr><td>Replace a pump motor or pump</td><td>$400 to $1,500</td><td>Pump type, horsepower, and access</td></tr>
<tr><td>Replace a filter or filter media</td><td>$150 to $1,200</td><td>Filter type and whether the housing is reused</td></tr>
<tr><td>Backwash or clean the filter system</td><td>$100 to $400</td><td>System type and how clogged it is</td></tr>
<tr><td>Repair a valve or replace a stuck valve</td><td>$150 to $600</td><td>Valve type and access</td></tr>
<tr><td>Fix a visible liner puncture</td><td>$150 to $600</td><td>Patch type and size of the repair</td></tr>
<tr><td>Replace a vinyl liner</td><td>$2,500 to $7,000</td><td>Pool size, removal, and equipment work</td></tr>
<tr><td>Plaster repair or patch</td><td>$400 to $2,000</td><td>Area and whether the surface is failing</td></tr>
<tr><td>Leak detection and pressure test</td><td>$300 to $1,000</td><td>Access and how many zones are tested</td></tr>
<tr><td>Repair a slab or underground leak</td><td>$800 to $3,500</td><td>Location, depth, and patching method</td></tr>
<tr><td>Service or replace a pool heater</td><td>$500 to $2,500</td><td>Gas or electric, access, and part availability</td></tr>
<tr><td>Winterize and close the pool</td><td>$150 to $600</td><td>Equipment count and whether you DIY it</td></tr>
<tr><td>Replace a pool pump with a variable-speed unit</td><td>$1,200 to $3,000</td><td>Size, controls, and whether the old pump is reused</td></tr>
</table>

<h2>When to call a pool technician</h2>
<ul>
<li>The water level drops steadily and you cannot find the source after a careful check.</li>
<li>The pump loses prime repeatedly, hums without starting, or trips its breaker.</li>
<li>You see water where water should not be, or the equipment pad is wet.</li>
<li>The heater errors out repeatedly or the gas side needs service.</li>
<li>Chemicals will not hold and the water keeps clouding or growing algae.</li>
<li>The repair needs a pressure test, a slab opening, or a liner replacement.</li>
</ul>
<p>A pool tech can test the flow, pressurise the lines, and isolate a leak with the right equipment. That is worth the call when the water is disappearing, when the pump is unreliable, or when the cost of a wrong guess is another service visit.</p>
""",
    "faqs": [
        ("Why is my pool not circulating?",
         "Often a clogged basket, a closed valve, a low water level, or a pump that is not powered. Check those before you assume the pump is bad. A pump that runs but does not prime usually has air on the suction side."),
        ("How do I know if the filter needs cleaning?",
         "Pressure rises above the normal range for your filter or flow drops at the returns. Clean or backwash per the manual, then recheck. A filter that clogs within days usually has a blockage or a circulation problem behind it."),
        ("Why is my pool losing water?",
         "Evaporation, a leak in the pool, or a leak in the equipment can all do it. Mark the level, check it with the pump off and on, and look for wet spots or scale at the fittings. A large or steady drop needs a pressure test."),
        ("Can I fix a leak myself?",
         "A small fitting leak or a visible liner puncture is often a reasonable DIY repair. A structural, slab, or underground leak needs a professional with a pressure test or detection equipment. Guessing at a shell leak usually makes it worse."),
    ],
    "before": "Turn off the pump breaker and test before you touch the motor. Close the filter valves and relieve pressure before opening a housing. Never mix chemicals, and do not reach into a pressurised filter. Stop if the equipment pad is wet, the pump smells hot, or you cannot find the leak.",
    "cta_title": "Get a pool repair quote before you replace the pump",
    "cta_text": "Describe the symptom, the pump type, and how the water level has changed. A clear diagnosis tells you whether the job is a valve, a filter, a leak, or a pump.",
    "related": [
        ("Fix a Pool Pump, Leak, or Heater Problem", "page60_pool-pool-repairs.html"),
        ("Pool Checklist: What to Inspect Before You Start", "page62_pool-pool-repair-checklist.html"),
        ("How Much Does Pool Repair Cost in 2026? (Real Ranges)", "page68_pool-pool-repair-cost.html"),
        ("Pool Tips: 10 Things Homeowners Get Wrong in Knoxville", "page58_pool-pool-repair-tips.html"),
        ("Pool Services: What to Expect and How to Choose", "page70_pool-pool-repair-services.html"),
    ],
})

PAGES.append({
    "file": "page264_mobile-mobile-repair.html",
    "url": "page264_mobile-mobile-repair.html",
    "title": "How to Repair a Phone: Battery, Screen, and Charging Ports",
    "desc": "A phone that will not charge, will not hold a charge, or has a dead screen usually starts with the battery, the port, or the cable. Costs and limits included.",
    "h1": "How to Repair a Mobile Device",
    "crumb": "Mobile Device Repair",
    "img": "img-mobile-phone.jpg",
    "alt": "A smartphone lying on a table with its screen off and a charging cable nearby",
    "answer": "Most mobile issues are battery, charging port, screen, or water damage. Back up first; battery and screen work is often DIY-friendly, but board-level repair needs a pro.",
    "body": """
<h2>Start with the problem</h2>
<p>Note the exact symptom and when it started. A phone that will not charge is different from one that charges slowly or stops charging when it moves. A screen that has a black spot is different from a screen that is unresponsive. Write down the model number and the storage you have, because parts and options vary a lot by model.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Will not charge at all</td><td>Port lint or damage, a bad cable, or a charging circuit</td><td>Another cable, adapter, and a clean port</td></tr>
<tr><td>Charges slowly or stops</td><td>Port wear, a failing battery, or a power management issue</td><td>Cable, charger wattage, and battery health</td></tr>
<tr><td>Battery drains fast or shuts down</td><td>Battery wear, a background app, or a failing cell</td><td>Battery health, screen-on time, and a safe mode test</td></tr>
<tr><td>Screen is black but the phone sounds on</td><td>Display connector, a damaged screen, or a software state</td><td>Force restart and a different audio output</td></tr>
<tr><td>Touch works in places only</td><td>Screen damage, a bad connector, or a moisture-triggered touch issue</td><td>Clean the screen and check for moisture</td></tr>
<tr><td>Wet or was dropped in water</td><td>Corrosion, a shorted connector, or a swollen battery</td><td>Power off, do not charge, and get it evaluated</td></tr>
<tr><td>Overheats or the battery swells</td><td>Battery fault or a charging problem</td><td>Stop charging and keep it away from flammable items</td></tr>
</table>

<h2>Back up the device before you open it</h2>
<p>A screen or battery repair can go wrong, and a phone that is already fragile may not survive a second opening. Back up to the cloud or a computer before you start, and confirm the backup finishes. Turn off the device, and note the passcode and any activation requirements so you can get back in afterward.</p>
<p>If the phone is under a warranty or an insurance plan, check the terms before you open it. Many plans exclude damage that a repair shop can show was self-inflicted. If the phone is paid off and the repair costs more than a replacement, the math may favor a new device.</p>
<p>Use the right tools for the model. A plastic pry tool, the correct screwdrivers, and a suction cup are common. Metal picks and knives can puncture a battery, and a punctured battery is a fire risk. Work on a clean, well-lit surface, and keep small screws in a tray or a magnetic mat.</p>

<h2>Battery problems that look like other faults</h2>
<p>A worn battery often looks like a phone that is fine until it is not. Symptoms include a battery percentage that jumps, a shutdown at 20 or 30 percent, and a phone that gets warm during normal use. Check the battery health setting if the phone has one, and compare the screen-on time with what you expect.</p>
<p>Background apps can drain a phone quickly. A safe mode test or a factory reset can tell you whether the problem is software. If the phone still drains fast with only the basics running, the battery or the charging circuit is the more likely cause.</p>
<p>A swollen battery is a stop condition. If the back cover is lifting, the screen is bulging, or the phone is warm without use, stop charging and stop using it. Move it to a non-flammable surface away from anything that can catch, and take it to a repair shop or a battery recycling point. Do not puncture it or press it flat.</p>
<p>Replacing a battery is often the best value repair on an older phone. The work is modest on many models, but the adhesive and the connector order vary, and a rushed job can damage the screen or the waterproof seal.</p>

<h2>Charging port and cable problems</h2>
<p>Lint and pocket grit pack into a charging port and block the connection. Inspect the port with a light, and clean it gently with a plastic tool or a compressed-air short burst. Never use a metal pin, and do not scrape the connector contacts.</p>
<p>Try another cable and another adapter before you blame the phone. A cable that charges one device and not another is a cable problem. Check the charger's wattage against what the phone supports, and avoid a cheap charger that does not negotiate the correct power.</p>
<p>If the phone charges only when it is held at a certain angle, the port or the board connection is the issue. A technician can test the port and the flex cable. On some models the port is a separate part; on others it sits on the main board, which changes the cost and the repair risk.</p>
<p>Wireless charging can still work when a wired port does not. That is a useful temporary fix, but it does not tell you whether the port or the charging circuit is broken. If the phone gets hot while wireless charging, stop and check the battery and the case.</p>

<h2>Screen, touch, and connector repairs</h2>
<p>A cracked glass panel with a working touch layer may be repairable by replacing only the glass, depending on the model. Many phones need the whole assembly, including the display and the touch layer, replaced as one unit. Check the parts list for your exact model before you buy anything.</p>
<p>Disconnect the battery before you work on the display connector. A live connector can short and damage the board. Reassemble in reverse order, and test the touch, the camera, the speakers, and the charging before you seal the device.</p>
<p>After a screen replacement, check the proximity sensor, the auto-brightness, and the fingerprint or face unlock. A misaligned sensor can make the screen stay on or fail to wake. Some models need a calibration step or a software setting to fully restore behavior.</p>
<p>Water resistance is not a guarantee after a repair. A resealed phone may be more water resistant than an open one, but the rating is not a promise. Keep a repaired phone out of water unless the maker says otherwise.</p>

<h2>Water damage: stop charging and get it evaluated</h2>
<p>Power the phone off if it is still on, and do not charge it. Do not put it in rice as a plan, and do not use heat or a hair dryer. Rice does not remove the corrosion inside, and heat can make the damage worse.</p>
<p>Remove the case and any accessory that traps moisture. If the phone has a SIM tray, the maker's guidance often says to power it off and let it dry. A professional can open the device, clean the corrosion, and replace damaged parts, but water damage is unpredictable and some phones are not worth saving.</p>
<p>If the phone was dropped in salt water or a chlorinated pool, rinse it with fresh water only if the maker's instructions say to do so, and get it evaluated quickly. Corrosion keeps working after the phone dries, so a day of waiting can change the outcome.</p>

<h2>Repair or replace: the math that matters</h2>
<p>Add the repair cost to the value of the data and the age of the phone. A $120 battery on a phone you use daily is usually worth it. A $400 screen on a three-year-old phone may be close to the price of a new device with a warranty.</p>
<p>Check whether the part is available and whether the shop uses an original or a compatible part. A cheap part can work for a year and fail the next. Ask about the warranty on the repair, and get the quote in writing before work starts.</p>

<h2>What it costs to repair a phone</h2>
<p>Prices are for a typical Knoxville repair and vary by model. A battery is usually the cheapest real repair, while a screen, a charging port on the main board, or a water-damaged phone can cost more than the phone is worth.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnose a phone that will not turn on</td><td>$50 to $150</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Replace the battery</td><td>$50 to $150</td><td>Model and whether the screen must come apart</td></tr>
<tr><td>Replace the charging port</td><td>$100 to $350</td><td>Model and whether the port is on the board</td></tr>
<tr><td>Replace the screen assembly</td><td>$120 to $450</td><td>Model, glass-only vs full assembly, and part quality</td></tr>
<tr><td>Replace the charging flex cable</td><td>$150 to $400</td><td>Model and whether the port is separate</td></tr>
<tr><td>Repair a water-damaged phone</td><td>$150 to $600</td><td>Extent of corrosion and which parts are needed</td></tr>
<tr><td>Replace the rear glass</td><td>$100 to $350</td><td>Model and whether the battery must be removed</td></tr>
<tr><td>Replace the camera module</td><td>$100 to $300</td><td>Model and whether the lens is separate</td></tr>
<tr><td>Replace the charging board or power circuit</td><td>$200 to $600</td><td>Board-level access and model difficulty</td></tr>
<tr><td>Replace the speaker or microphone</td><td>$80 to $250</td><td>Model and whether the seal is reused</td></tr>
<tr><td>Repair a swollen battery</td><td>$100 to $300</td><td>Removal risk and whether other parts are damaged</td></tr>
<tr><td>Reassemble and test after repair</td><td>$50 to $150</td><td>Whether the shop includes testing in the quote</td></tr>
<tr><td>Data recovery from a phone that will not turn on</td><td>$300 to $1,000+</td><td>Storage type and whether the board is intact</td></tr>
<tr><td>Replace the phone with a new unit</td><td>$200 to $1,200</td><td>Storage, condition, and whether you keep the old device</td></tr>
</table>

<h2>When to use a repair shop</h2>
<ul>
<li>The phone was dropped and the frame or the board is bent.</li>
<li>The battery is swollen, the phone is hot, or it will not power on.</li>
<li>The repair needs board-level work, a microsoldering job, or a part that is not listed for DIY.</li>
<li>You need the data recovered and the phone is not worth repairing otherwise.</li>
<li>The phone is under warranty, and you want the repair handled within it.</li>
</ul>
<p>A repair shop can test the charging circuit, the display connector, and the battery with the right tools. That is worth the call when the phone holds your photos and contacts and the repair is a fraction of a new device.</p>
""",
    "faqs": [
        ("Can I replace a phone screen myself?",
         "Sometimes with the correct part and tools, especially on models where the screen is a separate assembly. Back up first, disconnect the battery, and stop if the battery looks damaged or the case does not close cleanly."),
        ("Why is my phone not charging?",
         "Clean the port and try another cable and adapter. A port that is worn, a bad battery, or a charging circuit can all cause it. A phone that charges only at an angle usually needs a port or board repair."),
        ("Should I repair or replace my phone?",
         "Compare the quote with the price of a new device and the value of the data. A battery repair on a phone you use daily is usually worth it; a board-level repair on an old phone often is not."),
        ("What if my phone got wet?",
         "Power it off, do not charge it, and do not use heat or rice as a fix. Let it dry and get a professional evaluation. Corrosion keeps working after the phone dries, so quick service helps."),
    ],
    "before": "Back up before you open anything, and use plastic tools, not metal. Disconnect the battery before you touch a display connector. Stop if the battery is swollen or the phone is hot, and do not charge a wet device.",
    "cta_title": "Get a phone repair quote before you replace the device",
    "cta_text": "Describe the symptom, the model, and whether the phone charges or turns on. A clear test tells you whether the battery, the port, or the screen is the real problem.",
    "related": [
        ("How to Repair a Mobile Phone: A Practical Home Guide", "page270_mobile-mobile-repairs.html"),
        ("Local Mobile Repair Services Near You (How to Choose)", "page266_mobile-mobile-repair-near-me.html"),
        ("Mobile Tips: 10 Things Homeowners Get Wrong in Knoxville", "page268_mobile-mobile-repair-tips.html"),
        ("How Much Does Mobile Repair Cost in 2026? (Real Ranges)", "page278_mobile-mobile-repair-cost.html"),
        ("Mobile Services: What to Expect and How to Choose", "page280_mobile-mobile-repair-services.html"),
    ],
})

PAGES.append({
    "file": "page27_hvac-boiler-repair.html",
    "url": "page27_hvac-boiler-repair.html",
    "title": "How to Repair a Boiler: Pressure, Ignition, and No Heat",
    "desc": "A boiler that will not heat, loses pressure, or keeps shutting down usually starts with pressure, ignition, or a fault code. Safe checks and costs included.",
    "h1": "How to Repair a Boiler",
    "crumb": "Boiler Repair",
    "img": "img-boiler.jpg",
    "alt": "A commercial-style boiler unit in a utility closet with pipes running to the radiators",
    "answer": "Boiler problems are often pressure, circulation, ignition, or controls. Check the simple items first, but do not open the combustion or gas circuit; that is a technician's job.",
    "body": """
<h2>Start with the symptom</h2>
<p>A boiler that is cold, a boiler that loses pressure, and a boiler that shuts down are three different problems. Note the model, the fault code or the message on the display, and whether the system has radiators, radiant floors, or a combination. Write down the pressure reading at the boiler and the date, because the trend matters more than one number.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>No heat at all</td><td>Power, thermostat, pressure, or ignition</td><td>Thermostat setting, breaker, and pressure gauge</td></tr>
<tr><td>Pressure is low</td><td>A leak or a failed expansion tank</td><td>Gauge reading and the leak check at fittings</td></tr>
<tr><td>Boiler shuts down after a few minutes</td><td>Pressure switch, ignition, or a fault code</td><td>Display code and the manual's fault list</td></tr>
<tr><td>Noisy or knocking</td><td>Trapped air, a pump issue, or a failing bearing</td><td>Radiators, pump mount, and the bleed sequence</td></tr>
<tr><td>Water where it should not be</td><td>A failed seal, a fitting, or a condensate problem</td><td>Dry the area and trace the water</td></tr>
<tr><td>Radiators cold upstairs</td><td>Air, a valve position, or a circulation problem</td><td>Bleed the radiators and check the pump</td></tr>
<tr><td>Pilot or burner will not light</td><td>Ignition, gas supply, or a safety lockout</td><td>Do not keep relighting; read the code and call</td></tr>
</table>

<h2>Safety first: gas, combustion, and carbon monoxide</h2>
<p>A boiler burns fuel or uses a power-vented or direct-vent design. Either way, the combustion side is not a DIY area. Do not remove the burner cover, do not test the gas valve with a match, and do not disconnect a gas line. If you smell gas, leave the area, do not use a light switch or a phone inside, and call the gas utility or the fire department from outside.</p>
<p>Carbon monoxide is the reason the safety limits matter. A cracked heat exchanger, a blocked flue, or a bad draft can put combustion gases into the room. If a CO alarm sounds, get everyone out and call the fire department. If you feel headaches, dizziness, or nausea that improve when you leave the house, treat it as a possible CO problem and get out first.</p>
<p>A boiler system often has a pressure relief valve, a condensate line, and a low-water cutout. Do not plug or cap the relief valve. If it is weeping, that is a signal, not a drip to ignore. Shut off the feed if the manual says to, and call a technician.</p>

<h2>Check the simple items first</h2>
<p>Confirm the thermostat is set to heat, the temperature is above the room temperature, and the system is not in a holiday or lockout mode. Check the breaker and the disconnect at the boiler. Many modern boilers have a control center with a reset button; read the manual before you press it, and do not reset a fault more than once or twice.</p>
<p>Read the fault code or the display message and write it down. Codes are the fastest way to narrow the problem, and they are often specific to the manufacturer. A code that says a sensor is out of range, a pressure issue, or an ignition failure points to a different repair than a code that says the burner has locked out.</p>
<p>Check the pressure gauge against the range in the manual. A cold system often sits near 12 to 15 psi, and the exact number depends on the system and the floor. A pressure that is too high can stress the system, and a pressure that keeps dropping points to a leak or a failed expansion tank.</p>
<p>Look for obvious leaks at fittings, the pump, the condensate line, and the valves. Dry the area with a towel, wait, and watch where water returns. A leak that only appears when the pump runs is often a pump seal or a valve packing leak.</p>

<h2>Low pressure and the expansion tank</h2>
<p>A slow pressure drop is often a small leak, a failed expansion tank, or a fill valve that is not holding. Top up only through the manufacturer's procedure, and only to the cold-system range. Repeated top-ups are a symptom, not a repair, and they can push the system into a high-pressure condition when it heats.</p>
<p>The expansion tank absorbs the water as it heats. If the tank is waterlogged or the bladder is failed, pressure can climb too fast or the system can lose pressure as the water expands. Checking the tank is a technician job on most systems because it involves the pressure and the isolation valves.</p>
<p>If the pressure is low because of a leak, find the leak before you add water. A leak behind a wall or under a floor will keep refilling and can cause damage. A pressure test or a visual check at the likely points is the next step.</p>

<h2>No heat, ignition, and controls</h2>
<p>A boiler that will not fire often has a lockout caused by low pressure, a sensor fault, or an ignition problem. A technician can test the pressure switch, the igniter, the flame sensor, and the control board with the right meters. Do not keep resetting a lockout that returns; the fault is usually real.</p>
<p>A boiler that heats but loses heat too fast may have a zonal valve, a pump, or a control issue. Check the zone valves and the thermostat wiring if you are comfortable with low-voltage controls, and stop if you see any high-voltage wiring or a gas connection.</p>
<p>A boiler that runs but does not heat the house can have a circulator problem, a closed zone valve, or a scaling issue in the heat exchanger. A pump that is running but not moving water often has air or a failed motor. Bleeding the radiators can fix an air problem, but it will not fix a pump that has stopped.</p>

<h2>Pump noise, bleeding, and condensate</h2>
<p>Bleeding radiators is a normal maintenance task. Use the key that fits the valve, have a towel and a small cup ready, and open the valve slowly. Let the air escape until water comes out steady, then close the valve. Check the pressure afterward, because bleeding can drop it.</p>
<p>Knocking or gurgling often means air or a circulation problem. If bleeding does not help, the pump, the valves, or the piping layout may be involved. A pump that is noisy can be a worn bearing or a mount that needs to be adjusted. Do not open the pump housing unless you know the system.</p>
<p>A condensate line can clog with debris or freeze in a cold space. A blocked line can trip a safety switch and shut the boiler down. If the line is accessible and the manual says to clear it, do so carefully; if the boiler is shut down and you cannot locate the blockage, call a technician.</p>

<h2>What it costs to repair a boiler</h2>
<p>Prices are for a typical Knoxville job. The diagnostic fee may be applied to the repair, and the biggest cost drivers are access, the specific control part, and whether the heat exchanger is involved. A new boiler is a different decision, not just a bigger repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic visit and fault-code read</td><td>$100 to $250</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Replace the pressure relief valve</td><td>$250 to $700</td><td>System type and whether the line is replaced</td></tr>
<tr><td>Repair or replace the expansion tank</td><td>$400 to $1,200</td><td>Access and whether the system is drained</td></tr>
<tr><td>Replace the circulator pump</td><td>$500 to $1,500</td><td>Pump type and whether the piping is changed</td></tr>
<tr><td>Replace the igniter or flame sensor</td><td>$300 to $900</td><td>Model and whether the burner is accessed</td></tr>
<tr><td>Repair the gas valve or gas connection</td><td>$500 to $1,500</td><td>Gas work and whether a licensed tech is required</td></tr>
<tr><td>Repair or replace a zone valve</td><td>$300 to $900</td><td>Access and whether the system is drained</td></tr>
<tr><td>Clear a blocked condensate line</td><td>$150 to $600</td><td>Access and whether the line is replaced</td></tr>
<tr><td>Repair a leaking fitting or valve</td><td>$300 to $1,200</td><td>Location and whether the pipe is replaced</td></tr>
<tr><td>Heat exchanger repair or replacement</td><td>$1,500 to $4,000</td><td>Boiler model and whether replacement is better</td></tr>
<tr><td>Bleed and balance the whole system</td><td>$200 to $700</td><td>Number of radiators and zones</td></tr>
<tr><td>Replace a thermostat or control board</td><td>$250 to $900</td><td>Model and whether the wiring is compatible</td></tr>
<tr><td>Relight and service a locked-out boiler</td><td>$150 to $500</td><td>Whether the fault is cleared and the cause is fixed</td></tr>
<tr><td>Replace the boiler with a new unit</td><td>$4,000 to $10,000+</td><td>Size, venting, and whether the existing system is reused</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>You smell gas, hear a CO alarm, or see soot or a cracked heat exchanger area.</li>
<li>The boiler keeps shutting down after a reset or a fault code keeps returning.</li>
<li>The pressure drops again after a top-up, or the gauge climbs too high.</li>
<li>Water is leaking where you cannot trace it, or the boiler is overflowing.</li>
<li>The repair needs a gas connection, a heat exchanger, or a boiler removal.</li>
<li>The quote is close to the price of a new boiler and the old one is at the end of its life.</li>
</ul>
<p>A technician can test the combustion, the pressure controls, and the gas side with the right instruments, and can tell you whether a repair is safe. That is worth the call when the system is your only heat, especially in a cold snap.</p>
""",
    "faqs": [
        ("Why is my boiler pressure low?",
         "Usually a leak or a failed expansion tank. Top-ups are temporary, and repeated low pressure needs a leak check or a technician. Do not keep filling the system without finding the cause."),
        ("Can I bleed the radiators myself?",
         "Yes, with the right key, a towel, and a small cup, if you know the procedure. Open the valve slowly, let the air escape until water runs steady, close it, and check the pressure afterward."),
        ("Why does the boiler keep shutting down?",
         "Often pressure, ignition, a sensor, or a fault code. Read the code, and do not keep resetting a lockout that returns. A technician can test the pressure switch, igniter, and controls."),
        ("How do I know if I should repair or replace a boiler?",
         "If the quote approaches a new unit, the heat exchanger is cracked, or the boiler is at the end of its service life, replacement often makes more sense. A technician can compare the repair cost with the remaining life."),
    ],
    "before": "Do not open the combustion or gas circuit, and do not relight a burner that will not stay lit. If you smell gas or a CO alarm sounds, get out and call the gas utility or the fire department. Check pressure and fault codes before you touch anything.",
    "cta_title": "Get a boiler repair quote before you replace the unit",
    "cta_text": "Describe the symptom, the fault code, and the pressure reading. A clear diagnosis tells you whether the job is a valve, a sensor, a pump, or the heat exchanger.",
    "related": [
        ("How to Repair a Boiler: Diagnose the Fault Before You Call", "page43_hvac-boiler-repair.html"),
        ("How to Fix Boiler Repair in 30 Minutes (No Pro Needed)", "page25_hvac-boiler-repair.html"),
        ("How to Repair a Furnace", "page36_hvac-furnace-repair.html"),
        ("How Your HVAC System Actually Works (Plain English)", "page09-hvac-system.html"),
        ("How to Repair a Heat Pump", "page31_hvac-heat-pump-repair.html"),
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
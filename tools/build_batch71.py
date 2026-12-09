"""Batch 71: finish the leaky faucet and phone repair pages.

Each page is rewritten as a full article with the standard template:
one image, four FAQs, a 15-row cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page03-leaky-faucet.html",
    "url": "page03-leaky-faucet.html",
    "title": "How to Fix a Leaky Faucet: Types, Parts, and Repair Costs",
    "desc": "Find where a faucet leaks, identify compression, cartridge, or ceramic models, and replace the worn part. Includes tools, costs, and when to call a plumber.",
    "h1": "How to Fix a Leaky Faucet",
    "crumb": "Plumbing",
    "img": "img-plumbing-repair.jpg",
    "alt": "A rusted pipe wrench lying on a plain work surface, a common plumbing repair tool",
    "answer": "Find the leak first: at the spout, the base, or under the sink. Then match the faucet type and replace the cartridge, washer, or O-ring, or replace the fixture if the body is corroded.",
    "body": """
<h2>Start with where it leaks</h2>
<p>A faucet drip is easiest to fix once you know the source. Water at the spout usually means the cartridge, washer, or valve seat. Water at the base or around the handle often points to an O-ring, a loose packing nut, or a worn seal. Water under the cabinet may be the faucet, but it can also be a supply line, a drain, or a connection that looks like the faucet. Dry everything, then watch for a minute with the faucet off and again with it running.</p>
<table>
<tr><th>Where the water appears</th><th>Likely source</th><th>First check</th></tr>
<tr><td>Drip from the spout when off</td><td>Worn cartridge, washer, or valve seat</td><td>Faucet type and age; shutoff and remove the handle</td></tr>
<tr><td>Drip only when the handle is pressed</td><td>Worn seat or washer, or a loose packing nut</td><td>Handle tightness and the seat area</td></tr>
<tr><td>Water around the base</td><td>O-ring, base seal, or mounting ring</td><td>Dry the base and watch where it reappears</td></tr>
<tr><td>Leak under the handle</td><td>Packing nut, O-ring, or stem seal</td><td>Tighten the nut a quarter turn, then test</td></tr>
<tr><td>Water at the supply connections</td><td>Loose nut, worn washer, or cracked line</td><td>Dry the line and check the nut and washer</td></tr>
<tr><td>Water under the cabinet with the faucet off</td><td>Supply line, shutoff valve, or drain</td><td>Trace the water back to its highest point</td></tr>
<tr><td>Water only when the sink is used</td><td>Drain, P-trap, or a cracked basin</td><td>Run water and watch the trap and joints</td></tr>
<tr><td>Steady drip from the body, not the spout</td><td>Corroded body or a cracked casting</td><td>Look for green crust or a crack; plan replacement</td></tr>
</table>

<h2>Identify the faucet type before you buy parts</h2>
<p>The parts are not interchangeable. A compression faucet uses a rubber washer and a seat that the stem presses against. A cartridge faucet uses a cylindrical cartridge that controls both water and temperature. A ceramic disk faucet uses one or two ceramic cartridges with polished discs that slide against each other. A pressure balance or thermostatic mixing faucet uses a special mixing cartridge, and the internal parts are often brand-specific.</p>
<ul>
<li><strong>Compression:</strong> washer, seat, stem, and packing. Common on older fixtures. The washer is cheap, but the seat may be pitted and need attention.</li>
<li><strong>Cartridge:</strong> a single cartridge or separate hot and cold cartridges. Remove the handle and the retaining nut, then match the cartridge by shape and size.</li>
<li><strong>Ceramic disk:</strong> a cartridge with two ceramic disks. Clean the openings and replace the cartridge if the surfaces are cracked or deeply worn. Do not file the ceramic.</li>
<li><strong>Pressure balance or thermostatic:</strong> a mixing cartridge that senses pressure or temperature. These are usually matched to the faucet model, so a universal part is rarely a safe bet.</li>
</ul>
<p>Take a photo of the faucet from above and another of the underside before you remove anything. Note the brand and model if it is stamped on the base or the undercarriage. If there is no model number, take the old part to the store or measure it with calipers. A cartridge that looks close can still fail to seat, and a seat that is slightly off will leak again in a few weeks.</p>

<h2>Shut off the water and clear the work area</h2>
<p>Close the shutoff valves under the sink, then open the faucet to release pressure and confirm the water is off. If the fixture is on a single lever that controls both hot and cold, close both supply valves or the main valve. If the valves are stuck, corroded, or will not close, do not force them. Use the main shutoff for the house or the fixture, and call a plumber if the valve itself is the problem.</p>
<p>Put a bucket and a towel under the sink, and plug the drain so a dropped screw or clip does not disappear. Work over a light-colored surface so you can see a fresh drip. Keep small parts in a cup or a magnetic tray, and note the order in which they come out. If the faucet has a sprayer or a side stream, close that valve too.</p>
<div class="warn"><strong>Water can still be in the lines.</strong> Opening the faucet releases pressure, but a small amount may remain. Have the bucket ready, and do not lay your hand under the connection until you have confirmed the supply is off.</div>

<h2>Repair a single-handle cartridge faucet</h2>
<ol>
<li>Remove the handle. Most covers pop off with a small screwdriver or a fingernail, and the screw is usually underneath.</li>
<li>Remove the retaining nut or collar that holds the cartridge. Use the correct size wrench and turn it counterclockwise.</li>
<li>Pull the cartridge straight out. If it is stuck, wiggle it gently; do not pry against the ceramic or the brass body.</li>
<li>Clean the cartridge opening. Remove sediment, mineral buildup, and any pieces of the old cartridge.</li>
<li>Compare the new cartridge to the old one before installing it. Check the tabs, the rubber seals, and the orientation.</li>
<li>Insert the new cartridge and tighten the retaining nut. Do not over-tighten; brass threads strip easily.</li>
<li>Reinstall the handle and any cover, then turn the water on slowly.</li>
<li>Run hot and cold water for a minute and check for leaks at the handle and the base.</li>
</ol>
<p>If the new cartridge leaks at the base, the sealing surface may be scratched or the cartridge may be inverted. If it leaks from the spout, the cartridge may be the wrong style for that faucet. Stop and recheck the part before you call the repair done.</p>

<h2>Repair a two-handle or compression faucet</h2>
<p>Two-handle faucets use separate hot and cold stems. Each stem has a rubber washer at the bottom that presses against a seat inside the valve body. Remove the handle, the retaining nut, and the stem, then inspect the washer and the seat. Replace a flat, hardened washer with the same size and thickness. If the seat is pitted, rough, or deeply grooved, it may need a seat wrench or a replacement seat, and some fixtures are easier to replace as a unit.</p>
<p>Do not overtighten the stem to stop a drip. A stem that is too tight can damage the seat or the packing and make the handle hard to turn. Pack the stem with a thin layer of plumber's grease if the manual calls for it, and use a new washer if the old one is compressed or cracked. Reassemble in the reverse order and test both handles separately.</p>

<h2>Match the replacement part</h2>
<ul>
<li>Note the brand and model from the handle, the base, or a stamping under the sink.</li>
<li>Measure the cartridge across its body and its length, and count the tabs or notches.</li>
<li>Take the old cartridge or washer to the store, or bring photos with a ruler in the frame.</li>
<li>For compression faucets, match the washer size and the seat type, not just the stem.</li>
<li>For ceramic disk faucets, match the cartridge style and the number of discs.</li>
<li>If the part is not listed, replacing the whole faucet is often simpler and more reliable.</li>
</ul>
<p>A universal kit can work on a simple washer fixture, but it rarely fits a branded mixing faucet. If the faucet is under warranty, check the model number before ordering a part, because a repair can affect the claim. Keep the receipt and the old part until the repair has run through a full use cycle.</p>

<h2>When the whole faucet should be replaced</h2>
<ul>
<li>The body is corroded, cracked, or green crusted around the base.</li>
<li>A shutoff valve will not close, or the supply line is broken or bulging.</li>
<li>The repair cost is close to the price of a new faucet, especially on a basic model.</li>
<li>The faucet is an older two-handle model with several worn parts.</li>
<li>The leak comes from the body or the casting, not from a serviceable part.</li>
<li>You cannot identify the cartridge or the seat after a reasonable search.</li>
</ul>
<p>Replacing the faucet is often the better value on an old fixture with a corroded body. Turn off the main water, disconnect the supply lines, and remove the mounting nuts. If the new faucet has a different rough-in or an air gap, check the local code or the manufacturer's instructions before you buy.</p>

<h2>Prevent the next drip</h2>
<ul>
<li>Check under the sinks every few months and wipe up any moisture before it rusts the cabinet.</li>
<li>Replace a cartridge or washer at the first sign of a drip, before the seat or the body is damaged.</li>
<li>Replace braided supply lines that are bulging, cracked, or discolored.</li>
<li>Recaulk the base if the seal is cracked or lifting.</li>
<li>Do not overtighten handles or supply connections; tight is not the same as secure.</li>
<li>If your water is hard, check the fixture often and consider a water softener if scale is widespread.</li>
</ul>
<p>Small leaks waste water and damage wood and cabinet floors. A five-minute check each season can catch a worn washer while the repair is still a ten-dollar part instead of a cabinet replacement.</p>

<h2>What it costs to fix a leaky faucet</h2>
<p>Prices are for a typical Knoxville job. Parts are usually modest, and labor or the cost of a new fixture is the bigger expense. The ranges below are a planning guide, not a quote.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$75 to $200</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Replace a cartridge</td><td>$100 to $350</td><td>Access, part, and whether the handle must come off</td></tr>
<tr><td>Replace a washer and seat</td><td>$100 to $300</td><td>Faucet type and whether the seat is damaged</td></tr>
<tr><td>Replace an O-ring or packing</td><td>$75 to $250</td><td>Access and whether the stem must come out</td></tr>
<tr><td>Replace a valve seat</td><td>$150 to $450</td><td>Faucet type and whether a new seat is available</td></tr>
<tr><td>Replace a supply line or shutoff valve</td><td>$150 to $500</td><td>Access, line type, and whether the valve must be replaced</td></tr>
<tr><td>Replace the handle or trim</td><td>$100 to $400</td><td>Brand and whether the finish matches</td></tr>
<tr><td>Replace the faucet body</td><td>$200 to $600</td><td>Removal, supply lines, and whether the rough-in changes</td></tr>
<tr><td>Replace a single-handle faucet</td><td>$300 to $800</td><td>Faucet price, installation, and disposal</td></tr>
<tr><td>Replace a two-handle faucet</td><td>$300 to $900</td><td>Faucet price and whether both sides need work</td></tr>
<tr><td>Replace a pull-down or commercial faucet</td><td>$500 to $1,500+</td><td>Weight, mounting, and hose or sprayer connections</td></tr>
<tr><td>Replace a wall-mounted faucet</td><td>$400 to $1,200</td><td>Wall access, rough-in, and blocking</td></tr>
<tr><td>Replace a kitchen faucet with a sprayer</td><td>$350 to $1,000</td><td>Hose routing, pull-down weight, and countertop access</td></tr>
<tr><td>Replace a bathroom faucet</td><td>$250 to $700</td><td>Style, mounting, and whether the drain must be reset</td></tr>
<tr><td>Full fixture replacement with plumbing adjustments</td><td>$500 to $2,000+</td><td>Wall or counter access, permits, and existing damage</td></tr>
</table>

<h2>When to call a plumber</h2>
<ul>
<li>The shutoff valve is stuck, corroded, or will not close.</li>
<li>Water is leaking inside the cabinet or the wall, or the cabinet is swollen.</li>
<li>The faucet body is cracked or the leak comes from the casting.</li>
<li>You cannot identify the cartridge or the seat after a reasonable search.</li>
<li>The repair quote is close to the cost of a new faucet.</li>
<li>You are not comfortable working with supply lines or soldering.</li>
</ul>
<p>A plumber can replace the valve, the supply line, or the whole fixture, and can tell you whether the leak is coming from the faucet or from something behind the wall. That distinction is worth a diagnostic visit, especially if the water damage has already reached the cabinet floor.</p>
""",
    "faqs": [
        ("Why does my faucet drip from the spout?",
         "Usually a worn cartridge, washer, or valve seat. Identify the faucet type, shut off the water, and replace the worn part. A drip that continues after a new part often means the seat is damaged or the cartridge is the wrong style."),
        ("Can I fix a two-handle faucet the same way?",
         "No, not exactly. A two-handle fixture uses separate stems with washers and seats, while a single-handle fixture usually uses a cartridge. The procedure is similar, but the parts and the retaining hardware are different."),
        ("How do I shut off the water if the valve is stuck?",
         "Do not force it. Use the main shutoff for the house or the fixture, and call a plumber if the valve is corroded or the pipe is old. Forcing a stuck valve can break the packing and turn a small repair into a flood."),
        ("Should I replace the whole faucet?",
         "Replace it if the body is corroded or cracked, the shutoff will not close, or the repair cost approaches the price of a new faucet. On an older two-handle fixture with several worn parts, replacement is often the better value."),
    ],
    "before": "Shut off the water at the fixture or the main valve before you disassemble anything. If a shutoff valve is stuck, corroded, or will not close, stop and use the main supply or call a plumber. Have a bucket and towels under the sink, and plug the drain so a dropped screw cannot disappear.",
    "cta_title": "Stop the drip before it wastes water",
    "cta_text": "Match the faucet type, replace the worn part, and test the repair with both hot and cold water. If the leak returns or the body is corroded, get a quote for a new fixture.",
    "related": [
        ("How to Unclog a Sink", "page05-unclog-sink.html"),
        ("How to Fix a Bathroom Sink Leak (No Plumber Needed)", "page17-bathroom-sink.html"),
        ("How to Repair a Sink Faucet", "page222_sink-sink-repair.html"),
        ("How to Repair a Toilet", "page242_toilet-toilet-repair.html"),
        ("How to Repair a Water Heater", "page56_hvac-water-heater-repair.html"),
    ],
})

PAGES.append({
    "file": "page284_phone-phone-repair.html",
    "url": "page284_phone-phone-repair.html",
    "title": "How to Repair a Phone: Screen, Battery, and Charging Fixes",
    "desc": "A cracked screen, weak battery, or dead charging port often has a safe fix. Learn the checks, the DIY limits, and what a repair shop will charge in Knoxville.",
    "h1": "How to Repair a Phone",
    "crumb": "Phones and Small Electronics",
    "img": "img-smartphone.jpg",
    "alt": "A clean matte black smartphone held in a hand, showing the back cameras and the Apple logo",
    "answer": "Most phone issues are screen, battery, charging port, or water damage. Back up first; screen and battery are often DIY-friendly, while board-level repair needs a pro.",
    "body": """
<h2>Start with the symptom</h2>
<p>Most phone faults fall into a few groups: the display, the battery, charging, or liquid damage. The group tells you whether a reset or a cleaning is enough or whether the device needs a repair shop. Note what the phone does, how long it has happened, and whether anything changed after an update, a drop, or water exposure.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Cracked glass, but touch and display work</td><td>Screen glass or digitizer damage</td><td>Back up, then compare repair cost with the phone's value</td></tr>
<tr><td>Black screen or no display</td><td>Battery, charging circuit, or board fault</td><td>Charge, force a restart, and try a different screen</td></tr>
<tr><td>Battery drains fast or shuts down</td><td>Aging battery or a power-drawing app</td><td>Battery health, settings, and a full charge cycle</td></tr>
<tr><td>Swollen battery or back panel lifting</td><td>Aging or damaged battery</td><td>Stop using it and get a pro; do not puncture it</td></tr>
<tr><td>Won't charge or charges slowly</td><td>Lint, a bad cable, a damaged port, or the charging circuit</td><td>Cable, adapter, outlet, and a careful port cleaning</td></tr>
<tr><td>Overheats during charging or use</td><td>Battery, charging circuit, or a heavy app</td><td>Remove the case, stop charging, and let it cool</td></tr>
<tr><td>Water exposure or a smell of corrosion</td><td>Liquid damage or corrosion inside the device</td><td>Power off, do not charge, and get a pro evaluation</td></tr>
<tr><td>Speaker, mic, or camera stopped working</td><td>Connector, flex cable, or a component fault</td><td>Test with headphones or another app, then plan a repair</td></tr>
</table>

<h2>Back up before you open anything</h2>
<p>Back up the phone before you open it, replace a part, or try a repair that could erase the device. Use the cloud backup built into the phone or a computer backup, and confirm that the backup finished. Note the Apple ID or Google account, the screen passcode, and any encryption or repair tools the phone needs. Charge the battery to a safe level before working on it, but do not charge a phone that is wet or swollen.</p>
<p>If the phone will not turn on, back it up from a computer when the data is important, or let a repair shop attempt a data recovery first. A screen replacement usually keeps the data, but a board repair or a reset does not. Remove the case and any SIM or memory card before you start, and keep the screws and small parts organized.</p>

<h2>Do these safe checks first</h2>
<ol>
<li>Plug the phone into a known-good charger and cable, and leave it connected for at least thirty minutes.</li>
<li>Clean the charging port with a wooden toothpick or a plastic tool. Do not use a metal needle or a pin; you can bend the contacts.</li>
<li>Try a different cable, adapter, and wall outlet, and test wireless charging if the phone supports it.</li>
<li>Force a restart using the button combination for the phone model. A frozen screen is often a software problem, not hardware.</li>
<li>Check battery health in the settings, and look for a sudden drop after an update or a few weeks of heavy use.</li>
<li>If the phone was in water, power it off, do not charge it, and keep it dry until a professional can evaluate it.</li>
</ol>
<p>These checks rule out the cheap causes before you buy a part. If the phone charges on one cable and not another, the cable or adapter is the problem. If it charges slowly only when the case is on, remove the case and test again. If it still does not charge after a known-good cable and a clean port, the port or the charging circuit is the likely fault.</p>

<h2>Decide whether the screen is a DIY job</h2>
<p>A screen replacement is one of the most common phone repairs, and it is DIY-friendly on some older models. The job usually involves heating the adhesive, lifting the display with a suction tool and a thin pry tool, disconnecting the battery, and transferring the flex cables. The risks are real: the glass can shatter, the battery can puncture, and the frame can bend. A damaged battery or a bent frame turns a screen repair into a board repair.</p>
<p>DIY makes sense when you have the correct part for the exact model, the right tools, and a clean workspace. It is a poor fit for water damage, a phone that has already been opened, or a high-end device where a small mistake costs more than the repair. After a screen replacement, check touch, color, brightness, True Tone or similar features, and the front camera before you consider the job done.</p>

<h2>Replace a battery only when it is actually worn</h2>
<p>A battery is a candidate when the phone shuts down at a low charge, the health reading is low, or the back panel bulges. A swollen battery is a safety issue. Stop using the phone, do not charge it, and do not puncture or compress the battery. Take it to a repair shop or a recycled battery service for safe removal.</p>
<p>A battery replacement is usually more straightforward than a screen repair because the battery is often accessible after the back cover or the display comes off. Match the battery to the model, and use the proper adhesive and screws. If the phone is waterproof when new, a battery replacement can break the water resistance, so treat the device as unprotected after the repair.</p>

<h2>Fix the charging port without sending it in</h2>
<p>Lint and pocket debris are a common cause of a port that will not charge. Turn the phone off, use a wooden toothpick or a plastic tool to lift the debris out of the port, and blow gently with compressed air. Do not use a metal tool, and do not spray liquid cleaner into the port. If the phone charges after a cleaning, the problem was debris.</p>
<p>If the port still does not work, the flex cable or the charging port may need replacement. That is a more involved repair than a cleaning, and it often requires opening the phone. A technician can test the port, the flex, and the charging circuit, and can tell you whether the port is the fault or the battery or the board is.</p>

<h2>What to do after water exposure</h2>
<p>Power the phone off if it is still on, and do not charge it until it is completely dry. Remove the case and any SIM or memory card. Do not put the phone in rice; the rice dust can get into the ports and do more harm than good. Blot the outside, keep it in a dry, ventilated area, and let it air out for at least forty-eight hours.</p>
<p>Water damage is not always immediate. Corrosion can spread over days or weeks, and a phone that works today may fail later. A repair shop can open the device, clean the contacts, and replace damaged parts. If the phone has a water resistance rating, that rating is not a promise that the device can be charged or repaired at home after liquid exposure.</p>

<h2>Repair or replace?</h2>
<p>Compare the repair quote with the cost of a comparable working phone. A repair that costs half or more of a replacement is often a poor value, especially if the phone is old or the repair does not include a warranty. A repair makes more sense when the phone has a current operating system, important data, or a rare component that is hard to replace.</p>
<p>Ask for a written estimate, the parts source, and the warranty before you approve the work. A shop that will not explain the diagnosis or the price is a risk, even if the quote is low. If the phone will not turn on or the data is critical, ask about data recovery separately from the repair.</p>

<h2>What phone repair costs</h2>
<p>Prices vary widely by model, screen type, and whether the shop uses an original or aftermarket part. The ranges below are a planning guide for a typical repair in the Knoxville area.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic and inspection</td><td>$40 to $100</td><td>Whether the visit includes the repair</td></tr>
<tr><td>Screen replacement, basic phone</td><td>$100 to $250</td><td>Part quality, model, and whether the frame is damaged</td></tr>
<tr><td>Screen replacement, mid-range phone</td><td>$150 to $400</td><td>Display type and whether the touch layer is included</td></tr>
<tr><td>Screen replacement, flagship phone</td><td>$300 to $800+</td><td>Part availability, calibration, and labor</td></tr>
<tr><td>Battery replacement, basic phone</td><td>$60 to $150</td><td>Access, part, and whether the back cover must come off</td></tr>
<tr><td>Battery replacement, flagship phone</td><td>$100 to $300</td><td>Adhesive, display removal, and part quality</td></tr>
<tr><td>Charging port or flex repair</td><td>$100 to $350</td><td>Access and whether the board must be replaced</td></tr>
<tr><td>Camera repair</td><td>$100 to $400</td><td>Camera type and whether the flex or the module is involved</td></tr>
<tr><td>Speaker or microphone repair</td><td>$80 to $250</td><td>Component type and whether the display must come off</td></tr>
<tr><td>Button or switch repair</td><td>$80 to $250</td><td>Access and whether the flex is replaced</td></tr>
<tr><td>Board-level repair</td><td>$200 to $800+</td><td>Fault location, microsoldering, and whether the part is available</td></tr>
<tr><td>Water damage cleaning and drying</td><td>$100 to $500</td><td>Liquid type, time since exposure, and corrosion</td></tr>
<tr><td>Data recovery without a repair</td><td>$150 to $1,000+</td><td>Device condition and whether the data is on the board or a removable card</td></tr>
<tr><td>Replacement screen with waterproof adhesive reseal</td><td>$150 to $450</td><td>Model, adhesive quality, and whether the shop re-tests water resistance</td></tr>
<tr><td>Repair that turns into a replacement</td><td>Varies by shop</td><td>Whether the diagnosis finds a board fault or a cracked frame</td></tr>
</table>

<h2>When to take it to a repair shop</h2>
<ul>
<li>The phone has been exposed to water or shows signs of corrosion.</li>
<li>The battery is swollen, the back panel is lifting, or the device is hot while charging.</li>
<li>The screen is cracked and the touch or display is failing.</li>
<li>The charging port does not work after a cleaning and a known-good cable.</li>
<li>The phone will not turn on and the data is important.</li>
<li>The repair quote is close to the cost of a replacement phone.</li>
</ul>
<p>A repair shop can test the display, the battery, the charging circuit, and the board, and can tell you whether the problem is a part or a software fault. Bring the phone and the problem in plain terms: what happened, what changed, and what you have already tried. That saves time and helps the shop arrive with the right part.</p>
""",
    "faqs": [
        ("Can I replace my phone screen myself?",
         "Sometimes, with the correct part and tools. Heat the adhesive, lift the display carefully, disconnect the battery before working on the flex cables, and test touch and all features before reassembling. Water damage, a swollen battery, or a high-end phone is a better job for a professional."),
        ("Why is my phone not charging?",
         "Clean the port with a non-metal tool, try a different cable and adapter, and test another outlet. If it still does not charge, the port, the flex cable, or the charging circuit may need service."),
        ("Should I repair or replace?",
         "Compare the repair quote with a comparable working phone. A repair near the price of a new phone, a device with an outdated operating system, or a phone with no warranty is often not worth it unless the data or the model is special."),
        ("What if it got wet?",
         "Power it off, do not charge it, remove the case, and let it dry in a ventilated area. Avoid rice and get a professional evaluation, because corrosion can spread even when the phone works at first."),
    ],
    "before": "Back up the phone before you open it. If it has been wet, power it off and do not charge it. Do not use metal tools in a charging port, puncture a swollen battery, or buy a screen before you confirm the model and part. Stop if the phone will not power on or the damage is inside the device.",
    "cta_title": "Compare repair and replacement before you commit",
    "cta_text": "Get a written quote for the screen, battery, or port repair, and compare it with the cost of a comparable working phone. Ask about the part source and the warranty before you approve the work.",
    "related": [
        ("Phone Repair: Diagnose the Problem and Choose the Right Fix", "page290_phone-phone-repairs.html"),
        ("Phone Repair Guide: A Step-by-Step Plan for Common Faults", "page296_phone-phone-repair-guide.html"),
        ("Phone Repair Cost: What You Should Expect to Pay", "page298_phone-phone-repair-cost.html"),
        ("Phone Repair Near Me: How to Choose a Shop", "page286_phone-phone-repair-near-me.html"),
        ("Phone Repair Services: What to Expect From a Professional", "page300_phone-phone-repair-services.html"),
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
        for bad in ["leverage", "robust", "seamless", "utilize", "delve", "moreover", "furthermore"]:
            if bad in (p["body"] + p["title"] + p["desc"]).lower():
                print("AI WORD", bad, p["file"])
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, "title", len(p["title"]), "desc", len(p["desc"]))
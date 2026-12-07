"""Batch 32: phone, watch, and oven repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page290_phone-phone-repairs.html",
    "url": "page290_phone-phone-repairs.html",
    "title": "How to Repair a Phone: Screens, Batteries, and Charging",
    "desc": "Cracked screen, dying battery, or a charging port that will not hold a cable. Back up your phone first, then match the repair to the cost of a new phone.",
    "h1": "Repair a Phone Screen, Battery, or Charging Port",
    "crumb": "Phone Repair",
    "img": "img-smartphone.jpg",
    "alt": "A smartphone lying on a table beside a screen replacement kit and small screwdrivers",
    "answer": "Most phone repairs come down to three parts: the screen, the battery, and the charging port. A cracked display is the most common call, and it is usually replaceable without touching the rest of the phone. A battery that swells or drains overnight is a safety issue and should be replaced before more use. Charging problems are often a dirty or damaged port, not a failed phone. Back up the device before you open it, and compare the repair quote with the price of a replacement.",
    "body": """
<h2>Start with the symptom, and back up first</h2>
<p>Write down what the phone does and when it started. A screen that flickers may be a loose display cable. A phone that dies at twenty percent may have a battery that is no longer holding charge. A phone that charges slowly may have a lint-packed port or a worn cable. A phone that will not turn on may have a dead battery, a bad charging board, or water damage. The symptom points to the part, but it does not prove the part is the fault.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr>
<tr><td>Screen cracked or black</td><td>Broken glass or display assembly</td><td>Does the touch response still work in the dead area</td></tr>
<tr><td>Battery dies below half</td><td>Aging cell or a bad charge controller</td><td>Does it die at the same percentage each time</td></tr>
<tr><td>Swollen back or screen lifting</td><td>A battery that is expanding</td><td>Stop charging and have it serviced</td></tr>
<tr><td>Charges slowly or not at all</td><td>Lint in the port or a worn cable</td><td>Try a known-good cable and a different outlet</td></tr>
<tr><td>Phone shuts off at random</td><td>Battery voltage or a board fault</td><td>Charge it and watch the percentage over an hour</td></tr>
<tr><td>Overheats while charging</td><td>Battery or charging circuit problem</td><td>Unplug it and let it cool in an open space</td></tr>
</table>
<p>Back up the phone before you open anything. Use the cloud backup or a computer, and confirm the backup finishes. If the phone is tied to a work profile or an employer device, check the policy before you remove parts. Some phones have a repair mode that limits changes to the system, and some have soldered batteries that a shop replaces with a special tool. Know which phone you have before you buy parts.</p>

<h2>Replace a screen</h2>
<p>A screen replacement is a real repair, not a swap of one glass pane. The assembly usually includes the touch layer, the display, and sometimes the earpiece speaker and the front camera. Heat is the main tool. A heat mat or a hair dryer on low softens the adhesive around the edges, and a thin pick slides under the glass. Work slowly and keep the pick shallow. If the glass cracks while you lift, the fragments can cut the display cables underneath.</p>
<p>Disconnect the battery connector before you touch the display. That step prevents a short if a tool slips. Then release the connectors at the top and bottom of the assembly, one at a time, and lift the screen. Test the new assembly before you press it into place. Connect the display and touch lines and run a quick test for touch, sensors, and the camera. If the touch stops working in one area, the connector is not seated or the assembly is damaged.</p>
<p>Aftermarket screens vary a lot. A cheap assembly may look correct and still have poor brightness, a washed-out touch response, or a fingerprint sensor that will not work. Original parts cost more and usually keep the features intact. If the phone is under warranty or covered by a carrier plan, file the claim before you open the case. Many plans exclude accidental damage, so check the terms first.</p>

<h2>Replace or refresh the battery</h2>
<p>A battery that swells is a safety problem. A swollen cell can press on the screen, get hot, or start a fire. If the back cover is bulging or the screen is lifting at the edges, stop using the phone and stop charging it. Take it to a repair shop or a recycling center that handles batteries. Do not puncture, bend, or press on a swollen cell.</p>
<p>For a phone with a replaceable battery, the repair is similar to a screen job: warm the adhesive, open the case, disconnect the battery, and lift the old cell out with a suction tool or a plastic card. Never pry a battery with a metal blade. A torn pouch can short. Install the new cell in the same orientation, fit the adhesive strip, and reconnect the battery before you close the phone.</p>
<p>After a battery replacement, run the phone through a full charge and a full discharge once. Watch the percentage for a day or two. A new battery that still drains fast may be the wrong capacity or may need a software reset. Most phone batteries are rated for a few hundred full cycles, and capacity drops with age. A phone that loses twenty percent in an hour of light use is a good candidate for a new cell.</p>

<h2>Fix a charging port that will not hold a cable</h2>
<p>A port full of pocket lint is common and easy to miss. Shine a light into the connector and use a plastic toothpick or a compressed air straw to lift the debris out. Do not use a metal pin. A metal tool can bend the tiny contacts or scratch the shield. If the cable wiggles in and out, the port may be worn or the solder joints may be cracked. Cleaning helps with lint, not with a broken joint.</p>
<p>If the port is loose or the cable only charges at one angle, the port assembly usually needs replacing. On many phones the port is part of a larger daughter board, which makes the job more involved. Test the new part with a known-good cable and a wall adapter before you close the phone. If the phone charges by wireless but not by cable, the port is the likely problem and the charging coil is probably fine.</p>
<p>A phone that charges only when it is warm may have a thermal protection issue. A phone that charges slowly on every cable may be limited by the adapter or by a failing charge controller. Try a different adapter that matches the phone's wattage before you buy parts. Some phones refuse fast charging from a charger that is not rated for them, and that is normal rather than a fault.</p>

<h2>Handle water damage</h2>
<p>Water damage is not always visible right away. A phone that gets wet should be powered off if it is still on, and it should not be charged until it is dry. Remove the case and any SIM or memory tray if the design allows it. Put the phone in a dry, ventilated spot. Silica gel can help a little, but it does not replace time and airflow. The old rice trick is not reliable and can leave starch in the port.</p>
<p>Do not shake the phone or use heat. Heat can push moisture deeper and can damage the battery. If the phone was in salt water or a chlorinated pool, the corrosion starts faster and a professional cleaning is more important. A repair shop can open the phone, clean the connectors with an ultrasonic bath, and replace the battery if it has taken on water. Corrosion often shows up days later as random reboots or a charging failure.</p>
<p>If the phone was dropped in water and still works, back it up right away. A phone that seems fine today can fail after the corrosion spreads. Keep the device dry and off the charger until you have checked it. If the screen has a white haze or the buttons feel sticky, water has reached the inside and the phone needs service.</p>

<h2>Decide between repair and replacement</h2>
<p>Compare the quote with the price of a working replacement. A screen repair on a phone that is already two generations old may cost more than half of a new device. A battery replacement is usually the better spend because it costs a small fraction of the phone and restores most of the use. A charging port repair is often worth it on a phone you keep.</p>
<p>Consider the data first. If the phone holds photos or work files you cannot replace, a board-level repair may be cheaper than losing the device. If the phone is a pay-as-you-go model with no value and no important data, replacement is often the simpler answer. Check the storage size and the battery health before you decide. A phone with a full battery health and a cracked back cover may only need a part, while one with a failing board may not be worth fixing.</p>
<p>Use a shop that tests the phone after the repair and gives you a short warranty. Ask what parts they use and whether the warranty covers the repair or only the parts. A repair that works for a week and then fails is worse than no repair, because you pay twice. Keep the old parts if the shop offers them, and check that the repair did not leave the phone without water resistance if that mattered to you.</p>

<h2>Costs and when to call a professional</h2>
<p>A screen replacement often runs $80 to $320 depending on the model and the parts. A battery replacement commonly runs $50 to $150. A charging port repair may run $40 to $120. A board-level repair is more expensive and is not available for every phone. A shop may also charge a diagnostic fee that is credited toward the repair.</p>
<p>Call a professional if the phone is water damaged, if the battery is swollen, if the screen is shattered and the glass is near the face, or if you do not have the right tools. Do not open a phone that is still under a warranty that forbids it. If the phone is a work device, follow the IT policy. And if the repair quote is close to the price of a new phone, price the new phone before you approve the work.</p>
""",
    "before": "Back up the phone before you open it, and confirm the backup finishes. Turn the phone off and wait for it to cool before you start. Use plastic tools, not metal, near the display and the battery. Keep screws in order and note which go where. If the battery is swollen, stop and take it to a professional.",
    "faqs": [
        ("How much does it cost to replace a phone screen?", "A screen replacement often runs $80 to $320 depending on the model and the parts. Battery repair commonly runs $50 to $150, and a charging port repair may run $40 to $120. Ask whether the quote includes the diagnostic fee and a short warranty."),
        ("Can I replace my own phone screen at home?", "You can, if you have the right tools and the phone is not under warranty. Warm the adhesive, disconnect the battery, and test the new assembly before you press it into place. A slip can damage the display cables or the battery."),
        ("Why does my phone die when the battery says it has charge left?", "An aging battery may hold its gauge but not deliver the voltage under load. A bad charge controller or a software fault can look the same. Charge the phone and watch the percentage over a few hours, and test the battery with a shop if the pattern repeats."),
        ("Should I fix a water-damaged phone or replace it?", "Back it up first and keep it dry. A shop can clean the connectors and replace the battery, but corrosion can cause failures weeks later. If the phone holds important data or is worth repairing, have it inspected. If it is low-value and the data is gone, replacement is often cheaper."),
    ],
    "cta_title": "Compare phone repair options",
    "cta_text": "Browse more home guides, or use these checks when you decide between a screen, a battery, and a new phone.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Phone", "page284_phone-phone-repair.html"),
        ("How to Repair a Mobile Device", "page264_mobile-mobile-repair.html"),
        ("How to Repair a Computer", "page244_computer-computer-repair.html"),
        ("How to Repair Common Appliances", "page134_appliances-appliance-repair.html"),
    ],
})

PAGES.append({
    "file": "page170_watch-watch-repairs.html",
    "url": "page170_watch-watch-repairs.html",
    "title": "How to Repair a Watch: Battery, Strap, and Crystal",
    "desc": "Repair a watch with a dead quartz battery, a wet case, a cracked crystal, or a broken strap. Match the fix to the movement and know when to service it.",
    "h1": "Repair a Watch Without Damaging the Case",
    "crumb": "Watch Repair",
    "img": "img-wristwatch.jpg",
    "alt": "A mechanical wristwatch with its caseback open beside a small screwdriver and a battery",
    "answer": "Most watch repairs are about the battery, the water resistance, or the strap. A quartz watch with a dead battery is a simple swap if you can open the caseback safely. A mechanical watch may need a service, a new mainspring, or a movement clean, and that is a different job. Water damage is the one fault that can quietly ruin a watch, so dry the case and have the seals checked before you wear it again.",
    "body": """
<h2>Identify the movement before you open the case</h2>
<p>A quartz watch runs on a battery and a tiny circuit. A mechanical watch is wound by hand or by motion, and it uses a mainspring, gears, and an escapement. A smartwatch adds a screen, a charger, and software. The repair depends on which one you have. Check the caseback for a model number, look for a battery compartment, and read the movement stamped on the rotor or the plate.</p>
<table>
<tr><th>Watch type</th><th>Common failure</th><th>Likely repair</th></tr>
<tr><td>Quartz, battery-powered</td><td>Dead cell or corroded contacts</td><td>Battery swap and contact cleaning</td></tr>
<tr><td>Automatic mechanical</td><td>Stopped after being left still</td><td>Wind it, then check the movement if it stays stopped</td></tr>
<tr><td>Manual mechanical</td><td>Weak mainspring or worn lubricant</td><td>Service or a movement replacement</td></tr>
<tr><td>Smartwatch</td><td>Charging or software problem</td><td>Charge, reset, or a screen or battery replacement</td></tr>
<tr><td>Dress watch with a screw caseback</td><td>Dry gasket or water damage</td><td>Reseal and service the movement</td></tr>
</table>
<p>Look for a caseback that says screw down, snap back, or press fit. A screw-back watch is the easiest to open safely. A snap-back case needs a case knife or a caseback tool and can bend if you force it. A watch with a cemented caseback may not be meant to be opened at home, and a wrong tool can ruin the seal. If you are not sure, have a jeweler or a watch shop open it.</p>

<h2>Change a quartz battery</h2>
<p>Work over a clean, light-colored surface so you can see a tiny screw or a dropped gasket. Remove the caseback, then find the battery. Note its size and voltage before you buy a replacement, and match the exact type. A wrong cell can fit loosely or press on a circuit. If the battery is stuck, a plastic spudger can help, but do not pry against the movement.</p>
<p>Lift the old battery out with a plastic tool. Clean the contacts with a pencil eraser or a soft cloth, and check for green corrosion. If the contacts are corroded, the new battery may not fix the problem. Insert the new cell with the correct polarity, usually the plus side up, and close the case. Set the time and date, and run the watch through a full day before you trust the reading.</p>
<p>If the watch stops again within days, the battery may not be the problem. The circuit, the coil, or a crystal can be faulty, and a repair shop can test the movement. Some watches have a rechargeable battery that charges through the back, and those need the correct charging cable. Do not charge a quartz watch that was not designed for it.</p>

<h2>Deal with a water-damaged watch</h2>
<p>Water damage often shows up as fogging under the crystal, a rust stain on the case, or a movement that stops. A watch that has been in salt water or a pool is more likely to have damage than one that got a light splash. Do not open the case if the watch is still wet and you are not prepared to work clean. Water plus air plus the wrong parts can turn a small repair into a full service.</p>
<p>Take it to a watch shop if it has been submerged. A professional can dry the movement, clean the gaskets, and replace the battery in a dry environment. If the watch has a screw-down caseback, the shop can test the water resistance with pressure. A watch that has never been tested may still be fine after a splash, but you will not know without a check.</p>
<p>After a repair, keep the watch away from showers, hot tubs, and saunas unless it is rated for that use. Heat and steam stress the gaskets more than cold water. A watch that says water resistant is not waterproof, and the rating changes with age. Replace the gasket at the same service as the battery if the watch is older than a few years.</p>

<h2>Replace a strap or band</h2>
<p>A strap break is the cheapest fix on most watches. Check the lug width and the spring bar type before you buy a band. A spring bar holds the strap to the case, and a worn bar can snap and drop the strap. Remove the old strap by pushing the spring bar back with a small pin or by using a bar tool. Keep the pin and the bar where you can find them.</p>
<p>Fit the new band to the same lug width and the same end link style. Some watches have a quick-release spring that makes the swap tool-free. Slide the strap on with the correct side facing out, then push the spring bar fully through both lugs. Hold the band and pull gently to confirm it is seated. A strap that is not fully seated can tear the lug or fall off in a pocket.</p>
<p>If the watch has a leather strap, check the stitching and the clasp before you wear it. A clasp that does not lock is a fall risk, especially with a heavy watch. Replace a worn strap rather than hoping the old one holds. Keep a spare band if you wear the watch daily, and clean the case and the strap separately so you do not scratch the crystal.</p>

<h2>Replace a shattered crystal</h2>
<p>A cracked crystal is a cosmetic problem on some watches and a real one on others. If the crack is shallow and the watch keeps time, you can wait, but a crack lets moisture in and can spread. A sapphire crystal is more scratch-resistant but not unbreakable. Acrylic and mineral crystals can be polished in small areas, which is not an option for a cracked crystal.</p>
<p>Replacing a crystal means opening the case, cleaning the gasket, and seating the new glass with the right adhesive or a press. The new crystal must match the shape and the thickness. A watch with a domed crystal needs a domed replacement, not a flat one. If the case is sealed and the watch is valuable, let a shop do it. A misaligned crystal can rub the dial and damage the hands.</p>
<p>After the replacement, test the time and the date, and check the caseback for gaps. A crystal that is not seated evenly can leak. If the watch is a mechanical piece, avoid pressing on the crystal when you close the case, because pressure can bend the movement. Keep the watch away from magnets, which can affect some small components.</p>

<h2>Service a mechanical movement</h2>
<p>A mechanical watch that has stopped may just need winding, especially if it has sat still for weeks. An automatic watch should start running when it is worn or shaken. A manual watch needs a full wind, and the stem should turn smoothly. If the movement is loud, gritty, or refuses to wind, the problem is likely inside the case.</p>
<p>A full service involves cleaning the movement, replacing worn parts, and lubricating the gears. It is a bigger job than a battery change and usually costs more than the watch is worth unless the piece has sentimental or resale value. Ask the shop what parts they use and whether they guarantee the timekeeping. A service that is too cheap may use generic parts or skip the timing check.</p>
<p>If you want to keep a mechanical watch, have it serviced every three to five years depending on the movement and the wear. A watch that runs several minutes fast or slow each day may need a regulation, which is a small adjustment. Do not open the case to fix a timekeeping problem. Air and dirt will make the wear worse.</p>

<h2>Costs and when to call a watch professional</h2>
<p>A quartz battery swap often runs $15 to $50 at a jeweler or a shop, and a strap replacement may run $10 to $80 depending on the material. A crystal replacement commonly runs $50 to $150. A full mechanical service can run $150 to $600 or more, and a movement replacement can cost more than the watch is worth. A shop may charge a diagnostic fee that is credited toward the work.</p>
<p>Call a professional if the case is water damaged, if the crystal is cracked and the watch has been in the water, if the movement is grinding, or if you cannot find the right battery size. Do not open a valuable watch with a glued caseback. If the watch is a family heirloom, ask a watchmaker rather than a general repair shop. And if the repair quote exceeds the market value of the watch, price the replacement before you approve the work.</p>
""",
    "before": "Work over a clean, light-colored surface so you can spot a tiny screw or gasket. Remove the caseback carefully and keep every piece in order. Use plastic tools near the movement and the battery. If the case is water damaged, stop and have it inspected before you open it further.",
    "faqs": [
        ("How do I know if my watch needs a new battery?", "A quartz watch that has stopped, or that runs several minutes slow over a day, usually needs a new cell. Check the caseback for the battery size and test the contacts. A watch that stops and starts on its own may have a circuit or movement problem instead."),
        ("Can I replace a watch crystal at home?", "You can if you have the right crystal, a case tool, and a clean workspace. The case must open safely and the new glass must match the shape and thickness. A poor fit can leak or rub the dial, so a shop is the safer choice for a valuable watch."),
        ("Why is my mechanical watch stopped?", "It may simply have been left still, and an automatic watch can start when it is worn or shaken. A manual watch needs a full wind. If it stays stopped, the mainspring may be worn or the movement may need service, and a watchmaker should check it."),
        ("What should I do if my watch got wet?", "If it is still wet, do not charge it or press the buttons. Take it to a watch shop if it has been submerged or if fogging appears under the crystal. A professional can dry the movement and replace the gaskets, and a pressure test can confirm the seal."),
    ],
    "cta_title": "Compare watch repair options",
    "cta_text": "Browse more guides, or use these checks when you decide between a battery, a strap, and a full service.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Watch", "page164_watch-watch-repair.html"),
        ("How to Repair a Hearing Aid", "page124_hearing-hearing-repair.html"),
        ("How to Repair Common Appliances", "page134_appliances-appliance-repair.html"),
        ("How to Repair a Computer", "page244_computer-computer-repair.html"),
    ],
})

PAGES.append({
    "file": "page208_oven-oven-repairs.html",
    "url": "page208_oven-oven-repairs.html",
    "title": "How to Repair an Oven: Elements, Igniter, and Door Seals",
    "desc": "Repair an oven that will not heat, heats unevenly, or has a broken door seal. Identify electric and gas faults, test the parts, and when to call a technician.",
    "h1": "Fix an Oven That Will Not Heat or Heats Unevenly",
    "crumb": "Oven Repair",
    "img": "img-oven.jpg",
    "alt": "A freestanding oven with the door open and a baking tray inside",
    "answer": "An oven that will not heat usually has a failed heating element, a bad igniter, a blown fuse, or a control problem. An oven that heats unevenly often needs a recalibration, a new element, or a door that no longer seals. Electric and gas ovens fail in different places. Keep the breaker or the gas supply off before you test anything, and treat gas work as a job for a qualified technician.",
    "body": """
<h2>Identify whether your oven is electric or gas</h2>
<p>An electric oven has heating elements at the bottom and often at the top, and it uses a thermostat or a control board to cycle the heat. A gas oven has a burner, an igniter, a gas valve, and a thermocouple. The symptoms help you narrow the fault. An electric oven that is cold may have a dead element or a control problem. A gas oven that does not light may have a bad igniter or a gas supply issue. A gas oven that lights and then goes out may have a safety flame sensor problem.</p>
<table>
<tr><th>Symptom</th><th>Electric oven</th><th>Gas oven</th></tr>
<tr><td>No heat at all</td><td>Dead element, blown fuse, or control fault</td><td>No ignition, gas valve closed, or igniter fault</td></tr>
<tr><td>Heats, then shuts off early</td><td>Door seal or a thermostat issue</td><td>Flame sensor or thermocouple issue</td></tr>
<tr><td>Uneven baking</td><td>Element hot spot or calibration</td><td>Burner ports or a hot spot in the cavity</td></tr>
<tr><td>Will not light</td><td>Not applicable</td><td>Igniter, spark, or gas supply problem</td></tr>
<tr><td>Burner stays on</td><td>Control or relay fault</td><td>Gas valve or safety switch fault</td></tr>
</table>
<p>Look for the model number on the door frame or the back panel, and keep it handy when you buy parts. Check the breaker or the gas supply before you open anything. A gas oven should not be opened by someone who is not trained on gas fittings. If you smell gas, leave the area and call the gas utility or the fire department.</p>

<h2>Repair an electric oven that will not heat</h2>
<p>Test the elements first. A broil element is usually visible at the top, and a bake element is at the bottom. Unplug the oven or turn off the breaker, then inspect the element for cracks, blistering, or a broken wire at the terminals. A multimeter can check the resistance against the model's specification. An open element reads infinite or far above the normal range. Replace the element with the same type and check the terminal connections while the old one is out.</p>
<p>If both elements test good, the fault may be in the control board, the thermostat, or the wiring. A control board that loses power or a relay that does not close will leave the oven cold. Check for a blown fuse if the model has a service panel, and look for loose wires at the terminal block. Some ovens use a cooling timer or an inverter control that is not user-serviceable. If the display works but the elements stay cold, a technician can trace the circuit.</p>
<p>A bake element that glows but the oven stays cold may have a problem with the thermostat or the relay. A broil element that glows but the bake element does not may mean one circuit is open. Test each element on its own circuit when the manual allows it. Do not bypass a safety fuse or a thermal cutout to force the oven to run.</p>

<h2>Fix a gas oven that will not light</h2>
<p>A gas igniter should glow for a minute or two before the gas comes on. If it stays dark, the igniter may be weak, the spark may be bad, or the gas valve may not be getting power. Check the gas supply at the valve and the burner, and listen for the gas sound after the glow. An igniter that glows but never lights may need replacing, and the old one should not be reused.</p>
<p>The flame sensor detects the burn and resets the gas valve. A dirty or faulty sensor can cause the burner to light and then shut off after a few seconds. Clean the sensor with a soft cloth and a gentle cleaner, and test its resistance if the manual gives a value. If the sensor is worn out, replace it. Do not chip at the electrode or bend the sensor probe.</p>
<p>Gas work involves a fuel line and a combustion air path. If the burner is clogged with food or grease, clean the ports with a small wire or a pipe cleaner, following the manufacturer's instructions. If the gas smell is strong, or if you cannot find the source, stop and call the gas utility. Do not use a match to find a leak.</p>

<h2>Fix uneven baking and temperature drift</h2>
<p>An oven that bakes unevenly may have a hot spot, a worn element, or a calibration issue. Measure the temperature with an oven thermometer and compare it with the setting. A ten-degree difference is common in older ovens. If the oven runs hot or cold, run the calibration routine in the manual, or use a temporary offset setting if the control supports one.</p>
<p>Rotate the rack position if the recipe allows it, and use a pan that fits the oven without touching the walls. A pan that blocks air flow can slow the bake and cause uneven browning. If one side of the food browns first, the element may be failing or the rack may be too close to the back. Check the element for a hot spot while the oven is preheating.</p>
<p>A convection oven uses a fan to move air, and a blocked fan or a failed fan motor can cause uneven results. Check the fan guard for grease and debris. If the fan does not run, the oven may still heat, but the browning pattern will change. Do not run the oven with the fan guard removed.</p>

<h2>Repair a door seal, glass, or hinge problem</h2>
<p>A door seal that has shrunk or hardened lets heat escape, which raises energy use and can make the oven bake unevenly. Inspect the gasket around the door. If it is torn, flattened, or no longer compresses, replace it with a matching seal. Clean the channel before you install the new gasket, and check that it sits evenly on all sides.</p>
<p>A door that does not close tightly can warp the glass and let heat out. Hinge screws that have stripped need a repair kit or new screws, and a worn hinge may need replacement. If the door glass is cracked, stop using the oven until it is replaced, because a cracked pane can break under heat. A shop or a parts retailer can supply a glass panel for many models.</p>
<p>Check the door latch and the hinges before you blame the seal. A door that is misaligned by a few millimeters can leave a gap. Adjust the hinge according to the manual, and test the seal with a piece of paper. If the paper pulls out easily, the door is not sealing. Replace the seal rather than adding weatherstripping that may not fit the channel.</p>

<h2>Costs and when to call a technician</h2>
<p>An oven element commonly runs $30 to $120 for the part, and the repair may run $100 to $250 installed. A door seal may run $20 to $80. A gas igniter or a flame sensor often runs $50 to $150. A control board can run $150 to $400 or more, and a technician may charge a diagnostic fee. A repair is often worth it on a newer oven, but an older basic oven may be close to the price of a replacement.</p>
<p>Call a technician if you smell gas, if you see wiring damage, if the control board is wet, or if the oven will not hold temperature after you test the elements. Do not work on the gas side unless you are qualified. Turn off the breaker before you test an electric element, and let the oven cool completely. If the repair quote is close to the cost of a new oven, compare the two before you approve the work.</p>
""",
    "before": "Turn off the breaker or the gas supply before you test any part. Let the oven cool completely. Wear eye protection and heat-resistant gloves. Do not bypass a fuse, a thermal cutout, or a safety switch. If you smell gas, leave the area and call the gas utility.",
    "faqs": [
        ("Why is my electric oven not heating but the display is on?", "The most common cause is a failed heating element, but a blown fuse, a bad relay, or a control fault can do it. Test the element with a multimeter after the breaker is off. If the element tests good, the fault is likely in the control circuit."),
        ("Can I replace an oven element myself?", "Yes, on many models, if you turn off the power and follow the manual. Disconnect the power, remove the screws, and match the new element to the old one. Test the new element before you reconnect the wiring if the parts allow it."),
        ("Why does my gas oven light and then go out after a few seconds?", "A dirty or faulty flame sensor is a common cause. The sensor detects the flame and tells the valve to stay open. Clean the sensor gently, and replace it if it fails the resistance check. If the burner will not stay lit, stop using the oven."),
        ("How much does it cost to fix an oven?", "An element repair often runs $100 to $250 installed, a door seal may run $20 to $80, and a control board can run $150 to $400 or more. Get a quote that lists the diagnostic fee, the part, and the labor before you approve it."),
    ],
    "cta_title": "Compare oven repair options",
    "cta_text": "Browse more guides, or use these checks when you decide between a part replacement and a new oven.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair an Oven", "page202_oven-oven-repair.html"),
        ("How to Repair Common Appliances", "page134_appliances-appliance-repair.html"),
        ("How to Repair Common Home Appliances", "page146_appliances-appliance-repair-guide.html"),
        ("How to Repair a Computer", "page244_computer-computer-repair.html"),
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
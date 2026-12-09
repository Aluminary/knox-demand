"""Batch 60: rebuild the three thinnest article pages with the full article template.

Targets: garage door (page58), fireplace (page34), and jewelry (page204).
Each page is written from its own notes, not from the old blob.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page58_hvac-garage-repair.html",
    "url": "page58_hvac-garage-repair.html",
    "title": "How to Repair a Garage Door: Tracks, Springs, and Openers",
    "desc": "A garage door guide: check the opener, sensors, tracks, rollers, and springs, fix the safe parts yourself, and know when a technician should take over.",
    "h1": "How to Repair a Garage Door: Tracks, Springs, and Openers",
    "crumb": "Garage Door Repair",
    "img": "img-home-improvement.jpg",
    "alt": "A garage door in a driveway with a car parked beside it",
    "answer": "Most garage door problems are in the opener, the safety sensors, the tracks, or the rollers. Work the safe checks first, keep your hands clear of springs and cables, and call a technician for anything under tension.",
    "body": """
<h2>Start with the symptom, not the tool</h2>
<p>A garage door that will not open is usually an opener, sensor, or obstruction problem. A door that opens but is noisy, crooked, or slow is usually a roller, hinge, or track problem. A door that will not stay open is usually a spring or cable problem. The last two are the ones where a small mistake can cause serious injury, so the first decision is whether the door is under tension.</p>
<p>Use the table below to sort the symptom before you buy anything. It is a starting point, not a diagnosis.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>Safe first step</th></tr>
<tr><td>Opener lights on, door does not move</td><td>Power, battery, or safety sensor</td><td>Check the outlet, breaker, battery, and sensor alignment</td></tr>
<tr><td>Door reverses immediately</td><td>Object in path or misaligned sensor</td><td>Clear the area and clean or align the sensors</td></tr>
<tr><td>Door is crooked or one side is high</td><td>Broken cable, spring, or track damage</td><td>Stop using the opener and keep hands clear</td></tr>
<tr><td>Door is very loud or shudders</td><td>Worn rollers, hinges, or loose hardware</td><td>Inspect from a distance and tighten the hardware</td></tr>
<tr><td>Door will not stay open</td><td>Weak or broken spring</td><td>Call a technician and do not adjust the spring</td></tr>
<tr><td>Door opens slowly or unevenly</td><td>Roller or track problem</td><td>Check the rollers and track for debris or damage</td></tr>
</table>

<h2>Safe checks before you touch the door</h2>
<ul>
<li>Confirm the opener has power. Test the outlet with a lamp or a plug tester, and check the breaker if the unit is dead.</li>
<li>Replace the remote battery and try the wall button. If the wall button works and the remote does not, the problem is the remote or the receiver, not the door.</li>
<li>Look at the safety sensors. They are usually two small boxes on the tracks near the floor. The lenses should be clean and the lights should line up.</li>
<li>Clear the area. A child, a pet, a bicycle, or a pile of lumber can trip the safety reverse and make the door refuse to close.</li>
<li>Listen for the opener. A click with no movement often means the opener is engaged but the door is blocked. A hum with no click can mean a stripped gear or a power problem.</li>
<li>Do not force the door with the opener while it is off-track. Disengage the emergency release only if the manual tells you to, and keep the door under control.</li>
</ul>

<h2>Opener problems</h2>
<p>The opener is the least dangerous part of the system. Check the power, the backup battery, and the wall button before you touch the door. If the opener runs but the door does not move, the opener may be engaged while the door is blocked, or the door may be too heavy for the opener.</p>
<ul>
<li>Re-program the remote using the manufacturer's steps. Each model is different, and a new remote will not work with an old code.</li>
<li>Check the safety sensor indicators. Most openers flash or beep when the sensors are blocked or misaligned.</li>
<li>Test the safety reverse with a roll of paper or a soft block. The door should stop and reverse when it touches the object.</li>
<li>Check the opener's travel limits. A door that stops before it is fully closed may need the limit adjusted by the manufacturer's procedure, not by holding the wall button.</li>
<li>If the opener is old, noisy, or the gears are stripped, a replacement may be cheaper than a repair. Compare the cost with a new door if the door itself is worn.</li>
</ul>

<h2>Sensors, lights, and the safety reverse</h2>
<p>The safety sensors are a safety device, not a convenience. They keep the door from closing on a person or a pet. If they are misaligned, the door may reverse immediately or refuse to close. Clean the lenses with a soft cloth, make sure the indicator light is steady on both sides, and re-align the brackets with a screwdriver if the lights are flickering.</p>
<p>Do not bypass the sensors or tape the buttons together. A door that ignores a person in the path is a serious hazard. If the sensors will not align, replace the eyes or the brackets rather than disabling the feature.</p>

<h2>Tracks, rollers, and hinges</h2>
<p>The tracks guide the door. The rollers ride the track, and the hinges connect the sections. A worn roller, a loose hinge, or a bent track can make the door shudder, bind, or come off the track. Inspect the tracks from the side with a flashlight, look for dents, gaps, and loose brackets, and check the rollers for flat spots or cracks.</p>
<ul>
<li>Tighten the hinge and track bolts with the correct wrench. Overtightening can strip the bracket or bend the track.</li>
<li>Lubricate metal rollers and hinges with a silicone spray or white lithium grease. Use a light application, and wipe off the excess.</li>
<li>Do not use grease on nylon rollers. It attracts dirt and can dry the bearing. Use the manufacturer's recommended lubricant.</li>
<li>Check the weather seal at the bottom and sides. A torn seal lets water and pests in and can affect the door's balance.</li>
<li>If a roller is broken, replace it with the same size and type. A different roller size can make the door bind.</li>
</ul>

<h2>Springs and cables: the dangerous parts</h2>
<p>The springs and cables lift the door. A torsion spring sits above the door and twists as the door closes. Extension springs run along the tracks and stretch. Cables connect the springs or drums to the bottom brackets. All of these parts are under high tension, even when the door is closed.</p>
<p>Do not loosen the bolts on a torsion spring, do not try to rewind it, and do not touch the cables. A spring can release with enough force to break bones or cause a fatality. If a spring is broken, you may see a gap in the coil, a loud snap, or a door that is very heavy to lift. Call a garage door technician.</p>
<p>If you are considering a spring replacement, ask about the door's weight and the spring's wire diameter and length. The wrong spring can make the door too heavy or too light. A technician will set the tension with the proper tools and check the cables, drums, and rollers at the same time.</p>

<h2>Off-track or crooked door</h2>
<p>A door that is crooked, tilted, or off the track should not be used. Disengage the opener and stop forcing it. A cable that has come off the drum or a track that has pulled out of its bracket can get worse quickly. A technician can re-seat the door, replace the cable, and repair the track.</p>
<p>If the door is off-track but you must move it for a safety reason, follow the manufacturer's manual and keep the door controlled. Do not walk under a door that is supported only by a cable or a spring. If you cannot see how the door is held up, treat it as unstable.</p>

<h2>Noise, vibration, and wear</h2>
<p>A noisy garage door is often a maintenance issue. Worn rollers, loose hinges, and a dry chain can make a lot of sound. Tighten the hardware, lubricate the moving parts, and check the rollers for wear. If the noise is a metallic scraping or a grinding sound, stop using the door and inspect the track and rollers.</p>
<p>Vibration can also come from an unbalanced door. A door that is too heavy for the opener may vibrate and wear the opener. A technician can check the balance with the door disengaged. A properly balanced door should stay in place when you lift it halfway by hand, with the opener disconnected.</p>

<h2>What it costs</h2>
<p>Costs vary by door size, material, and whether the work is one visit or a full repair. The ranges below are typical for a standard two-car door in Knoxville. A custom door, a wood door, or a heavy insulated door can cost more.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic call</td><td>$50–150</td></tr>
<tr><td>Sensor replacement</td><td>$20–150</td></tr>
<tr><td>Remote or keypad repair</td><td>$20–100</td></tr>
<tr><td>Roller replacement, set</td><td>$100–250</td></tr>
<tr><td>Hinge or bracket repair</td><td>$75–200</td></tr>
<tr><td>Track adjustment</td><td>$100–300</td></tr>
<tr><td>Torsion spring replacement</td><td>$150–400</td></tr>
<tr><td>Extension spring replacement</td><td>$100–250</td></tr>
<tr><td>Cable replacement</td><td>$150–350</td></tr>
<tr><td>Off-track repair</td><td>$200–600</td></tr>
<tr><td>Opener repair or replacement</td><td>$200–600</td></tr>
<tr><td>Full door replacement</td><td>$800–2,500+</td></tr>
</table>

<h2>When to call a professional</h2>
<ul>
<li>The door is off-track, crooked, or will not stay open.</li>
<li>A spring or cable is broken, frayed, or has come loose.</li>
<li>The door is very heavy to lift by hand, or the opener strains every time it runs.</li>
<li>The tracks are bent, the brackets are loose, or you cannot see how the door is supported.</li>
<li>The opener has electrical damage, a burnt smell, or repeated circuit breaker trips.</li>
<li>You have replaced a roller or hinge before and the door still binds.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Older Knoxville homes may have a single-car door with a light wood or aluminum construction, or a two-car door with an insulated steel panel. The door weight changes the spring and opener requirements, so measure the door and check the manual before buying parts. Humidity and hard winter freezes can affect the seals and the tracks, so inspect the bottom weather seal before the cold season. If the garage is attached to the house, keep the door clear of stored items and check the fire separation and ventilation.</p>
""",
    "faqs": [
        ("Why won't my garage door open?",
         "Check the opener power, the remote battery, the wall button, and the safety sensors first. A clear path and aligned sensors solve many no-opener problems."),
        ("Can I replace a garage door spring myself?",
         "No. Torsion and extension springs are under high tension and can cause serious injury. Use a trained technician with the right tools."),
        ("Why does my garage door reverse after opening?",
         "Usually an obstruction, a misaligned safety sensor, or a travel limit that is set too short. Clear the path, clean and align the sensors, and adjust the limits only if you know the procedure."),
        ("How do I know if my garage door is balanced?",
         "Disengage the opener and lift the door halfway by hand. It should stay in place with steady effort. If it slides down or feels very heavy, the spring or cables need checking."),
    ],
    "before": "Keep the door closed and the opener locked out if a spring or cable is broken or the door is off-track. Do not loosen the track brackets or the spring anchor to test the door.",
    "cta_title": "Get a garage door quote before the door fails",
    "cta_text": "Ask for the spring type, the door weight, the warranty, and whether the quote includes parts and labor. A door that is close to failing is safer to replace than to keep repairing.",
    "related": [
        ("Garage Heating: Heater Types, Sizing, and Safe Installation", "page63_hvac-garage-repair.html"),
        ("How to Repair a Heat Pump", "page31_hvac-heat-pump-repair.html"),
        ("How to Install a Thermostat", "page35_hvac-thermostat-installation.html"),
        ("How to Repair a Boiler", "page27_hvac-boiler-repair.html"),
        ("How to Repair HVAC Ducts and Air Flow", "page33_hvac-duct-repair.html"),
    ],
})

PAGES.append({
    "file": "page34_fireplace-fireplace-repair.html",
    "url": "page34_fireplace-fireplace-repair.html",
    "title": "How to Repair a Fireplace: Fix Draft, Firebox, and Liner",
    "desc": "A fireplace guide: diagnose smoke, weak draft, and heat loss, inspect the damper and cap, and know when a cracked firebox or liner needs a chimney pro.",
    "h1": "How to Repair a Fireplace: Fix Draft, Firebox, and Liner",
    "crumb": "Fireplace Repair",
    "img": "img-fireplace.jpg",
    "alt": "A wood fireplace with a stone surround and a open hearth",
    "answer": "Most fireplace smoke or weak-draft problems are airflow or blockage issues. Clean, inspect, and open the damper first; cracked fireboxes, failed liners, and masonry movement need a professional.",
    "body": """
<h2>How a fireplace moves heat</h2>
<p>A wood fireplace pulls air up the flue and radiates heat into the room. The draft depends on the flue, the damper, the chimney, and the air supply. If the flue is cold or the house is too tight, smoke can spill into the room. A gas fireplace uses a burner, a vent or ventless heat exchanger, and a control system. The repair is different for each type, so identify the unit before you touch anything.</p>

<h2>Start with the symptom</h2>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>Safe first step</th></tr>
<tr><td>Smoke into the room</td><td>Draft, damper, cap, or blockage</td><td>Open the damper, check the cap, and have the flue inspected</td></tr>
<tr><td>Weak burn or low heat</td><td>Wet wood, restricted air, or a cold flue</td><td>Use dry seasoned wood and check the damper and air supply</td></tr>
<tr><td>Heat loss up the chimney</td><td>Open damper, poor seal, or a wide firebox opening</td><td>Close the damper when not in use and check the glass or door gasket</td></tr>
<tr><td>Cracked firebox or mortar</td><td>Structural or safety issue</td><td>Stop using it and call a mason or chimney pro</td></tr>
<tr><td>Debris or an animal in the flue</td><td>Blockage or nest</td><td>Call a chimney sweep and do not chase it from below</td></tr>
<tr><td>Smell of gas</td><td>Gas leak or venting problem</td><td>Leave the area and call the gas utility or a pro</td></tr>
</table>

<h2>Inspect the firebox and the opening</h2>
<p>Look at the firebox with a flashlight. Check the firebricks for cracks or spalling, the mortar joints for crumbling, and the metal frame for rust or gaps. Look at the door gasket and the glass if the unit has them. A small crack in a firebrick may be repaired; a crack that goes through the masonry or the liner is a different job.</p>
<p>Do not use a fireplace with a cracked firebox, a missing liner, or a door that does not seal. Heat and carbon monoxide can find a path that the smoke path does not show. If you are not sure, stop and get an inspection.</p>

<h2>Damper, flue, and cap</h2>
<p>The damper is the metal plate at the top of the firebox or at the base of the flue. It should open when you burn and close when you do not. A stuck damper can cause smoke spillage or heat loss. A flue that is full of creosote or a nest can block the draft. The cap keeps rain and animals out and should be intact.</p>
<ul>
<li>Open the damper before you light a fire, and close it when the fire is out if the manufacturer recommends it.</li>
<li>Have the flue swept and inspected at least once a year, and after any chimney fire or storm damage.</li>
<li>Check the cap for dents, loose mesh, or a nested animal. A cap that is off its brackets can fall.</li>
<li>Do not burn trash, treated wood, or wet wood. They add creosote and can damage the flue.</li>
<li>Use a spark screen or a door screen if the fireplace has an open front.</li>
</ul>

<h2>Draft problems: the usual suspects</h2>
<p>A weak draft is often a combination of a cold flue, a tight house, and a damper that is not fully open. Light a rolled-up newspaper near the damper opening and watch the smoke rise. If the smoke goes down into the room, the flue is not drawing.</p>
<ul>
<li>Wet wood burns cooler and creates more smoke. Season hardwood for at least six to twelve months and keep the moisture content below about 20 percent.</li>
<li>A closed or partially closed damper will smother the fire.</li>
<li>A downdraft can come from a windy night or a nearby tall building. A top-sealing damper or a draft stopper may help, but test it.</li>
<li>A house that is too tight can lack make-up air. An open window or an outside air source may be needed.</li>
<li>A blockage in the flue, a bird nest, or a fallen brick can stop the draft. Only a sweep should clear a suspected blockage.</li>
</ul>

<h2>Firebox and masonry repairs</h2>
<p>Small mortar repairs and loose firebrick replacements are common. A mason or a chimney pro can repoint the joints, replace a damaged brick, and repair the firebox liner. Structural cracks, a leaning chimney, or a cracked liner are not DIY repairs. They need an evaluation and a plan.</p>
<p>If you patch mortar, use a heat-resistant mix and follow the manufacturer's instructions. Do not fill a crack with ordinary caulk or grout. A repair that looks good on the surface can hide a problem behind the masonry.</p>

<h2>Gas, electric, and ventless units</h2>
<p>Gas fireplaces have a burner, a gas valve, and a vent or ventless heat exchanger. Never attempt a gas repair yourself. If you smell gas, leave the area and call the gas utility. A licensed technician should check the gas line, the burner, and the venting.</p>
<p>Ventless units need proper clearances, a working oxygen depletion sensor, and annual service. They are not for every room, and they produce moisture and combustion byproducts. Follow the manufacturer's placement and maintenance rules. Electric fireplaces are the simplest to repair, but the heating element, controls, and wiring still need care.</p>

<h2>What it costs</h2>
<p>Prices depend on the type of fireplace, the accessibility of the chimney, and whether the work is a repair or a replacement. The ranges below are typical for a standard wood-burning fireplace in the Knoxville area.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Chimney inspection or sweep</td><td>$150–400</td></tr>
<tr><td>Damper repair or replacement</td><td>$100–500</td></tr>
<tr><td>Cap or rain cover</td><td>$100–400</td></tr>
<tr><td>Firebox repointing</td><td>$500–2,500</td></tr>
<tr><td>Firebrick or fireclay repair</td><td>$300–1,500</td></tr>
<tr><td>Liner inspection</td><td>$150–400</td></tr>
<tr><td>Liner replacement</td><td>$2,000–5,000</td></tr>
<tr><td>Full rebuild</td><td>$5,000–15,000+</td></tr>
<tr><td>Gas firebox or burner repair</td><td>$300–1,500</td></tr>
<tr><td>Ventless unit service</td><td>$150–500</td></tr>
<tr><td>Masonry tuckpointing</td><td>$500–3,000</td></tr>
<tr><td>Door gasket and glass repair</td><td>$100–400</td></tr>
</table>

<h2>When to call a professional</h2>
<ul>
<li>You see a crack in the firebox, a missing liner, or masonry movement.</li>
<li>Smoke or carbon monoxide enters the room, or you smell gas.</li>
<li>The flue is blocked, the cap is damaged, or you hear a chimney fire.</li>
<li>The damper is stuck or the firebox needs a repointing or rebuild.</li>
<li>You are installing a new fireplace, insert, or venting system.</li>
<li>You cannot see into the flue or the firebox from a safe position.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Older Knoxville homes may have a masonry chimney with a clay tile liner, a metal flue, or no liner at all. The type of liner and the condition of the flue determine what repairs are possible. Humidity and seasonal freeze-thaw cycles can open mortar joints and damage the cap. Have the chimney inspected before the heating season, and keep a fire extinguisher and a smoke alarm near the room. If you burn wood, store it covered and off the ground, and use a spark screen even with a screen door.</p>
""",
    "faqs": [
        ("Why does my fireplace smoke into the room?",
         "Usually draft, a closed or partially closed damper, a cold flue, or a blockage. Open the damper, check the cap, and have the flue inspected if the problem continues."),
        ("Can I repair a cracked firebox myself?",
         "Small mortar patches may be a DIY job, but structural cracks, liner damage, and masonry movement need a mason or chimney professional."),
        ("How often should a chimney be inspected?",
         "At least once a year, and after any chimney fire, storm damage, or change in the heating system. A sweep is not the same as a safety inspection."),
        ("What causes a weak draft in a fireplace?",
         "Wet wood, a closed damper, a cold flue, a downdraft, a blocked flue, or a house that lacks make-up air."),
    ],
    "before": "Stop using the fireplace if you see a crack in the firebox, hear popping or report a chimney fire, or smell gas. Keep children and pets out of the room and call a qualified chimney or mason.",
    "cta_title": "Schedule a chimney inspection before the next fire",
    "cta_text": "Ask for a level 2 inspection if the liner or masonry is in question, and get the report in writing. A sweep is not the same as a safety inspection.",
    "related": [
        ("Fireplace Repair: Diagnose the Problem Before You Buy Parts", "page40_fireplace-fireplace-repairs.html"),
        ("How to Repair HVAC Ducts and Air Flow", "page33_hvac-duct-repair.html"),
        ("How to Repair a Heat Pump", "page31_hvac-heat-pump-repair.html"),
        ("How to Repair a Boiler", "page27_hvac-boiler-repair.html"),
        ("How to Install a Thermostat", "page35_hvac-thermostat-installation.html"),
    ],
})

PAGES.append({
    "file": "page204_jewelry-jewelry-repair.html",
    "url": "page204_jewelry-jewelry-repair.html",
    "title": "How to Repair Jewelry: Loose Stones, Clasps, and Sizing",
    "desc": "A practical jewelry repair guide: clean and inspect the piece, reset loose stones, replace a worn clasp, and learn when sizing or stone work needs a jeweler.",
    "h1": "How to Repair Jewelry: Loose Stones, Clasps, and Sizing",
    "crumb": "Jewelry Repair",
    "img": "img-jewelry.jpg",
    "alt": "A pair of gold earrings and a ring laid on a soft cloth",
    "answer": "Most jewelry repairs are loose stones, worn clasps, tarnish, or sizing. Clean and inspect first; prong work, soldering, and resizing need a jeweler, especially on valuable pieces.",
    "body": """
<h2>What counts as jewelry repair</h2>
<p>A loose stone, a worn clasp, a broken chain, tarnish, a bent earring back, or a ring that no longer fits. These are small repairs with a wide cost range. The value of the piece and the type of stone matter more than the size of the job. A cheap repair on a costume necklace is not the same job as a repair on an engagement ring.</p>

<h2>What you need</h2>
<ul>
<li>A soft, lint-free cloth for polishing. A microfiber cloth is a safe default.</li>
<li>The right cleaner for the metal and stone. Mild dish soap and warm water work for many hard stones.</li>
<li>Cotton swabs, a small bowl, and a magnifying glass or a phone camera with a zoom.</li>
<li>Fine tweezers for small parts, and a soft tray or towel to keep pieces from rolling.</li>
<li>A jeweler's loupe if you have one. It makes prong wear and small cracks easier to see.</li>
<li>Avoid toothpaste, baking soda, and harsh dips on soft or treated stones. They can dull or damage the surface.</li>
</ul>

<h2>Loose stones</h2>
<p>A loose stone is the most common jewelry repair. Inspect the setting with a magnifier. Look for bent prongs, worn prong tips, a cracked setting, or a stone that moves when you gently tilt it with tweezers. Do not pull on the stone or try to tighten the prongs with pliers. A prong can bend further or snap, and a stone can fall out.</p>
<p>A jeweler can re-tip the prongs, replace a broken prong, or reset the stone. The right fix depends on the metal, the setting style, and the stone. Some stones are brittle and should not be levered. If the setting is cracked, the stone may need to be removed and the setting repaired before it is re-set.</p>

<h2>Clasps, springs, and chains</h2>
<p>A clasp that opens by itself is usually worn or bent. A spring ring can lose tension, and a lobster clasp can stop latching. A jeweler can replace the clasp with a new one of the same size and style. A broken chain is more involved: the links may be soldered, and the repair depends on whether the chain is cable, curb, or ball.</p>
<p>Do not use super glue on a clasp or a chain. Glue can look fine for a week and then fail, and it can damage the metal or the stone. A jeweler can solder or crimp a replacement link and test the closure.</p>

<h2>Tarnish and cleaning</h2>
<p>Silver tarnish is a chemical reaction with sulfur and air, not dirt. A silver polishing cloth can restore shine on plain silver. Gold and platinum usually need only a soft cloth and mild soap. Brass and copper can tarnish and may need a metal polish, but test a hidden area first.</p>
<ul>
<li>Use warm water and a drop of mild dish soap for most hard stones and metals. Rinse well and dry with a soft cloth.</li>
<li>Avoid soaking pearls, opals, emeralds, turquoise, and other soft or porous stones. They can absorb water or be damaged by chemicals.</li>
<li>Do not use an ultrasonic cleaner on stones with fractures, treatments, or soft settings unless the jeweler approves it.</li>
<li>Keep jewelry away from chlorine, sunscreen, hairspray, and hand soap. These can dull finishes and damage stones.</li>
<li>Put jewelry on last and take it off first. It keeps creams, perfume, and sweat off the piece.</li>
</ul>

<h2>Sizing rings and bracelets</h2>
<p>A ring that is too tight can leave marks and make it hard to remove. A ring that is too loose can spin or fall off. A jeweler can size a ring by cutting and adding metal, or by using a sizing bead or a stretch. The right method depends on the band width, the stone, and the metal.</p>
<p>Do not use a DIY sizing kit on a valuable ring. The kit can stretch the band unevenly, weaken the shank, or crack a stone. Sizing a bracelet is similar: the clasp and the links must be checked, and a bracelet with a fine chain may need a different approach.</p>

<h2>Stones and metals: what to avoid</h2>
<p>Pearls, opals, turquoise, emeralds, and moonstone are sensitive to chemicals, heat, and sudden changes. Treat them gently and ask before using any cleaner. Plated metals and gold-filled pieces can wear through over time, and a repair that removes the plating may not be worth it on a low-value piece.</p>
<p>If you are not sure what the metal or stone is, take the piece to a jeweler for identification. A simple test can change the whole repair plan. Keep the receipt, the appraisal, or the original packaging if you have it.</p>

<h2>What it costs</h2>
<p>Costs depend on the metal, the stone, the setting, and whether the repair is a quick adjustment or a full rebuild. The ranges below are typical for a standard piece in Knoxville. Antique or one-of-a-kind work can cost more.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Cleaning and polishing</td><td>$0–50</td></tr>
<tr><td>Loose stone retip</td><td>$25–100</td></tr>
<tr><td>Stone reset</td><td>$50–300</td></tr>
<tr><td>Clasp replacement</td><td>$25–150</td></tr>
<tr><td>Spring ring repair</td><td>$20–100</td></tr>
<tr><td>Chain re-solder or replacement</td><td>$50–400</td></tr>
<tr><td>Ring sizing up or down</td><td>$50–200</td></tr>
<tr><td>Bracelet sizing</td><td>$50–250</td></tr>
<tr><td>Earring back or post repair</td><td>$10–50</td></tr>
<tr><td>Jeweler appointment or estimate</td><td>$25–75</td></tr>
<tr><td>Antique or delicate piece</td><td>$100–500+</td></tr>
<tr><td>Chain replacement with clasp</td><td>$75–300</td></tr>
</table>

<h2>When to take it to a jeweler</h2>
<ul>
<li>A stone is loose, falling out, or sitting unevenly.</li>
<li>A prong is bent, broken, or missing.</li>
<li>A clasp, spring, or chain is broken or no longer closes securely.</li>
<li>The ring or bracelet needs resizing, especially on a valuable piece.</li>
<li>The metal is plated, the stone is treated, or you are unsure of the material.</li>
<li>The piece is antique, sentimental, or insured.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Local jewelers can often retip a setting, replace a clasp, and size a ring without sending the piece out. Ask for a written estimate, the metal and stone type, and the turnaround time. If the piece is valuable, ask whether the repair is insured and get a receipt. For antique pieces, a jeweler who works with period settings is a better choice than a general repair shop.</p>
""",
    "faqs": [
        ("Can I tighten a loose stone myself?",
         "No. Prongs need proper tools and a secure setting. A jeweler should re-tip or reset the stone, especially on a valuable piece."),
        ("How do I clean jewelry without damaging it?",
         "Use the right cleaner for the metal and stone. Mild soap and water work for many hard stones. Avoid harsh chemicals, and do not ultrasonic clean fragile or treated stones."),
        ("Can a ring be resized?",
         "Yes, by a jeweler. Very large or very small sizes, wide bands, and some stones may limit the options, and the metal type matters."),
        ("When should a jeweler repair a piece?",
         "For loose stones, bent prongs, broken clasps or chains, sizing, valuable pieces, and anything you are not sure about."),
    ],
    "before": "Stop wearing a piece with a loose stone, a bent prong, or a broken clasp. Keep it in a soft pouch, away from other jewelry, and do not use glue or super glue unless the jeweler approves it.",
    "cta_title": "Take loose stones and broken clasps to a jeweler",
    "cta_text": "Ask for a written estimate, the metal and stone type, and the turnaround time. Get the piece receipted or insured if it is valuable.",
    "related": [
        ("Jewelry Repair: Check the Setting, the Clasp, and the Fit", "page210_jewelry-jewelry-repairs.html"),
        ("How to Repair a Garage Door: Tracks, Springs, and Openers", "page58_hvac-garage-repair.html"),
        ("How to Repair a Fireplace: Fix Draft, Firebox, and Liner", "page34_fireplace-fireplace-repair.html"),
        ("Garage Heating: Heater Types, Sizing, and Safe Installation", "page63_hvac-garage-repair.html"),
        ("How to Repair HVAC Ducts and Air Flow", "page33_hvac-duct-repair.html"),
    ],
})

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    low = p["body"].lower()
    found = [w for w in AI_WORDS if w in low]
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    assert "\u2014" not in p["body"] and "\u2014" not in p["desc"] and "\u2014" not in p["title"], p["file"] + " has em dash"
    assert "\u2014" not in p["answer"], p["file"] + " answer em dash"
    t, d = p["title"], p["desc"]
    print(f"{p['file']}: title={len(t)} desc={len(d)} faqs={len(p['faqs'])} related={len(p['related'])}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert len(p["faqs"]) == 4, p["file"] + " faq count"
    assert len(p["related"]) == 5 and len({u for _, u in p["related"]}) == 5, p["file"] + " related count"
    for _, u in p["related"]:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    assert p["file"] not in {u for _, u in p["related"]}, p["file"] + " self-linked"
    print(f"  ok rows={p['body'].count('<tr>')}")

for p in PAGES:
    h = render(p)
    with open(os.path.join(CONTENT, p["file"]), "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")

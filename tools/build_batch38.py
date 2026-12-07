"""Batch 38: camera, HVAC duct, and furnace repair guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page310_camera-camera-repairs.html",
    "url": "page310_camera-camera-repairs.html",
    "title": "Security Camera Repair: Power, Lens, and Network Fixes",
    "desc": "A camera that goes offline or loses image is often a power, lens, or network fault. Check the adapter, cable, card, and app settings before replacing the unit.",
    "h1": "How to Repair a Security Camera: Diagnose the Fault First",
    "crumb": "Security",
    "img": "img-security-camera.jpg",
    "alt": "An outdoor security camera mounted under the eave with its lens facing a driveway",
    "answer": "Most security camera failures are power, network, storage, or image problems. The camera itself is often fine. Start with the power adapter and the network connection, then the lens and the recording settings. Sealed lenses, damaged antennas, and NVR or DVR work usually need a technician.",
    "body": """
<h2>What camera repair covers</h2>
<p>Security cameras come in wired and wireless models. A wired camera uses power over Ethernet or a separate adapter and a cable that carries video. A wireless camera uses Wi-Fi and its own power adapter. Either type can fail in the power supply, the network connection, the lens, the sensor, the storage, or the housing. Repair usually means fixing the part that failed or restoring the connection. It rarely means rebuilding the camera.</p>
<p>The first split is whether the camera is on the network and recording but the picture is bad, or the camera is not visible at all. A camera that shows an offline icon may have no power, a bad cable, a router change, or an IP address conflict. A camera that is online but blurry has a lens, focus, lighting, or resolution problem. A camera that is online and sharp but not recording has a storage, settings, or camera-side problem. Those are different jobs, and mixing them wastes time.</p>

<h2>Start with the symptom</h2>
<p>Write down what the app or the NVR shows. Is the camera offline, online with no video, online with a frozen image, or online with audio but no video? Note when it happens. Does it drop at the same time each day, when the furnace or air conditioner runs, or during rain? A camera that loses power when the furnace starts may be sharing a circuit or a bad outlet. A camera that goes dark in rain may have a water intrusion or cable problem. A camera that works for a week and then dies may have a failing power adapter.</p>
<p>Check the camera's LED if it has one. Solid, blinking, and off mean different things, and the meaning is in the manufacturer's manual. A camera with no light at all is usually a power problem. A camera with a blinking light may be trying to connect. A camera with a steady light may be powered but stuck. Do not guess from the color alone.</p>

<h2>Check power before anything else</h2>
<p>Confirm the camera is getting power at the adapter or the PoE injector. For a plug-in camera, use a known-good adapter of the same voltage and current. A replacement that is too low on amperage can run for a while and then fail. A replacement with the wrong voltage can damage the camera. Check the polarity marking on the barrel jack and match it. Do not assume that any 12-volt adapter will work.</p>
<p>For a PoE camera, the injector or switch supplies the power. Check the injector's status lights, the cable, and the switch port. A bad PoE injector is common and looks exactly like a dead camera. Test the injector with a meter if you have one, or swap it with a known-good unit. A damaged Ethernet cable can also carry data but not enough power, or neither. Replace the cable with a known-good Cat5e or Cat6 cable before you replace the camera.</p>
<p>Inspect the power outlet and the circuit. A camera on the same circuit as a motor or a heater may reset when the motor starts. If the camera drops at the same time as a large appliance, move it to another circuit or use a separate outlet. Do not overload an outlet or a power strip. If the outlet is loose or warm, stop and have it checked.</p>

<h2>Fix image and lens problems</h2>
<p>Turn the camera off before you clean the lens. Use a clean microfiber cloth and, if the manual allows, a lens cleaner made for optics. Blow off dust first with a blower, then wipe gently in one direction. Do not use paper towels, tissues, or a shirt. Those can scratch the coating or the glass. Do not spray cleaner directly on the lens. Apply it to the cloth if the manufacturer recommends it.</p>
<p>A blurry image can be a lens that is out of focus, a dirty lens, a camera that is too far away, or a resolution setting that is lower than you think. Some cameras have a motorized lens or a focus ring. Do not force a focus ring on a fixed lens. If the image is sharp in daylight but dark at night, the camera may be struggling with low light or the IR illuminators may be blocked or failing. Check that nothing is in front of the IR cover and that the camera is not inside a housing that blocks the infrared.</p>
<p>A cracked lens or a lens that has come loose is a replacement job. The lens is often sealed to the housing, and opening it can let in moisture. A camera with a scratched lens in the center of the frame may still be usable for overview, but it is not a fix. If the image has a purple or green tint, or if the image flickers, the camera or the cable may have a fault. That is a diagnosis for the manufacturer or a technician.</p>

<h2>Fix network and recording problems</h2>
<p>If the camera is online but the app cannot see it, confirm that the camera and the phone or computer are on the same network. Many systems use a cloud service or a local app, and the two must match. Check the router's DHCP client list for the camera's address. If the camera has a fixed address, make sure it does not conflict with another device. A router change, a new firewall rule, or a guest network can hide the camera.</p>
<p>For a camera on a 2.4 GHz network only, confirm the router is broadcasting that band. Some cameras will not join a 5 GHz-only network. If the camera drops when the router reboots, check whether it has a static IP or a DNS setting that the new router does not provide. A factory reset and re-add is sometimes the fastest fix, but it erases the camera's settings and any local recordings.</p>
<p>Check the SD card. A card that is full, corrupted, or not seated can stop recording. Format the card in the camera, not on the computer, if the manual allows it. Format only after you have copied any footage you need. A failing card may work for a while and then drop frames or stop. Test a different card if you can. If the camera records to an NVR or a cloud account, check the storage and the subscription, not just the camera.</p>
<p>Audio problems are separate. A camera with video but no sound may have a muted microphone, a wrong input, a damaged mic, or a cable that does not carry audio. Check the app's audio settings and the speaker test. If the camera has a two-way audio feature, the mic and speaker may be on the same cable. A technician can test the cable and the board.</p>

<h2>Weather, mounting, and physical damage</h2>
<p>Outdoor cameras need drainage and a clear path for water. A camera mounted with the lens facing straight up can collect water and debris. A mount that leaks into the housing can fog the lens or short the board. If the housing is cracked or the gasket is torn, seal it with a product made for outdoor enclosures, or replace the camera. Do not use generic silicone on electrical contacts.</p>
<p>Check the mount and the cable. A camera that vibrates or drifts may have loose mounts. Tighten the hardware with the right tool, and use threadlocker only if the manufacturer allows it. A cable that is pinched in a window frame or a roof edge can fail slowly. Replace a damaged cable with a UV-rated outdoor cable and a proper connector. Do not run a power cable and a data cable in a way that creates a short or a trip hazard.</p>
<p>If the camera has been struck, dropped, or exposed to a fire or flood, the electronics may be damaged even if the picture looks okay. A camera that survived but has a cracked housing should be replaced or professionally sealed. Water inside a camera does not always show on the lens right away.</p>

<h2>What you cannot fix at home</h2>
<p>A sealed camera with a failed image sensor, a failed board, or a cracked lens is usually not repairable by a homeowner. The cost of parts and labor often approaches the cost of a new camera. A professional can sometimes replace a lens or a board, but the unit may be under warranty or may not be worth repairing. If the camera is part of a multi-camera NVR system, a failure may affect the recorder or the network rather than the camera itself. Test the other cameras before you conclude that one camera is bad.</p>
<p>Do not open a camera that is under warranty, and do not poke at the sensor or the board. Static electricity and bent pins can cause faults that are hard to diagnose. If you are not comfortable working near power, at height, or with cables you cannot identify, stop. A camera mount two stories up is a fall hazard, and a camera near a roof edge is worse.</p>

<h2>What camera repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Clean lens and recheck image</td><td>Free to $25 DIY</td></tr>
<tr><td>Replace SD card or power adapter</td><td>$10-$40 depending on the part</td></tr>
<tr><td>Readdress the camera on the network</td><td>Free to $100 in labor</td></tr>
<tr><td>Replace a camera</td><td>$40-$300 depending on resolution and features</td></tr>
<tr><td>Replace or repair an NVR or DVR</td><td>$150-$1,000+ depending on the system</td></tr>
<tr><td>Professional install or cable run</td><td>$150-$500+ depending on the distance and the surface</td></tr>
</table>
<p>Prices vary by camera type and by whether the work is a swap or a diagnosis. A camera replacement is often cheaper than repairing a sealed unit. Ask whether the quote includes the mount, the cable, and the configuration, and whether the new camera works with your existing recorder. A new camera that needs a new NVR is not a like-for-like repair.</p>

<h2>When to stop and call a technician</h2>
<p>Stop if the camera is mounted high, if the cable runs through a wall or ceiling, if the unit is under warranty, or if the problem is in the NVR or the network rather than the camera. Stop if you smell burning, if the housing is hot, or if the camera has water inside. Those are not lens-cleaning jobs. A technician can test the power, the cable, and the recorder, and can tell you whether repairing the camera makes sense or whether a replacement is the better spend.</p>
""",
    "before": "Unplug the camera before you clean the lens or inspect the cable. Match the replacement adapter's voltage and polarity, and use a known-good Ethernet cable for PoE. Stop at a sealed camera, a cracked housing, a damaged cable inside a wall, or a fault in the NVR.",
    "faqs": [
        ("Why is my security camera offline?", "Check power first. Confirm the adapter or PoE injector is working, the cable is seated, and the outlet is live. Then check the router, the camera's IP address, and whether the camera and your phone are on the same network. A camera that was working until a router change often needs to be re-added."),
        ("How do I fix a blurry camera image?", "Clean the lens with a microfiber cloth after blowing off dust. Confirm the resolution and focus settings, and check that the camera is not too far away or looking into a bright light. At night, check that the infrared cover is clear. A blurry image that stays blurry after cleaning may be a sensor or lens problem."),
        ("Why is my camera not recording?", "Check the SD card's free space and seating, and format the card in the camera if needed. Confirm the recording schedule and storage settings in the app. If the camera records to an NVR, check the NVR's storage and the camera's assigned channel. A full or failing card is a common cause."),
        ("Should I repair my camera or replace it?", "Replace it if the lens is cracked, the board is failed, or the repair cost is close to the price of a new camera. Repair makes sense for a power adapter, an SD card, a cable, or a configuration issue. Compare the cost of the repair with the value of the footage and the age of the camera."),
    ],
    "cta_title": "Keep your cameras recording",
    "cta_text": "Browse more security and home repair guides, or bring a camera with a recurring fault to a technician who can test the power and the network.",
    "related": [
        ("How to Repair a Phone: Screens, Batteries, and Charging", "page290_phone-phone-repairs.html"),
        ("Computer Repair: Diagnose Power, Storage, Heat, and Software", "page250_computer-computer-repairs.html"),
        ("How to Repair Common Appliances: Washers, Dryers, and More", "page134_appliances-appliance-repair.html"),
        ("How to Repair a Watch: Battery, Strap, and Crystal", "page170_watch-watch-repairs.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
    ],
})

PAGES.append({
    "file": "page46_hvac-duct-repair.html",
    "url": "page46_hvac-duct-repair.html",
    "title": "Fix HVAC Ducts: Seal Leaks, Rehang Flex, and Restore Flow",
    "desc": "Airflow is often weak because ducts leak or come loose. Check simple causes, seal accessible joints with mastic, and know when a pro must replace the run.",
    "h1": "How to Repair HVAC Ductwork and Restore Airflow",
    "crumb": "HVAC",
    "img": "img-air-duct.jpg",
    "alt": "A section of flexible HVAC duct in an attic with a metal connector and sealant",
    "answer": "Poor airflow is often blocked registers, a dirty filter, or leaky joints in accessible ductwork. Fix the simple causes first. Seal accessible joints with mastic or UL-listed foil tape, support sagging flex duct, and insulate ducts in unconditioned space. Crushed, undersized, or hidden ductwork needs a technician.",
    "body": """
<h2>What duct repair covers</h2>
<p>Ductwork moves air from the furnace or air handler to the rooms and returns air back. A typical system has supply trunks, branch runs, flex duct, registers, and a return path. Repair covers accessible joints, disconnected sections, crushed flex, leaks at the plenum, insulation gaps, and register or grille problems. It does not cover changing the size of a trunk inside a wall, replacing a furnace, or fixing a refrigerant problem. Those are different jobs.</p>
<p>The goal is to move the same amount of air with less loss. A duct system can lose a large share of its airflow through joints that are not sealed, especially in attics and crawl spaces. If one room is weak while others are strong, the problem may be a closed damper, a blocked register, a collapsed flex run, or a return path that cannot keep up. If all rooms are weak, the filter, the blower, the coil, or the equipment is more likely the cause.</p>

<h2>Diagnose before you open anything</h2>
<p>Note which rooms are weak, which are strong, and whether the problem is hot or cold air. Feel the air at each supply register with a tissue or a piece of thin tape. A weak flow at one register points to that run, a closed damper, or a blocked grille. Weak flow at every register points to the filter, the blower, the coil, the ductwork, or the equipment. Compare the supply and the return. If the return is restricted, the system cannot push air out even if the supply is open.</p>
<p>Change the filter first. A dirty filter reduces airflow and can make the blower work harder, but it rarely causes a single weak room. Check that all registers and return grilles are open and not blocked by furniture, rugs, or stored items. A closed register in one room can increase pressure elsewhere and make that room's flow worse. Do not close more than a couple of vents in a system that was balanced for the whole house.</p>
<p>Look for obvious damage in accessible areas. Flex duct can be crushed where it bends around a joist, kinked at a connector, or sagging under its own weight. A disconnected section can pull away at a collar and dump conditioned air into the attic or a wall. Insulation that is torn or missing shows light coming through. Those are visible problems that you can often fix without replacing the run.</p>

<h2>Prepare the space safely</h2>
<p>Turn the system off at the thermostat and at the breaker before you open a panel or disconnect a duct. Attics and crawl spaces are not safe for casual work. Watch for exposed nails, sharp insulation, and low clearances. Do not work alone in a deep attic. Wear a mask, eye protection, and gloves, and keep the area ventilated. If the ductwork is in a cathedral ceiling or a wall cavity, do not cut into it without knowing what else is there.</p>
<p>If the system heats with a natural draft furnace or a water heater that shares the vent, be careful with pressure. Sealing ducts and blocking returns can change the pressure in the house and backdraft combustion gases. If you have a natural draft appliance, do not make large pressure changes or seal the return without advice. A professional can test the appliance and the duct pressure together. This is one of the few areas where a small DIY job can create a serious safety problem.</p>

<h2>Tools and materials</h2>
<p>You will need a flashlight, a screwdriver, a camera phone, mastic sealant, and UL-listed foil tape or duct tape made for HVAC. Regular cloth duct tape is a poor choice for joints. It loses adhesion as it ages and can leave a gap. Mastic is better for larger seams and for sealing a joint before insulation. A putty knife, a utility knife, and a measuring tape help. If you are insulating, use the type and R-value the manual or the local code calls for.</p>
<p>Do not use spray foam alone as a structural connector, and do not seal a duct joint with foam that can degrade at high temperatures. Follow the product instructions. If the duct is part of a gas appliance's venting, stop and call a technician. The venting system is not a supply duct.</p>

<h2>Seal accessible joints</h2>
<p>Clean the joint surfaces and remove dust so the sealant sticks. Apply mastic with a putty knife, working it into the gap and over the seam. Press the joint together and hold it until the sealant sets, or use a clamp or a screw if the joint allows. For a small gap, mastic alone is often enough. For a larger separation, use a mechanical connector or a repair collar first, then seal the seam.</p>
<p>Wrap the joint with UL-listed foil tape or mastic tape if the manufacturer recommends it. Press the tape down firmly and burnish the edge. Do not stretch tape tightly, because the tape can tear or the joint can reopen. After sealing, check the joint with a flashlight or a camera. A smoke pencil or a tissue can show airflow at a leak, but do not use an open flame. If the joint is behind a wall or in a ceiling, leave it to a technician.</p>

<h2>Repair disconnected or crushed flex duct</h2>
<p>Disconnect the damaged section at the collar or the connector. If the flex duct is crushed, you can sometimes straighten a gentle bend, but a deeply crushed run should be replaced. Cut the duct back to sound material, slide a repair collar or a new coupling over both ends, and secure it with the correct screws or a clamp. Seal the joint with mastic. Support the new section so it does not sag or pull on the connector.</p>
<p>Keep the run as short and as straight as practical. Every bend reduces airflow, and a long sag can collect dust and pull apart at the hangers. Use the flex duct's own support straps every few feet, and do not compress the duct with insulation. If the run has to cross a joist bay, give it a gentle bend rather than a sharp kink. A kinked duct can cut flow by a large amount without looking obviously damaged.</p>

<h2>Insulate ducts in unconditioned space</h2>
<p>Insulate supply and return ducts that run through attics, crawl spaces, garages, or other unconditioned areas. The insulation slows heat gain and loss and reduces condensation. Use the R-value the manual or the local code recommends, and do not compress it. Wrap the duct and seal the ends and seams with mastic or the approved tape. If the duct is already covered with old insulation, repair or replace the damaged wrap rather than adding a new layer over a wet or torn one.</p>
<p>Check for condensation. Water on a duct in a humid space can mean the duct is cold, the insulation is wet, or the air is humid enough to condense. Dry the area, fix the source, and re-insulate. If the insulation is soaked, replace it. Wet insulation loses R-value and can grow mold. Do not seal a wet duct and leave the moisture inside.</p>

<h2>Restore airflow and balance the system</h2>
<p>After the repairs, restore power and run the system for a while. Check the registers again. If flow is still weak in one room, look for a closed damper, a blocked grille, or a kink in the branch. If every room is weak, check the filter, the blower, the coil, and the thermostat. A dirty evaporator coil or a failing blower can limit airflow even when the ducts are sealed.</p>
<p>Do not close more vents to force air into one room. Closing a register increases pressure in the duct and can leak more at joints or damage the blower. If a room is too hot or too cold, the better fix is a damper, a zoning system, or a load calculation, not a house of closed doors. A technician can measure the airflow and adjust the blower or the dampers.</p>

<h2>What duct repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Seal accessible joints</td><td>$300-$800 depending on the number of leaks</td></tr>
<tr><td>Repair a disconnected or crushed flex run</td><td>$150-$500 per run, depending on access</td></tr>
<tr><td>Insulate exposed ducts</td><td>$500-$1,500 depending on the length and the R-value</td></tr>
<tr><td>Replace a short duct section</td><td>$300-$900 depending on the run and the access</td></tr>
<tr><td>Full duct replacement or major reconfiguration</td><td>$1,000-$3,500+ depending on the house</td></tr>
<tr><td>Airflow balance or duct pressure test</td><td>$300-$600 or more depending on the scope</td></tr>
</table>
<p>Prices vary by access, the number of runs, and whether the work is in an attic or a wall. A small leak in an accessible attic is a much cheaper job than a collapsed run behind a wall. Ask for a written scope that includes the materials, the repair, and the test. If the quote is only for tape, ask what happens when the joint is already separated.</p>

<h2>When to stop and call an HVAC technician</h2>
<p>Stop if the ductwork is inside a wall or ceiling, if the run is crushed or undersized, if the leak is in the plenum or near the equipment, or if the system has a natural draft appliance. Stop if you see mold, if the insulation is wet, or if you are not comfortable working in an attic. A technician can pressure-test the ducts, measure the airflow, and tell you whether sealing is enough or the run needs replacement. Duct repair is not a good place to guess at hidden structural work.</p>
""",
    "before": "Turn the system off at the breaker before you open a panel or disconnect a duct. Use mastic or UL-listed foil tape, not cloth duct tape, and do not compress flex duct. Stop at a crushed or undersized run, a leak inside a wall, or a natural draft appliance.",
    "faqs": [
        ("Why is the air weak in one room?", "A closed or blocked register, a closed damper, a kinked or collapsed flex run, or a disconnected branch are common causes. Check the grille and the damper first. If every room is weak, look at the filter, the blower, the coil, and the equipment rather than one duct."),
        ("Can I seal my own ducts?", "You can seal accessible joints in an attic, crawlspace, or basement if you can work safely and the run is in good condition. Use mastic or UL-listed foil tape, clean the surfaces, and support the duct. Leave joints inside walls, ceilings, or near gas appliances to a technician."),
        ("Should I use mastic or duct tape?", "Mastic is generally better for larger seams and for sealing a joint before insulation. UL-listed foil tape or HVAC tape is acceptable for small joints when applied correctly. Regular cloth duct tape is not a good long-term seal because it loses adhesion."),
        ("How do I know if my ducts are leaking?", "A technician can pressurize the ductwork and measure the leakage. A simple check is to feel for air at joints in an attic with the system running, but you can easily miss small leaks. Visible gaps, disconnected sections, and dusty joints are clues, not a complete diagnosis."),
    ],
    "cta_title": "Get the air moving again",
    "cta_text": "Browse more HVAC and home improvement guides, or call a technician to pressure-test the ducts if the weakness is hidden or the system uses a natural draft appliance.",
    "related": [
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
        ("Heat Pump Repair: Fix Icing, No Heat, and Weak Cooling", "page44_hvac-heat-pump-repair.html"),
        ("How to Fix a Water Heater: Noises, Leaks, and No Hot Water", "page61_hvac-water-heater-repair.html"),
        ("Home Improvement: Plan the Job Before You Buy Anything", "page134_home-improvement-home-improvement.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
    ],
})

PAGES.append({
    "file": "page41_hvac-furnace-repair.html",
    "url": "page41_hvac-furnace-repair.html",
    "title": "Furnace Repair: No Heat, Ignition, and Noise Diagnosis",
    "desc": "A furnace that will not heat is often a thermostat, igniter, flame sensor, or airflow problem. Learn the safe checks and the jobs that need a technician.",
    "h1": "How to Repair a Furnace: Start With the Controls and the Flame",
    "crumb": "HVAC",
    "img": "img-furnace.jpg",
    "alt": "A gas furnace control board and access panel with the blower door open in a utility closet",
    "answer": "A furnace that will not heat is often a thermostat, power, igniter, flame sensor, or airflow problem. Check the settings and the filter first, then follow the manufacturer's sequence. Do not bypass safeties or work on the gas valve. Ignition, combustion, and heat exchanger problems need a licensed technician.",
    "body": """
<h2>What furnace repair covers</h2>
<p>A gas furnace burns fuel to heat air. A control board calls for heat, the inducer motor clears the vent, the igniter lights the gas, the flame sensor proves the flame, and the blower moves the heated air. A furnace repair can be as small as replacing a thermostat, a flame sensor, or a filter, or as large as a heat exchanger, a gas valve, or the control board. The job depends on where the sequence stops.</p>
<p>A furnace that blows cold air, a furnace that shuts off after a few seconds, and a furnace that never starts are different faults. Cold air with a running blower may be a heating call that never completes, a stuck flame, or a limit switch. A unit that shuts off quickly may be an igniter, flame sensor, pressure switch, or high-limit problem. A unit that will not start at all may have no power, no gas, a bad igniter, or a locked-out control board.</p>

<h2>Safety and the first call</h2>
<p>If you smell gas, leave the house and call the gas utility or the fire department from outside. Do not turn on lights, use a phone inside, or try to find the leak. If a carbon monoxide alarm sounds, leave the house and call for help. Do not ignore those alarms to troubleshoot the furnace.</p>
<p>Turn off the furnace at the thermostat and at the breaker before you open the access panel. If the unit has a gas shutoff, know where it is, but do not turn the gas valve unless you are trained and the manual tells you to. A gas leak or a cracked heat exchanger is not a DIY repair. Keep children and pets away from the equipment, and do not store flammable items near the furnace.</p>

<h2>Check the thermostat and the settings</h2>
<p>Confirm the thermostat is in HEAT and the setpoint is above the room temperature. Check the batteries if it is a battery model, and replace them if they are weak. A thermostat with a schedule may be waiting for the next period. Check the breaker at the furnace and the disconnect switch. A tripped breaker or a flipped disconnect can look like a dead furnace.</p>
<p>Look at the furnace's display or the control board for an error code. The code is specific to the brand, so check the manual or the manufacturer's chart. Do not reset a lockout more than once or twice. A unit that keeps locking out has a fault that a reset will not fix. If the board shows a flame-related code, the ignition or the flame sensing circuit is the likely area.</p>

<h2>Diagnose no heat with the sequence in mind</h2>
<p>The control board runs a sequence. It calls the inducer, proves the vent, lights the igniter, opens the gas valve, and waits for the flame sensor to see the flame. If any step fails, the board shuts down and may flash a code. A technician can measure the inducer, the pressure switch, the igniter, and the flame sensor with a meter. You can check the easy parts: power, thermostat, filter, and the vent outside.</p>
<p>Check the vent and the flue. A blocked or disconnected flue can cause the inducer to fail or the pressure switch to open. Look outside for a blockage, a bird nest, or a disconnected pipe. Do not clear a chimney or a vent if you are not sure what you are doing. A blocked flue is a carbon monoxide risk. If the vent is frozen or blocked in winter, call a service technician.</p>

<h2>Clean the flame sensor</h2>
<p>A dirty flame sensor is a common cause of a furnace that lights and then shuts off. Turn off the power at the breaker. Remove the sensor according to the manual, usually with a screwdriver or a small screw. Clean the sensing tip with a fine abrasive or steel wool, being careful not to bend the tip or damage the insulator. Do not clean the flame sensor with a cloth that leaves fibers. Reinstall it and restore power.</p>
<p>If the furnace lights and then shuts off again, the sensor may be dirty again because of a blower or burner problem, or the sensor may be faulty. A sensor that reads low may need replacement. Do not bypass the flame sensor or the safety circuit. A furnace that cannot prove its flame is a furnace that should not run.</p>

<h2>Igniter, spark, and gas valve checks</h2>
<p>A hot surface igniter can crack or wear out. A cracked igniter may still glow but not get hot enough, or it may fail before it glows. Do not touch the igniter element with your fingers; oils can reduce its life. A spark ignition system uses a spark module and a high-voltage wire. A spark problem may be a failed module, a loose connection, or a cracked insulator. Those are technician jobs unless the manual gives a safe test procedure.</p>
<p>The gas valve opens when the control board sends power. A valve that does not open may have a bad solenoid, a wiring problem, or a gas supply issue. Do not replace a gas valve unless you are qualified and the part matches the original. A gas leak or a valve that will not close is a call for a licensed technician. If you have a pilot instead of electronic ignition, follow the manufacturer's lighting procedure exactly. If the pilot does not light or stay lit after the approved attempts, stop.</p>

<h2>Blower, limit switch, and overheating</h2>
<p>A blower that does not run can make the furnace overheat and trip the limit switch. Check the filter, the blower door, and the belt if the unit has one. A blower motor that hums but does not spin may have a bad capacitor or a seized motor. A capacitor can hold a charge after the power is off. A technician should test and replace it with the correct part.</p>
<p>The limit switch is a safety device. It opens when the heat exchanger gets too hot. A limit that trips repeatedly usually means airflow is restricted, the blower is weak, or the heat exchanger is overheating. Do not jumper the limit. If the furnace runs with the door off and the limit still trips, the problem may be the heat exchanger or the controls. A heat exchanger that is cracked can leak combustion gases, so it needs professional evaluation.</p>

<h2>Heat exchanger and combustion concerns</h2>
<p>A cracked heat exchanger can allow combustion gases into the supply air. Symptoms include a cracked or warped panel, soot, a rusty or dirty flame, or a carbon monoxide alarm. A technician can inspect the heat exchanger with a camera or a combustion analyzer. Do not run the furnace if you suspect a cracked heat exchanger. Replace the heat exchanger or the furnace rather than covering the crack.</p>
<p>Combustion problems can also come from a blocked flue, a negative pressure in the house, or a wrong air filter. If the flame rolls out, the burner is noisy, or the flue gas smells strange, stop and call a technician. Those are not tuning jobs. A qualified technician can test the flue gases and the draft and tell you whether the appliance is safe to run.</p>

<h2>What furnace repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Thermostat replacement or calibration</td><td>$20-$150 depending on the model</td></tr>
<tr><td>Flame sensor cleaning or replacement</td><td>$0-$150 depending on DIY or service</td></tr>
<tr><td>Hot surface igniter replacement</td><td>$150-$400 including parts and labor</td></tr>
<tr><td>Pressure switch or inducer motor</td><td>$150-$600 depending on the fault</td></tr>
<tr><td>Limit switch or control board</td><td>$150-$600 depending on the part and access</td></tr>
<tr><td>Blower motor or capacitor</td><td>$300-$800 depending on the motor type</td></tr>
<tr><td>Heat exchanger replacement or furnace replacement</td><td>$1,000-$3,500+ depending on the system</td></tr>
</table>
<p>Prices vary by brand, access, and whether the part is in stock. A cleaning is much cheaper than a replacement. Ask for the failed part name and the meter reading or the error code that supports the diagnosis. A quote that only says "furnace repair" without a cause is not useful. If the repair costs more than half the price of a comparable new furnace, compare the options before you approve it.</p>

<h2>When to stop and call an HVAC technician</h2>
<p>Stop at the gas valve, the combustion circuit, the heat exchanger, or any repair that requires opening the heat exchanger or the gas train. Stop if you smell gas, if a carbon monoxide alarm sounds, or if the furnace keeps locking out after a reset. Stop if you are not comfortable working with electrical panels or gas components. A licensed technician can test the safety controls, the flame, and the venting, and can tell you whether the furnace is worth repairing.</p>
""",
    "before": "Turn off the furnace at the breaker before you open a panel. Do not bypass the flame sensor, the limit switch, or any safety. If you smell gas or a carbon monoxide alarm sounds, leave the house and call for help. Stop at the gas valve, the heat exchanger, or the combustion circuit.",
    "faqs": [
        ("Why is my furnace not heating?", "Check the thermostat mode and setpoint, the batteries, and the breaker. Then check the filter and the vent. If the furnace has a display, note the error code. A unit that lights and shuts off often has a flame sensor, igniter, or airflow problem that needs testing."),
        ("How do I clean the flame sensor?", "Turn off the power at the breaker. Remove the sensor per the manual and clean the sensing tip with a fine abrasive, being careful not to bend the tip. Reinstall it and restore power. If the problem returns, the sensor may be faulty or the burner or blower may be causing low current."),
        ("Can I reset a tripped limit switch?", "No. The limit is a safety device that opens when the heat exchanger gets too hot. Resetting or jumpering it can let the furnace run without proper airflow or with a cracked heat exchanger. Find the cause of the high temperature, usually restricted airflow or a blower problem."),
        ("How much does it cost to repair a furnace?", "Common repairs run from about $20 for a thermostat to $150-$400 for an igniter or sensor, and $1,000-$3,500+ for a heat exchanger or a full furnace replacement. Access, brand, and the failed part change the price. Ask for a written diagnosis before approving work."),
    ],
    "cta_title": "Get heat back safely",
    "cta_text": "Browse more HVAC and home repair guides, or call a licensed technician if the furnace keeps locking out, if you smell gas, or if the repair needs the gas or combustion circuit.",
    "related": [
        ("HVAC Maintenance: Filters, Coils, Drain Line, and Tune-Ups", "page29_hvac-hvac-maintenance.html"),
        ("Heat Pump Repair: Fix Icing, No Heat, and Weak Cooling", "page44_hvac-heat-pump-repair.html"),
        ("How to Fix a Water Heater: Noises, Leaks, and No Hot Water", "page61_hvac-water-heater-repair.html"),
        ("Home Improvement: Plan the Job Before You Buy Anything", "page134_home-improvement-home-improvement.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
    ],
})

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t))
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d))
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
"""Batch 64: finish the security camera and garbage disposal pages.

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
    "file": "page304_camera-camera-repair.html",
    "url": "page304_camera-camera-repair.html",
    "title": "How to Repair a Security Camera: Power, Network, and Lens",
    "desc": "Camera offline, blurry, or not recording? Check power, wifi, the SD card, and settings in that order, with cost ranges and the jobs that need a technician.",
    "h1": "How to Repair a Security Camera",
    "crumb": "Camera Repair",
    "img": "img-security-camera.jpg",
    "alt": "A wireless security camera mounted on a porch wall beside a house number",
    "answer": "Most camera failures are power, network, or storage problems, not a dead camera. Work through the basics in order. Sealed lenses, antenna mounts, and DVR/NVR wiring are jobs for a technician.",
    "body": """
<h2>Start with the symptom, not the part</h2>
<p>A camera that shows a gray box, a camera that drops every hour, and a camera that will not record at all can share one cause or three. Write down what the app says before you change anything. The status light, the last upload time, and the error message narrow the job faster than trial and error.</p>
<ul>
<li><strong>Offline or disconnected.</strong> Power, wifi, a router change, or an address conflict.</li>
<li><strong>Blurry, dark, or washed out.</strong> Lens, focus, lighting, or a resolution setting that is too low for the scene.</li>
<li><strong>Not recording.</strong> SD card, storage space, motion settings, or an NVR that is not writing.</li>
<li><strong>No audio or distorted audio.</strong> Microphone cable, mic setting, or a camera that never had audio enabled.</li>
<li><strong>Cuts out at the same time each day.</strong> A power source that sags, a scheduled reboot, or interference that peaks with neighborhood activity.</li>
</ul>

<h2>Check power before anything else</h2>
<p>Power is the most common failure and the cheapest to test. Start with the outlet or the battery. A camera with a solid light is receiving power. A camera with a slow blink, a red light, or no light is not. Test the adapter with a multimeter if you have one, or try a known-good adapter with the same voltage and connector. Never substitute an adapter with a higher voltage. A camera can boot and then behave strangely if it is underpowered.</p>
<p>Outdoor units need a closer look at the connector. Water in the connector is common after a wet stretch. Dry the connection, check that the drip loop still droops below the entry point, and inspect the housing for cracks that let water into the electronics. A camera that works in the dry and fails in the rain usually has a water path, not a dead board.</p>
<p>Battery models need a different check. Charge the battery outside the camera if the mount is remote, and confirm the charger is actually charging. A battery that holds charge for one hour after a full night is near the end of its life. Replace it with the same voltage and chemistry.</p>

<h2>Fix network and recording problems</h2>
<p>If the camera is powered but offline, the network is the next suspect. Confirm the router is working for other devices, then check the camera's status in the app. A camera that was working and stops after a router reboot often needs to be re-added, not replaced.</p>
<p>Two router settings cause a surprising share of camera drops. The first is a band mismatch. Many cameras only join the 2.4 GHz network, while the app and the router prefer 5 GHz for phones. Put the camera on the 2.4 GHz band or temporarily split the bands. The second is a full DHCP pool. A router with too many connected devices can hand the same address to two devices, and one of them disappears. Restart the router, check the address list, and give the camera a static address if the vendor supports it.</p>
<p>For recording, check the card before you check the camera. A full or failing card stops new clips while the camera keeps streaming. Power down, remove the card, and format it in the camera if the vendor allows it. Do not format a card that holds footage you have not copied. If the camera records to an NVR, confirm the free space and the recorder's health page. A failed drive often shows as a missing channel rather than an error.</p>

<h2>Update firmware and lock the network</h2>
<p>An outdated camera can drop connections, miss security fixes, and become a way into your home network. Update the firmware from the camera's own app or the vendor's site, not from a random utility. After the update, change the default admin password if the camera still has one, and turn off remote access you do not use.</p>
<p>Use a separate network or a guest network for cameras if the router supports it. A camera that gets compromised should not be able to reach your computers or your NAS. Check that the camera is not using a port forward that nobody needs. If the vendor requires a cloud tunnel, keep the tunnel and close anything else.</p>
<p>Write down the camera's address, the app login, and the firmware version after the update. When the next problem comes, you will not have to start over.</p>

<h2>Improve the picture without replacing the camera</h2>
<p>Cleaning the lens solves a lot of blurry calls. Use a dry microfiber cloth, and avoid spraying cleaner directly on the lens. Condensation inside the housing is different. If the lens looks foggy on cold mornings and clears by midday, the unit may have a breather problem or a seal that is not seating. A camera that fogs and then stays foggy is a unit to replace.</p>
<p>Night image depends on more than the camera. IR reflection off a wall or a nearby tree can wash out the image. Re-aim the camera or add a small shroud if the vendor offers one. Check the exposure and brightness settings, and confirm the resolution is set for the scene. A high-resolution stream squeezed onto a small screen can look soft, and that is not always a fault.</p>
<p>If the picture is sharp by day and green, hazy, or full of artifacts at night, look at power and signal before the lens. Undervoltage and a weak signal both show up as image problems after dark.</p>

<h2>Weather, mounting, and physical damage</h2>
<p>A camera that is loose, vibrating, or exposed to direct sun will fail in ways that look electrical. Check the mount, the screws, and the cable entry. A cable pulled tight at the housing puts strain on the connector. Leave a small drip loop and secure the cable so wind does not swing the camera.</p>
<p>Sealed units are not field-repairable. A camera with a cracked housing, a broken lens, or a damaged antenna is usually a replace, not a repair, decision. If the unit is under warranty, contact the vendor before you open it.</p>

<h2>A check order that saves a visit</h2>
<ol>
<li>Confirm the light and the outlet or battery.</li>
<li>Reboot the camera, then the router, then the app.</li>
<li>Check the SD card and the recording settings.</li>
<li>Move the camera closer to the router for a test.</li>
<li>Try a known-good adapter or cable.</li>
<li>Re-add the camera to the app only after the basics pass.</li>
<li>Call a technician if the camera still fails on a known-good power source and network.</li>
</ol>

<h2>What it costs to repair a security camera</h2>
<p>Prices are for a typical Knoxville repair and vary by whether the work is done at the camera or at the recorder. Diagnostics are often the first charge and may be applied to the repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Replace power adapter or battery</td><td>$15 to $80</td><td>Camera type and whether it is plug-in or battery</td></tr>
<tr><td>Clean or replace a lens</td><td>$0 to $150</td><td>Sealed lens or a lens that needs rehoming</td></tr>
<tr><td>Reset and reconfigure the app</td><td>$0 to $150</td><td>Whether the camera is lost on the network</td></tr>
<tr><td>Move or re-aim a camera</td><td>$100 to $300</td><td>Mounting height and whether drilling is needed</td></tr>
<tr><td>Replace a WiFi or power cable</td><td>$100 to $350</td><td>Cable run and outdoor rating</td></tr>
<tr><td>Replace an SD card</td><td>$10 to $60</td><td>Capacity and whether footage is backed up</td></tr>
<tr><td>Reinstall or reset the NVR</td><td>$150 to $450</td><td>Number of cameras and whether drives are involved</td></tr>
<tr><td>Replace a failed HDD in an NVR</td><td>$100 to $300</td><td>Drive size and whether it is the only copy</td></tr>
<tr><td>Add a PoE injector or switch</td><td>$100 to $400</td><td>Number of cameras and existing cable</td></tr>
<tr><td>Replace a camera unit</td><td>$150 to $600</td><td>Resolution, weather rating, and brand</td></tr>
<tr><td>Replace a wireless bridge or mesh node</td><td>$100 to $350</td><td>Number of cameras and the coverage gap</td></tr>
<tr><td>Repair a vandal-resistant housing or window</td><td>$200 to $700</td><td>Whether the camera can be reseated</td></tr>
<tr><td>Update firmware and security settings</td><td>$0 to $200</td><td>Whether the vendor has a support plan</td></tr>
<tr><td>Remove and reinstall a mounted camera</td><td>$150 to $450</td><td>Height, cable access, and weather</td></tr>
</table>

<h2>When to call a technician</h2>
<ul>
<li>The camera is mounted high, behind glass, or inside a sealed enclosure.</li>
<li>More than one camera is down and the NVR or the network is the shared cause.</li>
<li>You need new cabling, a conduit run, or a PoE switch installed.</li>
<li>The camera has been damaged by weather, impact, or an animal.</li>
<li>The footage matters legally and the unit will not hold a clean record.</li>
</ul>
<p>A technician can test power at the camera, swap a known-good adapter, and confirm whether the recorder is the problem. That is worth the call when the cameras cover a door, a garage, or a yard you rely on.</p>
""",
    "faqs": [
        ("Why does my security camera hum or buzz but show no picture?",
         "A hum with no picture usually points to power or a loose video connection, not the image sensor. Check the adapter and the connector, then try a known-good power source. If the camera still shows nothing, the board or the lens cable may have failed."),
        ("Can I clean the lens without taking the camera apart?",
         "Yes. Use a dry microfiber cloth and gentle pressure. If the smudge is inside the housing, stop. Opening a sealed camera can let in moisture and void the warranty."),
        ("Why did my camera stop working after a router change?",
         "The camera may have lost its address or joined the wrong band. Re-add the camera to the app, confirm the 2.4 GHz band is available, and check the router's device list for conflicts."),
        ("Should I replace the camera or the whole system?",
         "Replace the camera if one unit is failing and the rest work. Replace the system if the recorder, the network, or the mounting is the common cause. A new camera on a failing network will disappoint you."),
    ],
    "before": "Unplug the camera before you open a housing or disconnect a cable, and use a known-good adapter with the same voltage. Keep the camera dry while it is apart, and do not touch the inside of a power supply. If the unit is mounted high, use a stable platform and a helper rather than a chair.",
    "cta_title": "Get a camera repair quote before you replace the unit",
    "cta_text": "Tell the technician what the app shows, when the problem started, and whether other cameras are affected. A clear diagnosis tells you whether a new camera or a new recorder is the better spend.",
    "related": [
        ("Security Camera Repairs: Diagnose the Fault First", "page310_camera-camera-repairs.html"),
        ("Camera Home Repair: Mounting, Power, and Coverage", "page314_camera-camera-home-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
        ("Electronics Repair: What a Technician Can and Cannot Fix", "page224_electronics-electronics-repair.html"),
    ],
})

PAGES.append({
    "file": "page322_garbage-garbage-repair.html",
    "url": "page322_garbage-garbage-repair.html",
    "title": "Garbage Disposal Repair: Fix Leaks, Clicks, and Slow Drains",
    "desc": "Fix a disposal that leaks, hums, clicks, or will not drain. Clear a jam, fix the flange and mount, check drain lines, with cost ranges and pro limits.",
    "h1": "How to Repair a Garbage Disposal",
    "crumb": "Garbage Disposal Repair",
    "img": "img-garbage-disposal.jpg",
    "alt": "An under-sink garbage disposal with the mounting ring and drain pipes exposed",
    "answer": "Most disposal problems are a jam, a loose mounting ring, or a leak at the flange. Clear the jam, tighten the mount, and find the leak before you buy a new unit. A cracked housing or a burned-out motor usually means replacement.",
    "body": """
<h2>Start with the symptom</h2>
<p>A disposal that hums but does not turn, one that leaks at the sink, and one that drains slowly can have the same cause or three different ones. Note when the problem happens: every time, only after a dishwasher cycle, or only with cold water. That detail points to the mount, the drain, or the unit itself.</p>
<ul>
<li><strong>Leaks.</strong> Usually the sink flange, the mounting ring, a drain connection, or the housing seal.</li>
<li><strong>Hums and does not turn.</strong> A jam, a seized flywheel, or a motor that is failing.</li>
<li><strong>Grinds.</strong> A hard object, a loose shredder ring, or a worn unit.</li>
<li><strong>Drains slowly or backs up.</strong> A clogged line, a trapped dishwasher hose, or a partially blocked discharge.</li>
<li><strong>Runs and then stops.</strong> A thermal cutout from overheating, often after a jam or a long run.</li>
</ul>

<h2>Shut off the power first</h2>
<p>Unplug the unit or turn off the breaker before you reach under the sink. A disposal can stay energized when the wall switch is off if it is hardwired to a switch that is not the breaker. Never put your hand into the chamber to retrieve a utensil. Use tongs or pliers, and keep the power off while you do.</p>
<p>Put a bucket and towels under the unit. Water that has been sitting in the drain lines can spill when you loosen a connection. If the cabinet is crowded, clear it first so you can see the flange and the drain pipe.</p>

<h2>Clear a jam without forcing the motor</h2>
<p>Most jams are at the flywheel or the discharge opening. Turn the unit off, then look into the chamber with a flashlight. Remove large objects with tongs, not your hand. Do not use a knife or a screwdriver to dig around; a slipped tool can damage the shredder ring or cut you.</p>
<p>Many units have a hex socket on the underside of the housing. Insert the wrench that fits and turn it back and forth to free the flywheel. Once it turns, remove the object, add a little cold water, and test with a short run. If the motor still hums and the flywheel will not turn, stop. A seized flywheel can damage the motor if you force it.</p>
<p>Run cold water while the disposal is on, not after. Cold water keeps fat solid so it can be flushed. Hot water can melt fat into the line and cause the same clog again later.</p>

<h2>Fix a leak at the sink flange</h2>
<p>The flange is the ring where the disposal meets the sink. A loose flange is the most common leak. Turn off the power, loosen the mounting bolts evenly, a quarter turn at a time, and check whether the leak stops. If the flange is cracked or the sink opening is worn, the ring will not seal and the part needs to be replaced.</p>
<p>Clean the area between the flange and the sink. Old putty or silicone that has hardened will hold a new part in the wrong position. Scrape it away, dry the surface, and apply fresh plumber's putty or the silicone the manufacturer calls for. Seat the flange, tighten the bolts evenly, and run water to test before you put the sink back into use.</p>
<p>If the leak appears only when the dishwasher runs, check the dishwasher connection and the hose clamp. A hose that is not clipped down can drip onto the disposal mount and look like a disposal leak.</p>

<h2>Repair the mount and the sink opening</h2>
<p>The mounting ring holds the unit to the sink or the countertop. If the ring has loose screws, tighten them. If the screws spin without gripping, the hole is stripped. A repair kit with a new ring and bolts can solve that, but the sink opening must still be sound.</p>
<p>A cracked sink or an ovalized opening is a different job. The ring will not seat flat, and any sealant will fail under load. Replace the sink or the section around the opening before you reuse the old unit. If the countertop must be cut, that is a cabinet job, not a disposal job.</p>

<h2>Fix grinding, humming, and poor drainage</h2>
<p>Grinding usually means a hard object is still in the chamber, or the shredder ring is loose. Remove the object and check the ring for cracks or a missing bolt. If the ring is worn, the unit is at the end of its useful life.</p>
<p>A hum with no turn is a jam or a motor that is not getting power. Confirm the power with a tester at the outlet, then free the flywheel. If the motor hums and the flywheel turns by hand but the unit will not run, the motor or the capacitor may have failed. That is usually a replacement job.</p>
<p>Poor drainage often starts in the line, not the disposal. Check the P-trap and the horizontal run for a blockage. Use a plunger, then a drain auger if the clog is below the trap. Do not pour chemical drain cleaner into a disposal; the chemicals sit in the chamber and can splash, and they do not clear a solid blockage well.</p>
<p>Check the dishwasher drain hose as well. It should rise above the sink before it connects to the drain, which keeps backflow out of the dishwasher. A hose that lies flat in the cabinet can siphon water and leave the dishwasher slow to drain.</p>

<h2>When to replace the unit</h2>
<p>A disposal last about 8 to 15 years with regular use. Replace it if the housing is cracked, the motor hums and will not start after a jam, the seal leaks repeatedly, or you have repaired the same leak twice. A new unit with a good mount and a sound drain is usually cheaper than repeated repairs on an old one.</p>
<p>Match the new unit to the existing mount and drain size where possible. A higher horsepower unit is not always better if the plumbing is small. Follow the manufacturer's voltage, amperage, and plumbing requirements, and check local code before you install a disposal where one is not required.</p>

<h2>What it costs to repair a garbage disposal</h2>
<p>Ranges are for a typical Knoxville repair. Access and whether the sink or counter must come out matter more than the part on small jobs.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Reset and clear a jam</td><td>$0 to $150</td><td>Whether the jam is at the discharge or the flywheel</td></tr>
<tr><td>Replace the sink flange or putty</td><td>$10 to $40</td><td>Whether the flange or the basket cracks</td></tr>
<tr><td>Re-seal and re-tighten the mounting ring</td><td>$100 to $300</td><td>Whether the sink base or cabinet is damaged</td></tr>
<tr><td>Replace a cracked discharge pipe</td><td>$100 to $350</td><td>Length and whether it is trapped</td></tr>
<tr><td>Repair a dishwasher hose or connection</td><td>$100 to $300</td><td>Access and whether the hose is replaceable</td></tr>
<tr><td>Replace the drain line or air gap</td><td>$100 to $400</td><td>Wall type and code requirements</td></tr>
<tr><td>Replace a worn garbage disposal</td><td>$150 to $450</td><td>Mount type and whether the old unit is lifted out</td></tr>
<tr><td>Install a new disposal and reset the sink</td><td>$250 to $700</td><td>Unit size, mount kit, and plumbing moves</td></tr>
<tr><td>Replace the countertop or sink around the cutout</td><td>$400 to $1,200</td><td>Whether the sink or counter is replaced</td></tr>
<tr><td>Repair a humming or stuck motor</td><td>$100 to $350</td><td>Whether the motor can be cleaned or must be replaced</td></tr>
<tr><td>Replace the leak detector or circuit</td><td>$150 to $400</td><td>Whether the problem is in the unit or the circuit</td></tr>
<tr><td>Clear a blockage in the main drain</td><td>$150 to $500</td><td>Whether a snake or hydro-jetting is needed</td></tr>
<tr><td>Replace the wall plate or electrical connection</td><td>$100 to $300</td><td>Whether the wiring is grounded and accessible</td></tr>
<tr><td>Remove the unit and dispose of the old one</td><td>$50 to $150</td><td>Weight and whether the haul is included</td></tr>
</table>

<h2>When to call a plumber</h2>
<ul>
<li>Water is leaking where you cannot see it, or the cabinet is soaked.</li>
<li>The disposal is hardwired and the breaker trips when it runs.</li>
<li>The main drain backs up when the washer or another fixture runs.</li>
<li>The sink is cracked or the countertop must be cut.</li>
<li>You are replacing the unit and the mounting or drain work is unfamiliar.</li>
</ul>
<p>A plumber can pressure-test the line, replace a trap, and confirm the disposal is draining away from the house. That is worth the call when the water is somewhere you cannot see or when the main drain is involved.</p>
""",
    "faqs": [
        ("Why does my garbage disposal hum but not turn?",
         "It is usually jammed or the motor is not getting power. Free the flywheel with the hex wrench, remove the object, and test with cold water. If it hums and will not turn after that, the motor or capacitor may have failed."),
        ("Can I fix a leak at the sink flange myself?",
         "Often, if the flange and the sink opening are sound. Tighten the bolts evenly, clean the surface, and reseal with the putty or silicone the manufacturer specifies. If the flange is cracked or the sink is damaged, replace the part."),
        ("Why does water leak from the bottom of the disposal?",
         "Check the mounting bolts, the discharge gasket, and the housing seal. A leak at the top is usually the flange. A leak from the body or the bottom is often a failed seal or a cracked housing, which usually means replacement."),
        ("How long should a garbage disposal last?",
         "Most units last 8 to 15 years. Regular cold water use, no grease, and no hard objects extend that. Repeated jams, grinding, or leaks are signs the motor or seals are worn out."),
    ],
    "before": "Unplug the unit or turn off the breaker before you reach under the sink, and use tongs rather than your hand to remove anything from the chamber. Keep a bucket and towels ready, and test the repair with water before you close the cabinet. Follow local code for any electrical or drain work.",
    "cta_title": "Get a disposal repair quote before you replace the unit",
    "cta_text": "Describe the symptom, whether the dishwasher is affected, and how old the unit is. A good quote separates the part, the plumbing work, and the labor so you can compare it with a new installation.",
    "related": [
        ("Garbage Disposal Repairs: Fix Leaks, Humming, and Drainage", "page328_garbage-garbage-repairs.html"),
        ("Local Garbage Disposal Repair Services: How to Choose", "page324_garbage-garbage-repair-near-me.html"),
        ("Garbage Tips: 10 Things Homeowners Get Wrong", "page326_garbage-garbage-repair-tips.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        if not (50 <= len(p["title"]) <= 60):
            print("TITLE LENGTH", len(p["title"]), p["title"])
        if not (150 <= len(p["desc"]) <= 160):
            print("DESC LENGTH", len(p["desc"]), p["desc"])
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, len(p["body"]), "chars of body")
"""Batch 43: security system installation, stair and hallway safety, and a quick toilet triage guide."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page65_hvac-security-system.html",
    "url": "page65_hvac-security-system.html",
    "title": "Home Security System Installation: A Practical Guide",
    "desc": "Plan and install a home security system yourself or hire a pro: choose wired or wireless, place sensors and cameras, run low-voltage wiring, test every zone.",
    "h1": "How to Install a Home Security System",
    "crumb": "Security Systems",
    "img": "img-security-system.jpg",
    "alt": "A keypad, motion detector, and camera installed on the wall of a Knoxville home",
    "answer": "A security system is a coverage plan before it is hardware. Decide which doors, windows, and rooms matter, then choose DIY wireless, professional wired, or a monitored package. Put sensors where they see the entry point, run power and low-voltage wiring safely, and test every zone in test mode before you rely on it. A system that is installed but not tested will either fail silently or cry wolf.",
    "body": """
<h2>Start with the coverage plan</h2>
<p>Walk the house and list every exterior door, ground-floor window, and sliding glass door. Note which rooms you want alarms inside, which you want cameras to watch, and where you need a keypad. A system that covers only the front door misses the back door and the window in the study.</p>
<p>Mark entry points first, then interior zones. A door sensor on the back door should trigger the same alarm as the front door, even if the keypad is downstairs. Cameras are separate from alarms: a camera records, but it does not alert you unless it is connected to the system or your phone. Decide whether you want alarm-only monitoring, video monitoring, or both.</p>
<p>Think about false alarms before you buy. Motion sensors in a room with a hanging plant, a fan, or a pet that can reach the sensor will produce nuisance alarms. Glass-break sensors need a clear line to the window. Keypads need a clear spot near the door and away from direct sun. Take photographs of each wall you plan to cover so you can match the sensor list to the house.</p>

<h2>Choose DIY, wired, or monitored</h2>
<p>DIY wireless systems use battery sensors and a base station that connects to your Wi-Fi or a phone. They are fast to install and easy to move, but battery life and Wi-Fi reliability matter, and some models need a separate hub. Wired systems run cable from the panel to each device. They are more reliable in some ways and harder to change, and installing them usually means cutting drywall and fishing cable through walls.</p>
<p>Professional installation often includes a monitoring contract. Self-monitoring means you receive alerts and decide what to do. Monitoring means a central station watches the signal and can dispatch help. Ask what the contract requires, how long it is, and what happens if you move. A monitoring contract is a subscription, not a one-time purchase.</p>
<p>Match the system to the home. A small apartment may not need a full panel. A house with outbuildings, a long driveway, or a lot of glass needs more zones and a stronger signal. If you have a heat pump or a well, check that the system's power backup covers the equipment you depend on.</p>

<h2>Plan the placement before you drill</h2>
<p>Door and window sensors go on the moving part, not the frame. A door sensor should show a clean gap when the door is open and a clean closure when it shuts. Check the sensor's range and the transmitter's battery access before you commit to a wall.</p>
<p>Motion sensors need a clear path and a stable spot. Place them so the beam crosses the room, not a corner where furniture blocks it. Keep them away from heat sources, sunlight, and curtains that move. If you have pets, use a pet-immune sensor and follow the weight and height limits.</p>
<p>Cameras need power and a signal. Indoors, a camera near a window can struggle with backlight. Outdoors, use a model rated for the weather and keep the lens clear of cobwebs and sprinklers. Check the field of view before mounting: a camera that sees only the side of the house is not watching the door.</p>
<p>Put the keypad or touchscreen near an entry door, inside, where you can disarm without walking past the alarm. Keep the control panel or hub where you can reach it for reset and maintenance. If you use a cellular backup, confirm the antenna location and the signal strength.</p>

<h2>Install in this order</h2>
<p>Start with the base station or hub and the power supply. Follow the manufacturer's wiring diagram, and label every cable. If you are running wire, keep it away from cable AC lines and nail plates, and use the correct staples or clips. Do not run low-voltage cable in the same conduit as power cable unless the manufacturer allows it.</p>
<p>Mount the sensors after the hardware is in place, not before. Test each sensor by opening and closing its door or window and watching the panel or app. Adjust the sensor angle or the magnet gap if the contact does not read. A sensor that is slightly misaligned will fail at the worst time.</p>
<p>Install cameras last, after the alarm devices are working. Connect power, mount the bracket, aim the lens, and check the night view. Run a test recording and confirm the app receives motion notifications. If the camera needs a power outlet, choose a location with a safe, accessible outlet rather than running a cord across a walkway.</p>

<h2>Test every zone, then live with it</h2>
<p>Use the system's test mode, not the real alarm, for the first check. Trigger each door and window sensor, each motion sensor, and each glass-break sensor. Confirm the app or panel reports the correct zone and that the delay is what you expected. Then shut off the test mode and trigger one zone again to confirm the alarm path works.</p>
<p>Check the sensors when the temperature changes. A sensor that works at 70 degrees can fail in a cold garage or a hot attic. If the system includes outdoor devices, test them in the weather they will see. Replace batteries on the schedule the manufacturer gives, and keep the list.</p>
<p>Walk the house at night with the system armed. Check that you can see the keypad from the bed, that the cameras cover the doors you care about, and that the app sends a notification to your phone. If a zone is annoying, fix the placement before you disable it. A disabled zone is not protection.</p>

<h2>What a security system costs</h2>
<table>
<thead><tr><th>Job or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>DIY wireless kit, basic</td><td>$150-$400</td></tr>
<tr><td>DIY kit with cameras and sensors</td><td>$300-$800</td></tr>
<tr><td>Professional wired installation</td><td>$500-$2,000</td></tr>
<tr><td>Additional door or window sensor</td><td>$20-$60</td></tr>
<tr><td>Additional motion sensor</td><td>$25-$75</td></tr>
<tr><td>Camera, indoor or outdoor</td><td>$50-$300</td></tr>
<tr><td>Monitoring, per month</td><td>$20-$60</td></tr>
<tr><td>Service call and programming</td><td>$100-$300</td></tr>
</tbody>
</table>
<p>Prices vary with the number of zones, the age of the house, and whether the installer must patch walls. A larger house with many windows and outbuildings can push a wired install past the top of the range. Monitoring is a monthly cost, so compare the first-year total, not just the equipment price.</p>

<h2>When to call a professional</h2>
<p>Call a licensed low-voltage or alarm technician for a full wired install, a new panel, or work that requires a permit. Call an electrician for any 120-volt power circuit or a new outlet. Call the monitoring company if the contract, the cellular backup, or the central station is involved.</p>
<p>If the system keeps false-alarming after placement, the cause is usually sensor placement, a pet, a heat source, or a firmware setting. Ask for the fault list before you replace hardware. If the system is old and the manufacturer no longer supports it, replace the base station rather than paying for updates that are not coming.</p>
""",
    "before": "Turn off power at the breaker before you work on any 120-volt circuit, and follow the manufacturer's wiring diagram for low-voltage devices. Do not drill into a wall without checking for plumbing, wiring, or ductwork, and test every zone in test mode before you rely on it.",
    "faqs": [
        ("Do I need a professional to install a home security system?", "No, many DIY wireless systems are designed for homeowner installation. A professional makes sense for a full wired system, a new panel, or work that needs a permit. Match the installer to the system and the job."),
        ("How many sensors do I need for a typical house?", "It depends on the doors and windows you want covered. A common starting point is one contact on every exterior door and every ground-floor window, plus motion sensors in the main rooms. Count the openings before you compare kit sizes."),
        ("Should I choose wireless or wired?", "Wireless is faster to install and easier to move. Wired is often more reliable and easier to expand in some homes, but it needs cable and patching. Choose based on the house, the system, and how much disruption you can tolerate."),
        ("How do I reduce false alarms?", "Place motion sensors away from heat, sunlight, and moving decor, use pet-immune sensors if needed, and keep glass-break sensors aimed at the glass. Test in test mode, set realistic delays, and fix the cause before disabling a zone."),
    ],
    "cta_title": "Plan the zones, then install in order",
    "cta_text": "List every entry point, choose the system that fits the house, and test each zone before you rely on it. If the job needs a new panel, 120-volt power, or a permit, call the licensed trade and get the scope in writing.",
    "related": [
        ("How to Fix a Home Security System Problem", "page60_hvac-security-system.html"),
        ("How to Repair a Security Camera, Step by Step", "page304_camera-camera-repair.html"),
        ("Security Camera Repair: Power, Lens, and Network Fixes", "page310_camera-camera-repairs.html"),
        ("Home Safety Checklist, Complete Guide", "page13-safety.html"),
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
    ],
})

PAGES.append({
    "file": "page74_walking-walking-repair.html",
    "url": "page74_walking-walking-repair.html",
    "title": "Stair and Hallway Safety: Check Every Route in Your Home",
    "desc": "Check stairs, handrails, and hallways for the hazards that cause falls: loose rails, worn treads, poor lighting, and clutter, with a practical safety plan.",
    "h1": "Stair and Hallway Safety: Check Every Route in Your Home",
    "crumb": "Stairs and Safety",
    "img": "img-wooden-stairs.jpg",
    "alt": "A handrail and stair tread being checked during a home safety walkthrough",
    "answer": "Falls on stairs and in hallways usually start with a small, fixable problem: a loose handrail, a worn nosing, a dim stairwell, or a box left in the path. Walk every route, test the railings with firm pressure, inspect treads and carpet, and improve lighting before you repair anything structural. Fix the cheap hazards first, then decide whether a component needs a carpenter.",
    "body": """
<h2>Why stair and hallway safety comes first</h2>
<p>Most home falls happen on stairs and in hallways, not in the backyard. The people at highest risk are older adults, children, and anyone carrying laundry, boxes, or a cup of coffee. A handrail that feels solid when you lean on it can still be loose enough to pull out of drywall. A tread that is fine in dry weather can shift when the house settles.</p>
<p>The good news is that the most common fixes are small. Tightening a bracket, replacing a worn nosing, adding a night light, and clearing a path can prevent the fall that sends someone to the emergency room. Start with the routes you use every day: the stairs to the bedroom, the basement stairs, the back hallway, and the step from the garage.</p>

<h2>Do a walkthrough before you touch a tool</h2>
<p>Walk the route slowly and use the same hand you would use in the dark. Test each handrail by pulling down and pushing out. A rail that moves, rocks, or gives is a safety problem, even if it looks tight. Check the posts into the wall or the floor, not just the bracket.</p>
<p>Look at each tread from the side. The tread should be the same depth and thickness from one end to the other, and the nosing should be intact. A chipped or rounded nosing catches a toe. Check the stringers for cracks, splits, or rot, and look for water stains on the walls and ceiling below.</p>
<p>Check the carpet and flooring. A loose rug, a curled edge, or a threshold that sits proud of the floor is a trip hazard. Run your hand over the carpet for lumps and listen for a shift when you step. If the carpet is stapled through the tread, check that the staples are not exposed.</p>
<p>Look at the lighting from the bottom and the top. You need to see the first and last step, the handrail, and the floor beyond the stair. A switch at the bottom that is out of reach, or a bulb that has burned out, defeats the whole route.</p>

<h2>Handrails and guard posts</h2>
<p>A handrail should be continuous, easy to grip, and tall enough. Most guidelines put it between 34 and 38 inches above the stair nosing, measured vertically. Check the local code or your building department for the number that applies. The rail should not be so rounded that your hand slides, and it should not end in a sharp point.</p>
<p>Pull the rail firmly from both sides and from the top. If a post pulls away from the wall, the bracket or the blocking behind the wall is the problem. A bracket that is only screwed into drywall cannot hold a person's weight. Add blocking or replace the bracket with one that anchors into a stud or the stair structure.</p>
<p>Guard rails on open-sided stairs and landings need a height that keeps a child from climbing over. Check the gap between the rail and the tread, and the spacing of any balusters. A baluster gap that a child's head can fit through is a fall risk, even if the rail itself is solid.</p>

<h2>Treads, nosings, and carpet</h2>
<p>A loose tread is a board, not a job for caulk. Tighten the screws or nails, add blocking if the tread has moved, and check that the tread sits flush with the stringers. If a tread is loose at one end and solid at the other, the hanger or the notch is the issue. Replace a tread that is cracked, rotted, or delaminated rather than covering it.</p>
<p>The nosing is the edge that hangs over the riser. A worn nosing is a classic trip point because the foot catches the rounded edge. Replace a missing or loose nosing, and add a contrasting strip if the stair is hard to see. A nonslip strip helps on a wet stair, but it does not fix a loose board.</p>
<p>Carpet should be firm and flat. A loose runner can slide when someone steps on it, especially on a hard floor. Use a rug pad with a grip backing, or replace the runner with a carpet that is tacked along the edges. Check the transition strips at the top and bottom of the stairs, where a small height difference becomes a catch.</p>

<h2>Lighting and visibility</h2>
<p>Light the stairwell from both ends if the run is long. A single bulb at the bottom leaves the middle dark. Use a bulb that matches the fixture, and replace a flickering light rather than living with it. Motion-sensor lights are useful for a basement or a garage stair, but test them so they do not stay on all night.</p>
<p>Add a light switch at the top and bottom of the stairs, and make sure the switches are easy to find. A night light along the path is better than a flashlight you have to find. Reduce glare by changing a shiny fixture or adding a shade, and check that a TV or window is not washing out the stairs.</p>
<p>Keep the path clear. A laundry basket, a pet bowl, a toolbox, or a pair of shoes in the hallway is a fall hazard even when the stairs are perfect. Make a habit of returning items to their homes, and use a rack or a cabinet instead of the floor. If you cannot clear the path, move the storage.</p>

<h2>Fix the cheap problems first</h2>
<p>Start with the repairs that cost little and cover the most risk: tighten loose hardware, replace a broken nosing, add or fix a night light, secure a loose rug, and clear the path. Photograph each problem before you fix it, and test the repair with a firm pull or a slow step. A repair that works once but fails on the second use is not done.</p>
<p>Use the right fastener and the right anchor. A drywall anchor that is too small will pull out under a person's weight. A screw that is too short will not reach the stud. If you are not sure what is behind the wall, use a stud finder and a wire tester, and call a professional for anything structural.</p>
<p>Test the finished route at night, with the lights off except the new fixture, and with a household member who is not part of the project. Ask them to walk the stairs and tell you where they stumble or feel unsure. Their feedback is more useful than a checklist.</p>

<h2>What stair and hallway repairs cost</h2>
<table>
<thead><tr><th>Job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Tighten or replace handrail brackets</td><td>$75-$250</td></tr>
<tr><td>Add blocking and rehang a loose post</td><td>$200-$600</td></tr>
<tr><td>Replace a tread or nosing</td><td>$50-$250 per stair</td></tr>
<tr><td>Replace carpet or runner with pad</td><td>$150-$600</td></tr>
<tr><td>Add or upgrade stair lighting</td><td>$50-$400</td></tr>
<tr><td>Repair a guard rail or baluster</td><td>$100-$500</td></tr>
<tr><td>Replace a stringer or structural repair</td><td>$500-$2,000</td></tr>
<tr><td>Stairlift or accessibility modification</td><td>$2,000-$6,000</td></tr>
</tbody>
</table>
<p>Prices assume a typical stair and easy access. A stair with carpet over wood, a closed staircase, or a wall that must be opened to add blocking adds labor. A stairlift is a different project with its own measurements and installation requirements.</p>

<h2>When to stop and call a carpenter or inspector</h2>
<p>Call a carpenter or a home inspector for a crack in a stringer, a tread that has moved, a rail that pulls out of the wall even after blocking, or a stair that does not match the rest of the house. Call a professional for a guard that does not meet the height or spacing requirement, especially if children use the home.</p>
<p>If the stair is part of a rental, check the lease before you modify it. If you are selling, an inspector or an appraiser may ask about the repair. Keep the receipts, the photos, and the parts you used so the next owner knows what was done.</p>
""",
    "before": "Test every rail with firm pressure before you trust it, and keep children and pets away from a stair that is being repaired. Use a stable ladder or scaffold for work above your reach, and do not stand on a tread that feels loose.",
    "faqs": [
        ("How high should a stair handrail be?", "Most guidelines put a handrail between 34 and 38 inches above the stair nosing, measured vertically. Check the local building code, because the exact number can vary. The rail should be continuous and easy to grip."),
        ("What should I check on a stair before I use it?", "Check the handrail for movement, the treads for looseness and worn edges, the carpet for curls or lumps, and the lighting. Test each step with your foot and look for cracks, water stains, or a gap at the riser."),
        ("Can I tighten a loose handrail myself?", "Sometimes. If the bracket is loose but the wall or framing is sound, tighten it or add a proper anchor. If the post pulls out of drywall or the bracket is broken, add blocking or replace the hardware. A rail that holds a person needs a real connection."),
        ("Why do people fall on stairs even when they look fine?", "A small trip hazard can be enough: a worn nosing, a loose rug, a dim stairwell, or a handrail that is not firm. The repair may be invisible until someone falls. Check the route in low light and with a slow, careful step."),
    ],
    "cta_title": "Walk the route, test the rail, then fix the small things",
    "cta_text": "Start with the handrail, the nosing, and the light. If the stair is structurally sound, those three fixes cover most of the risk. If the rail pulls out, the tread moves, or the stringer is cracked, stop and call a carpenter.",
    "related": [
        ("How to Fix Stairs: Loose Treads, Rails, and Wobbly Spindles", "page100_stairs-stairs-repairs.html"),
        ("Railing Repair: Fix Loose Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
        ("Home Safety Checklist, Complete Guide", "page13-safety.html"),
        ("Winterize Your Home: Pipes, Faucets, and Outdoor Systems", "page18-winterize.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page07-toilet.html",
    "url": "page07-toilet.html",
    "title": "How to Fix a Toilet in 30 Minutes: A Quick DIY Triage",
    "desc": "Fix the most common toilet problems in half an hour: running water, a weak flush, a slow drain, and a supply leak, with the parts you need and when to stop.",
    "h1": "How to Fix a Toilet in 30 Minutes: A Quick Triage Guide",
    "crumb": "Toilets",
    "img": "img-toilet.jpg",
    "alt": "A homeowner checking a toilet flapper and fill valve during a quick repair",
    "answer": "Most toilet problems are the flapper, the fill valve, the chain, or a loose supply connection. A 30-minute plan covers the running toilet, the weak flush, and the easy supply leak. Shut off the water, work with the tank empty, and test each change before you move to the next part. If the bowl is cracked, the floor is soft, or water is coming from the base, stop and plan a plumber's visit.",
    "body": """
<h2>What the 30 minutes covers</h2>
<p>This guide is for the fast, common fixes: a toilet that runs, a flush that comes up weak, a fill valve that will not shut off, and a supply line that drips at the wall. It is not a full toilet replacement guide, and it is not a diagnosis for a cracked bowl or a sewer backup. Set a timer, gather the tools, and work in order. If a step does not fix the symptom in a few minutes, check the next likely cause before you start tearing into the wax ring.</p>
<p>The parts that cover most of these jobs are a flapper, a fill valve, a supply line, and a chain. A plumber's tape, an adjustable wrench, a sponge, and a bucket are enough for the simple work. Turn off the water at the shutoff valve behind the toilet, then flush to empty the tank. Have a towel and a small bucket ready, because some water will stay in the bowl and the tank.</p>

<h2>First, identify the symptom</h2>
<p>A running toilet usually means water is leaking from the tank into the bowl. A weak flush usually means the bowl is not getting enough water or the flush path is partly blocked. A slow drain is often a clog in the trap or the branch line, not the toilet itself. A drip at the supply wall is usually the supply line, the shutoff valve, or the connection to the tank.</p>
<p>Write down what you see before you change anything. Does the water run into the bowl constantly, or only when the tank fills? Does the flush sound weak, or does it flush but not carry the waste? Is the leak coming from the supply, the tank bolts, the base, or the drain? The answer tells you which part to touch.</p>

<h2>Running toilet: start with the flapper</h2>
<p>Shut off the supply and flush to drain the tank. Unhook the chain from the flush lever and lift the flapper off the pegs. Look at the flapper for cracks, mineral buildup, or a worn seal. A rubber band or a quick wipe can tell you whether the seat is clean, but a worn flapper needs replacement.</p>
<p>Clean the seat and the rim with a cloth, then fit a new flapper of the same type and height. Attach the chain with a little slack so the flapper can seal but the lever can still lift it. Turn the water on and let the tank fill. Flush a few times and watch the flapper close. If the toilet still runs, check the chain length, the float height, and the flush valve seat.</p>
<p>If the flapper is fine, the fill valve may be the problem. A fill valve that is set too high can overflow into the overflow tube, and a worn seal can leak into the bowl. Replace the fill valve if it will not shut off, and adjust the float so the water stops below the overflow opening.</p>

<h2>Weak flush: check the path, not just the flush</h2>
<p>A weak flush can come from a partial clog, a low water level in the tank, or a rim jet that is blocked by mineral scale. Lift the lid and look at the bowl. If the water is slow to swirl, check the rim holes with a small brush or a hanger. If the tank water level is low, adjust the fill valve or the float.</p>
<p>If the bowl drains slowly, try a plunger before you use a chemical drain cleaner. A chemical cleaner can sit in the trap and damage rubber parts, and it can make a clog harder to see. Use a plunger with a good seal, and flush with a full tank afterward. If the clog is still there, the trap or the branch line may need a professional.</p>
<p>Check the flush valve and the flapper seat as well. A flush valve that does not open fully can reduce the flush, and a flapper that hangs can let water trickle. Replace the parts that are worn, and test the flush with a few full loads before you call the job done.</p>

<h2>Supply leak and the base</h2>
<p>Turn off the supply and open the tank to relieve pressure. Dry the supply line and the connection with a towel. Wrap the compression nut with plumber's tape if the manufacturer allows it, and tighten the connection gently. Do not overtighten a plastic fitting. If the supply line itself is cracked or bulging, replace it with a new braided or rubber line of the same size.</p>
<p>A leak at the base is different. Water around the base can come from the wax ring, the tank bolts, or a crack in the bowl. Dry the area, flush, and watch for a few minutes. If water appears at the base, the wax ring or the flange is the likely cause. That job usually means shutting off the water, removing the tank, and replacing the ring, which is beyond a quick 30-minute repair.</p>
<p>If the bowl is cracked, the floor is soft, or water is coming from the drain side, stop. A cracked bowl can leak into the floor, and a soft floor can hide a bigger problem. Take photos and call a plumber.</p>

<h2>Parts, tools, and the test</h2>
<p>Keep a small toilet kit: a flapper, a fill valve, a supply line, plumber's tape, an adjustable wrench, a sponge, a bucket, and gloves. Match the flapper to the valve, and match the supply line to the shutoff and the tank. Take the old part with you to the store if you are not sure.</p>
<p>Test in this order: fill the tank, flush, watch the flapper close, listen for the fill valve to shut off, and check the supply connection with a dry paper towel. Let the toilet sit for a few minutes and look again. A drip that appears only after the tank fills is easy to miss.</p>
<p>If the toilet still runs after the flapper, the fill valve, and the chain, check the overflow tube and the flush valve seat. If the water level is too high, adjust the float. If the water level is too low, the fill valve may not be delivering enough pressure. If none of that works, the flush assembly may need replacement.</p>

<h2>What a toilet repair costs</h2>
<table>
<thead><tr><th>Job or part</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Flapper replacement</td><td>$10-$25</td></tr>
<tr><td>Fill valve replacement</td><td>$15-$60</td></tr>
<tr><td>Supply line replacement</td><td>$10-$30</td></tr>
<tr><td>Chain or flush valve repair</td><td>$5-$50</td></tr>
<tr><td>Wax ring replacement, installed</td><td>$150-$400</td></tr>
<tr><td>Toilet replacement, installed</td><td>$250-$600</td></tr>
<tr><td>Plumber service call</td><td>$75-$200</td></tr>
<tr><td>Emergency repair, after hours</td><td>$200-$600</td></tr>
</tbody>
</table>
<p>These are typical ranges for a standard toilet in a Knoxville-area home. A two-piece toilet, a small space, or a wall that must be opened adds cost. The cheapest fix is usually the flapper, which is why you check that first.</p>

<h2>When 30 minutes is not enough</h2>
<p>Stop and call a plumber if the bowl is cracked, the floor is soft or sagging, water leaks from the base after the tank is dry, or the clog will not clear with a plunger. A toilet that keeps running after a new flapper and fill valve may have a cracked flush valve or a bad fill valve seat.</p>
<p>If the toilet is old and the parts are unavailable, a replacement may be the better spend. Measure the rough-in before you buy, and check the height and the drain position. If you are replacing a toilet, shut off the water, drain the tank and bowl, and disconnect the supply before you lift anything.</p>
""",
    "before": "Shut off the supply and confirm the tank is empty before you pull a valve. Keep a bucket and towels nearby, do not overtighten plastic fittings, and stop if the bowl is cracked, the floor is soft, or water is leaking from the base.",
    "faqs": [
        ("Why does my toilet keep running after I replaced the flapper?", "Check the chain length, the seat cleanliness, and the flapper height. The flapper may be the wrong type or may not be seated. If the seal looks good, the fill valve or the flush valve seat may be the cause."),
        ("How do I fix a weak flush?", "Check the tank water level, the rim jets, and the flapper. A partial clog can reduce the flush, so try a plunger first. If the flush valve does not open fully, replace the worn parts."),
        ("Can I fix a leak at the base myself?", "Only if you are comfortable shutting off the water and replacing the wax ring. That job is more involved than a flapper or fill valve repair, and a cracked bowl or a soft floor means call a plumber."),
        ("What tools do I need for a quick toilet repair?", "A flapper, a fill valve, a supply line, plumber's tape, an adjustable wrench, a sponge, a bucket, and gloves. A small putty knife and a rag help with the base and the tank bolts."),
    ],
    "cta_title": "Check the flapper first, then the fill valve",
    "cta_text": "Most running toilets are a cheap part and a five-minute adjustment. Work in order, test each change, and stop when the bowl is cracked or the floor is soft. If the problem is the base or the drain, call a plumber with photos.",
    "related": [
        ("How to Repair a Toilet, Complete Guide", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair: Fix a Running Tank, Weak Flush, and Base Leak", "page260_toilet-toilet-repairs-near-me.html"),
        ("Toilet Repair Tips: Habits That Prevent Water Waste", "page246_toilet-toilet-repair-tips.html"),
        ("How Much Does Toilet Repair Cost in 2026?", "page256_toilet-toilet-repair-cost.html"),
        ("Toilet Repair Services: When to Hire a Plumber", "page258_toilet-toilet-repair-services.html"),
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
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
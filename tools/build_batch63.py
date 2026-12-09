"""Batch 63: finish the door, storage shelf, and home computer pages.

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
    "file": "page82_doors-doors-repair.html",
    "url": "page82_doors-doors-repair.html",
    "title": "How to Repair a Door: Hinge, Latch, and Swelling Fixes",
    "desc": "Fix a squeaky, sagging, or sticking door by cause: hinge adjustment, strike plate work, swelling, and weatherstripping, with cost ranges and DIY limits.",
    "h1": "How to Repair a Door",
    "crumb": "Door Repair",
    "img": "img-front-door.jpg",
    "alt": "A solid interior door with a brass knob and a straight hinge line",
    "answer": "Most door problems are hinge sag, wood swelling, or a latch that has drifted out of alignment. Fix the hinge and the latch first. A door that needs planning, frame work, or a new core is a different job.",
    "body": """
<h2>First, identify the door and the symptom</h2>
<p>The repair depends on the door, not just the noise. A hollow-core interior door is a thin skin over a honeycomb frame. It is easy to dent and cheap to replace. A solid wood door can be sanded, planed, and adjusted for years. A steel or fiberglass exterior door carries a lock, a closer, and a frame that is part of the security system. If the door is glass, stop there. Tempering and laminating are not field repairs.</p>
<p>Check the gap around a closed door with a piece of string or a straightedge. Even, small gaps on all sides usually mean the door hangs straight and the problem is the latch or the weatherseal. A gap that grows from top to bottom, or a door that rides on the floor, points to hinge sag or a swollen bottom edge.</p>

<h2>The three causes behind most sticking doors</h2>
<h3>Hinge sag</h3>
<p>Hinges carry the door's weight. Over time the screws in the jamb side work loose, especially on a door heavier than the hinge can hold. The door drops, the top gap closes, and the latch stops lining up. Look for a wedge-shaped gap at the top and a scratch mark on the floor or threshold at the bottom.</p>
<h3>Swelling and seasonal movement</h3>
<p>Wood moves with humidity. A door that fits in January can press against the frame in July. The tell is uneven sticking: one corner binds, or the door rubs on the same side every time. A door that sticks only after rain or a humid stretch is usually swelling, not a broken hinge.</p>
<h3>Latch and strike misalignment</h3>
<p>The latch may be fine while the strike plate has shifted, or the mortise has crumbled. Signs include a latch that clicks but does not catch, a door that closes itself, and a key that needs a push or a lift to turn.</p>

<h2>Fix a squeak without taking the door apart</h2>
<ol class="steps">
<li>Lift the door slightly and see whether the sound comes from the top or bottom hinge. Slip a thin shim under one corner at a time to test.</li>
<li>Remove the hinge pin. Tap it up and out with a nail and a hammer, working from the bottom pin upward.</li>
<li>Clean the pin and the knuckle with a rag. Clear out grit and old lubricant that has turned to paste.</li>
<li>Put a small amount of white lithium grease on the knuckle, not the pin. Wipe off the excess so it does not collect dust.</li>
<li>Reinsert the pin and tap it home with a block and a hammer. Work the door up and down several times.</li>
<li>If the pin is worn or the hinge is bent, replace the hinge with the same size and the same number of screws.</li>
</ol>
<p>If the squeak comes from the bottom rubbing the floor, the fix is different. Check for a swollen bottom edge or a shifted hinge before adding shims.</p>

<h2>Fix a sagging door</h2>
<p>A sagging door usually needs the hinges adjusted, not replaced. Start with the screws that hold the hinge to the jamb, because those loosen first.</p>
<ol class="steps">
<li>Close the door and measure the gap at the top and along the latch side with a straightedge.</li>
<li>Open the door and remove the screws from the top hinge's jamb side. If they spin without gripping, the wood is stripped.</li>
<li>Drive a longer screw, three inches or more, so it reaches a stud or the back of the jamb. This alone often pulls the door back up.</li>
<li>If the hole is completely stripped, glue a hardwood plug into it, let it cure, and redrill for a new screw.</li>
<li>Shim the hinge if the door still sits low. A thin cardboard or plastic shim behind the hinge leaf moves the door away from the jamb.</li>
<li>Check the gap again and adjust the bottom hinge only as needed. One or two shims are usually enough.</li>
</ol>
<p>Do not pull all the hinge screws at once on a heavy door. The door can drop and the hinges can bend. Wedge it open or use a helper.</p>

<h2>Fix a door that will not latch</h2>
<p>Work from the latch outward. Watch the latch tip with a light behind it as you close the door slowly.</p>
<ul>
<li>If the latch misses the strike plate by a few millimeters, loosen the plate and shift it up or down, then re-drive the screws.</li>
<li>If the latch is short or the strike is set too deep, file the opening slightly or deepen the mortise with a chisel, a few strokes at a time.</li>
<li>If the latch is fine but the door will not close, the problem is alignment. Adjust the hinges first. Changing the strike only hides it.</li>
<li>If the plate is loose in a cracked jamb, plug the hole with a glued dowel, let it cure, and re-screw.</li>
</ul>
<p>Test the deadbolt and the latch separately. A door that latches but does not lock is a security problem, and a lock that has to be forced is worse than no lock.</p>

<h2>Swelling, sanding, and sealing</h2>
<p>If the door rubs on one edge, find the exact line with a block of wood or a sheet of carbon paper. Sand the high spot lightly with 120-grit, going with the grain. Do not remove a full inch to stop a rub. You will change the fit and the look.</p>
<p>Seal the bare edge with paint or a wood sealer. End grain keeps taking on moisture and will swell again. Check the top and side gaps once the finish dries.</p>

<h2>What it costs to repair a door</h2>
<p>Ranges are for a typical repair in the Knoxville area. Labor and access matter more than the part on small jobs, and an exterior door costs more because the work happens outdoors.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Lubricate or adjust hinges</td><td>$0 to $40</td><td>Whether the door has to come off its hinges</td></tr>
<tr><td>Tighten or replace hinge screws</td><td>$20 to $80</td><td>Stripped holes and the length of screw needed</td></tr>
<tr><td>Longer screws into the stud</td><td>$50 to $150</td><td>Access and whether a pro is needed</td></tr>
<tr><td>Shim a hinge</td><td>$100 to $300</td><td>Door weight and how much shimming is required</td></tr>
<tr><td>Adjust or replace a strike plate</td><td>$100 to $300</td><td>Cracked jamb or a deep mortise</td></tr>
<tr><td>Deepen a strike mortise</td><td>$150 to $400</td><td>Tool access and how much wood is removed</td></tr>
<tr><td>Replace weatherstripping</td><td>$150 to $450</td><td>Perimeter and whether the door has to come off</td></tr>
<tr><td>Sand and seal a rubbing edge</td><td>$150 to $400</td><td>Extent of the rub and finish color match</td></tr>
<tr><td>Replace a hollow-core interior door</td><td>$150 to $400</td><td>Size, material, and removal of the old door</td></tr>
<tr><td>Replace a solid wood door</td><td>$300 to $700</td><td>Glass or panel style and hardware</td></tr>
<tr><td>Replace a frame or jamb</td><td>$400 to $1,000</td><td>Rot, shimming, and whether the wall is opened</td></tr>
<tr><td>Install a deadbolt or lock set</td><td>$150 to $400</td><td>Door type and whether the holes line up</td></tr>
<tr><td>Adjust a sliding or barn door</td><td>$100 to $350</td><td>Track condition and hardware replacement</td></tr>
<tr><td>Remove and reinstall a heavy door</td><td>$150 to $350</td><td>Door weight and whether it has glass</td></tr>
</table>

<h2>When to call a door pro</h2>
<ul>
<li>The frame or jamb is rotted, crumbling, or pulling away from the wall.</li>
<li>The door needs planing, or the exterior door has a lock and closer that must stay aligned.</li>
<li>The door is part of a fire-rated or security assembly, or it is a glass door.</li>
<li>The panels are dented or the door has swollen beyond adjustment.</li>
<li>You are installing a lock set and the holes do not line up.</li>
</ul>
<p>A pro can also swap a door quickly when the old one is already out of the opening, which is often faster than a repair that keeps failing.</p>
""",
    "faqs": [
        ("Why does my door stick only in the summer?", "Wood swells as humidity rises, so a door that clears in winter can bind in July. Find the rubbing line, sand it lightly, and seal the bare edge. If the door binds every day of the year, the cause is more likely hinge sag or a frame that has moved."),
        ("How do I know whether the hinge is loose or the door is swollen?", "Look at the gap around the door. Even gaps point to swelling or the latch. A gap that is wider at the top, a door that rides on the floor, and a top hinge that wobbles all point to sag. Test by shimming one hinge at a time and watching the gap change."),
        ("Can I fix a stripped screw hole myself?", "Often yes. Clean the hole, glue in a hardwood plug, let it cure, and redrill. A longer screw that reaches a stud can also work without a plug. If the jamb itself is crumbling, the repair will not hold and the frame needs work."),
        ("What should I do if the door will not lock at all?", "Check the strike plate and the latch first, then test the deadbolt with the door open. If the bolt is fine but the door will not close, the door is sagging. If the bolt binding is inside the door, stop and call a locksmith. A door that cannot lock is a security issue, not just an inconvenience."),
    ],
    "before": "Prop the door before you remove a hinge pin so it cannot swing into a wall or a glass panel. Work on an exterior door with the lock still functional, and do not leave an opening unlatched overnight. Keep screws in a cup, not on the floor, and wear eye protection when drilling near the frame.",
    "cta_title": "Get a door repair quote before the frame opens",
    "cta_text": "Ask for the scope by hinge, latch, or frame, plus a total price and a written warranty. A clear scope tells you whether a pro is worth the call or the job is a simple adjustment.",
    "related": [
        ("Door Repair: Start With the Hinge, the Latch, and the Swing", "page88_doors-doors-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Siding Repair: What to Check Before You Call", "page108_siding-siding-repairs.html"),
        ("Deck Repair: Boards, Rails, and Fasteners", "page122_deck-deck-repair.html"),
    ],
})

PAGES.append({
    "file": "page134_storage-storage-repair.html",
    "url": "page134_storage-storage-repair.html",
    "title": "How to Repair Storage Shelves and Wall Systems Safely",
    "desc": "Fix sagging shelves, loose anchors, and failing cabinet hardware by wall type, with weight limits, anchor choices, and Knoxville repair costs that make sense.",
    "h1": "How to Repair Storage Shelves and Shelving Systems",
    "crumb": "Storage Repair",
    "img": "img-storage.jpg",
    "alt": "Wooden storage shelves mounted on a garage wall with boxes on the top shelf",
    "answer": "A sagging shelf is usually a span or anchor problem, not a shelf problem. Find what the wall is made of, move the load onto studs or a proper anchor, and fix the support that is carrying it. A shelf that bows in the middle needs a middle support more than new brackets.",
    "body": """
<h2>Find out what is holding the shelf up</h2>
<p>The anchor matters more than the bracket. A stud or masonry wall can take a lot of weight. A sheet of drywall alone can take almost nothing, no matter how large the screw. Start by finding the wall behind the shelf.</p>
<ul>
<li>Look for studs with a stud finder, a small magnet that finds screws, or a thin nail probe in a spot that is not visible. Old homes do not always follow 16-inch spacing, and plaster walls can hide a frame in an unexpected place.</li>
<li>Tap the wall and listen for a change in sound. A solid, dull thud usually means framing or masonry. A hollow sound means empty cavity.</li>
<li>Check for the closet or cabinet frame behind the drywall. Anchoring into a cabinet side is often stronger than a random stud.</li>
<li>On masonry, drill into the mortar joint only if the manufacturer allows it. The brick or block face is stronger.</li>
</ul>
<p>If the shelf is on a wall that is mostly drywall over an empty cavity, no screw is going to make that strong. Add blocking, use a toggle bolt rated for the load, or move the shelf to a stud.</p>

<h2>Why shelves sag</h2>
<p>A shelf sags for one of four reasons. The span is too long for the depth and the load. The brackets are spaced too far apart. The fasteners have pulled out of a weak wall. Or the shelf itself has been overloaded and the middle has bowed.</p>
<p>Measure the bow with a straightedge across the shelf. A small dip that does not grow is cosmetic. A dip that keeps getting deeper, or a shelf that now holds boxes unevenly, means the support is failing. Pull a few boxes off and look at the bracket screws. A bracket that has pulled a groove in the drywall is loose, and tightening it will not fix the wall.</p>

<h2>Repair a sagging shelf</h2>
<ol class="steps">
<li>Empty the shelf and set the load somewhere else. Weight on a wobbly bracket can pull the whole wall out.</li>
<li>Remove the brackets and check the screws. Pulled screws mean the wall was carrying more than it could.</li>
<li>Locate the studs or the cabinet behind the shelf and mark them.</li>
<li>Move the brackets closer together or add a center bracket, depending on the span. A shelf that is 48 inches wide usually wants a support in the middle.</li>
<li>Attach new brackets to the studs with screws long enough to bite, or use rated toggle bolts in the drywall.</li>
<li>Set the shelf back on, check it with a level, and add the weight back slowly, starting light.</li>
</ol>
<p>If the shelf is adjustable on standards, the sag may be a worn pin or a shelf that was set too far apart. Replace the pin and check that the standards are still level and attached.</p>

<h2>Anchors that hold, and anchors that do not</h2>
<p>The right anchor depends on the wall and the load. Match the anchor to the wall, not to the bracket.</p>
<table>
<tr><th>Anchor or fastener</th><th>Best wall</th><th>What it holds</th><th>Watch out for</th></tr>
<tr><td>Wood screw into a stud</td><td>Plaster or drywall over framing</td><td>Heavy shelves and cabinets</td><td>Needs to hit the stud, not the drywall</td></tr>
<tr><td>Lag screw or structural screw</td><td>Solid stud or block</td><td>Heavy cabinets, TVs, shelving units</td><td>Needs a pilot hole and real impact or drill</td></tr>
<tr><td>Plastic expansion plug</td><td>Masonry, block, or concrete</td><td>Light to medium wall hangings</td><td>Pulls out of crumbling mortar</td></tr>
<tr><td>Metal sleeve anchor</td><td>Masonry</td><td>Medium loads, shelves, brackets</td><td>Must be the right diameter for the hole</td></tr>
<tr><td>Wedge anchor</td><td>Concrete or block</td><td>Heavy shelving and garage units</td><td>Can crack old, thin concrete</td></tr>
<tr><td>Toggle bolt</td><td>Drywall over an empty cavity</td><td>Medium loads, shelves, mirrors</td><td>Needs room behind the wall to swing open</td></tr>
<tr><td>Snap toggle</td><td>Drywall, thin or thick</td><td>Medium loads, TV mounts</td><td>Pull-through if the wall paper is old and weak</td></tr>
<tr><td>Drywall screw only</td><td>Never for load</td><td>Nothing worth noting</td><td>Pulls out with a few pounds</td></tr>
<tr><td>Adhesive strip</td><td>Smooth, clean drywall or painted metal</td><td>Light frames and small baskets</td><td>Not for anything heavy or hot</td></tr>
<tr><td>Through-bolt with a backing board</td><td>Any wall with cavity access</td><td>Heavy built-in shelving</td><td>Requires opening the wall or back panel</td></tr>
<tr><td>Closet rod bracket screw</td><td>Stud behind drywall</td><td>Closet rods and light shelves</td><td>Plastic anchors are not enough for a full rod</td></tr>
<tr><td>Corner bracket into stud</td><td>Framed wall</td><td>Tall bookcases and dressers</td><td>Use anti-tip hardware as well</td></tr>
<tr><td>Shelf pin in a standard</td><td>Adjustable closet system</td><td>Light shelves and bins</td><td>Load rating is per pin, not per shelf</td></tr>
<tr><td>Wall-mount bracket with two studs</td><td>Framed wall</td><td>Wide, heavy wall shelving</td><td>Both screws must reach a stud</td></tr>
</table>

<h2>Cabinet and closet hardware</h2>
<p>Cabinet doors and drawers fail in predictable ways. A door that sags usually means a loose hinge, a worn hinge, or a shelf above that is pulling the cabinet out of square.</p>
<ul>
<li>Loose hinge screws: use a longer screw that reaches the cabinet frame, or plug and redrill the hole.</li>
<li>Worn hinges: replace them with the same mount and finish. A mismatched hinge will not sit flush.</li>
<li>Drawer slides: clean the rails, check for a bent runner, and replace the slide if it does not glide.</li>
<li>Shelf pins: replace missing or cracked pins and check that the standards are level.</li>
<li>Handles and knobs: a loose handle is usually a stripped hole. Plug it and use a longer screw.</li>
</ul>
<p>Adjust the doors before you replace anything. Most cabinets have hinge adjustment screws that move the door in and out or up and down. A door that rubs the frame can often be fixed with a quarter turn instead of a new part.</p>

<h2>Built-ins and units that no longer sit level</h2>
<p>A bookcase, dresser, or storage unit that has started to lean is a tip-over risk, not just an eyesore. Find the cause before you shim it. A unit that has settled on one corner may need a shim under the foot. A unit that has pulled away from the wall needs a strap or a bracket into a stud.</p>
<p>Use an anti-tip strap on any tall unit, even if it looks stable. Anchor it to a stud or to a proper wall anchor, and check the strap tension once a year. A unit that is heavy on top and light on the bottom is the one that tips.</p>

<h2>What it costs to repair storage shelving</h2>
<p>Prices are for a typical repair in the Knoxville area. The anchor type and the wall access drive the cost more than the shelf itself.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Tighten or replace shelf brackets</td><td>$75 to $250</td><td>Number of brackets and whether the shelf comes down</td></tr>
<tr><td>Add a center support bracket</td><td>$100 to $300</td><td>Span and whether it hits a stud</td></tr>
<tr><td>Replace shelf pins and standards</td><td>$50 to $200</td><td>Number of rows and whether the system is still square</td></tr>
<tr><td>Re-anchor a shelf into studs</td><td>$150 to $400</td><td>Wall access and how many fasteners are needed</td></tr>
<tr><td>Install toggle bolts in drywall</td><td>$150 to $450</td><td>Load rating and whether blocking is needed</td></tr>
<tr><td>Replace cabinet hinges</td><td>$100 to $350</td><td>Number of doors and hinge style</td></tr>
<tr><td>Replace drawer slides</td><td>$150 to $450</td><td>Slide length and whether the drawer is out the front</td></tr>
<tr><td>Fix a leaning or untitled bookcase</td><td>$150 to $500</td><td>Height, anti-tip hardware, and wall type</td></tr>
<tr><td>Add anti-tip straps to existing units</td><td>$100 to $300</td><td>Number of units and stud location</td></tr>
<tr><td>Repair a shelf that bowed under load</td><td>$200 to $600</td><td>Span, depth, and whether the shelf must be replaced</td></tr>
<tr><td>Build a new wall shelf or ledge</td><td>$250 to $800</td><td>Length, material, and anchoring method</td></tr>
<tr><td>Replace a closet rod and brackets</td><td>$150 to $450</td><td>Rod length and mounting surface</td></tr>
<tr><td>Remove and reset a built-in unit</td><td>$300 to $900</td><td>Cabinet size and whether the wall is opened</td></tr>
<tr><td>Wall repair after anchors pulled out</td><td>$200 to $700</td><td>Holes, patching, and repainting</td></tr>
</table>

<h2>When to call a pro</h2>
<ul>
<li>The shelf or unit is pulling out of the wall, or the wall itself is bowing.</li>
<li>The anchor has to go into a wall you cannot see behind, such as a tiled or plaster wall.</li>
<li>The load is heavy and the unit is tall, which makes a tip-over a real risk.</li>
<li>The cabinet is built in and the repair means opening a wall or a back panel.</li>
<li>You have removed a shelf and the studs are not where the brackets were.</li>
</ul>
<p>A handyman or carpenter can usually re-anchor a shelf in one visit. The value is in knowing where the framing is and choosing an anchor that will hold the load for years, not just until the next move.</p>
""",
    "faqs": [
        ("Why does my shelf sag in the middle?", "The span is too long for the load, or the brackets are too far apart. Add a center bracket or move the brackets closer together. If the shelf itself is bowed, replace it rather than adding another bracket under a weak shelf."),
        ("What anchor should I use in drywall?", "A toggle bolt or snap toggle rated for the load, not a plastic plug or a drywall screw. If you can reach a stud, screw into the stud instead. Toggle bolts need room behind the wall to open, so check before you drill."),
        ("Can I put a heavy shelf on plaster walls?", "Yes, but plaster is brittle and the lath behind it can be weak. Anchor into the framing or use masonry-style anchors that spread the load, and avoid drilling through crumbling plaster. A pro can locate the studs without hitting the plaster surface."),
        ("How do I know if a cabinet needs new hinges or just adjustment?", "Check the adjustment screws first. Most doors move in and out with a small screw. If the hinge is loose, cracked, or the screw holes are stripped, replace the hinge or plug and redrill. A door that rubs the frame is usually adjustable."),
    ],
    "before": "Clear the shelf and set the load somewhere else before you remove a bracket. Find the studs first and mark them, and wear eye protection when drilling overhead. Keep children away from tall units while they are unanchored, and test every anchor with a light pull before you put the load back.",
    "cta_title": "Get a shelving quote before you anchor again",
    "cta_text": "Tell the pro what is on the shelf, how wide the span is, and what the wall is made of. A good quote names the anchor, the fasteners, and whether any wall work is included.",
    "related": [
        ("Storage Unit and Home Storage Repairs: Doors, Tracks, and Shelving", "page140_storage-storage-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
        ("Home Improvement: A Practical Guide for Knoxville Homeowners", "page134_home-improvement-home-improvement.html"),
        ("Home Maintenance: What to Do and When to Do It", "page113_maintenance-maintenance.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page244_computer-computer-repair.html",
    "url": "page244_computer-computer-repair.html",
    "title": "How to Repair a Computer at Home: Safe Fixes and Limits",
    "desc": "Back up first, then try what is safe: power, memory, storage, heat, and software. Know when a board or power supply job needs a shop, with real cost ranges.",
    "h1": "How to Repair a Computer",
    "crumb": "Computer Repair",
    "img": "img-computer.jpg",
    "alt": "An open desktop computer tower showing a drive and a power supply",
    "answer": "Back up before you change anything. Then work the easy layers first: power, memory, storage, heat, and software. A desktop is often a good homeowner repair. A laptop with a board or power supply problem usually needs a shop, and data recovery is always a shop job.",
    "body": """
<h2>Before you open anything</h2>
<p>Back up the data first. If the machine still boots, copy the important files to an external drive or a cloud account. If it does not boot and the drive is fine, remove the drive and read it with a USB adapter before you try repairs. Once you start swapping parts, you may not be able to get to the data in the same way.</p>
<p>Note the machine's model and whether it is a desktop or a laptop. Laptops are built differently: the memory and storage are often under the keyboard, the power supply is built in, and the board is not meant to be opened by a homeowner. Check the manufacturer's guide before removing anything. If the machine is under warranty, opening it can void the coverage.</p>

<h2>The five areas worth checking</h2>
<h3>Power</h3>
<p>Start with the simplest thing: the outlet, the cable, and the switch. Test the outlet with another device. On a desktop, check the switch on the back of the power supply and make sure the cable is fully seated at both ends. A machine that lights up but does not start may have a failed power supply or a loose connector inside.</p>
<h3>Memory</h3>
<p>Reseating the RAM is one of the few repairs that fixes a surprising number of no-start and random-crash problems. Power down, unplug, and hold the power button for a few seconds to drain the board. Remove the modules, blow out the slots, and push them back until the clips close. Try one module at a time if the machine still does not start.</p>
<h3>Storage</h3>
<p>A failing drive often sounds like clicking, grinding, or a machine that boots slowly and then hangs. Check the drive health if the computer still starts. If the drive is failing, copy the data before you replace it. An SSD upgrade is one of the best speed improvements you can make, but it does not help a machine that will not boot.</p>
<h3>Heat</h3>
<p>Dust is the usual cause of overheating. A fan that is noisy or slow, a machine that shuts down after twenty minutes, or a hot exhaust all point to blocked airflow. Blow out the vents and fans with the machine unplugged. If you are comfortable opening the case, clean the heatsink and check that the fan spins freely.</p>
<h3>Software</h3>
<p>Slow performance, crashes, and strange pop-ups can be software. Run a malware scan, check for pending updates, and look at what starts automatically. Safe mode can separate a software problem from a hardware one. If the machine starts normally in safe mode, the issue is more likely a driver, a startup program, or failing memory than the board.</p>

<h2>Repairs a careful homeowner can do</h2>
<ol class="steps">
<li>Back up the data, then power down and unplug the machine.</li>
<li>Open the case only if the design allows it and the warranty is not a concern.</li>
<li>Reseat the memory modules and check that the drive cable is fully connected.</li>
<li>Clean the vents and fans, and check that the CPU fan spins when the machine is on.</li>
<li>If the drive is failing and you have the data, install a new drive and clone or reinstall the system.</li>
<li>Test the machine for a day before you call the repair finished. Run a few files and a speed test.</li>
</ol>
<p>Thermal paste is optional. If the CPU temperature is high and the heatsink is already clean, a paste refresh can help, but it is easy to make worse by squeezing out paste onto the board. If you are not comfortable, leave it to a shop.</p>

<h2>What should stay in the shop</h2>
<ul>
<li>Motherboard or power supply replacement on a laptop, or any repair that requires pulling the board apart.</li>
<li>Data recovery from a drive that is clicking, making noise, or will not be read.</li>
<li>Liquid damage, which often needs board-level cleaning and part replacement.</li>
<li>A machine that will not power on at all after the cable, outlet, and memory checks.</li>
<li>A warranty repair, where the manufacturer should handle the work.</li>
</ul>
<p>A shop can test the power supply with a meter and swap parts one at a time. That is the difference between a guess and a diagnosis, and it is worth paying for when the data or the machine matters.</p>

<h2>What it costs to repair a computer</h2>
<p>Ranges are for a typical Knoxville repair and vary by whether the work is done in person or by mail. Diagnostics are often the first charge and may be applied to the repair.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostics and bench fee</td><td>$50 to $150</td><td>Whether the fee is credited to the repair</td></tr>
<tr><td>Clean out a desktop case</td><td>$50 to $125</td><td>Dust level and whether the fans need replacing</td></tr>
<tr><td>Reseat or replace memory</td><td>$50 to $150</td><td>Module cost and laptop access</td></tr>
<tr><td>Install or clone an SSD</td><td>$100 to $300</td><td>Drive size, cloning, and Windows reinstall</td></tr>
<tr><td>Replace a power supply</td><td>$150 to $350</td><td>Desktop or laptop and wattage needed</td></tr>
<tr><td>Replace a motherboard</td><td>$250 to $700</td><td>Model, compatibility, and data transfer</td></tr>
<tr><td>Replace a laptop screen</td><td>$150 to $450</td><td>Resolution and whether the bezel comes apart</td></tr>
<tr><td>Replace a laptop keyboard</td><td>$150 to $400</td><td>Keyboard type and whether the top case comes off</td></tr>
<tr><td>Repair a broken hinge</td><td>$150 to $400</td><td>Laptop model and hidden cable damage</td></tr>
<tr><td>Virus or malware removal</td><td>$75 to $250</td><td>How deep the infection is and whether files are affected</td></tr>
<tr><td>Driver or operating system repair</td><td>$100 to $300</td><td>Reinstall versus repair and backup time</td></tr>
<tr><td>Data recovery from a failed drive</td><td>$300 to $2,500+</td><td>Whether the drive is still readable and the amount of data</td></tr>
<tr><td>Install a new optical drive or card reader</td><td>$75 to $200</td><td>Model fit and cable access</td></tr>
<tr><td>Travel or shop visit fee</td><td>$50 to $150</td><td>Distance and whether it applies to the repair</td></tr>
</table>

<h2>When to stop and call a shop</h2>
<p>Stop if the machine will not power on after the cable, outlet, and memory checks. Stop if you smell burning or see a swollen capacitor. Stop if the data is the important part and the drive is behaving badly. And stop if you have opened the case twice and the problem is the same.</p>
<p>A good shop will tell you what they found, what it costs, and what happens if the repair does not fix it. Ask for that in writing before they start, especially on a data recovery job.</p>
""",
    "faqs": [
        ("Can I replace my own hard drive or SSD?", "Usually yes on a desktop, and sometimes on a laptop if the service manual says so. Back up first, use the right drive type, and reinstall or clone the operating system. If the data matters more than the cost, let a shop copy the drive before you change anything."),
        ("Why does my computer turn on but not start?", "Check the monitor cable and the outlet first. Then reseat the memory and the drive cable. If it still stops before the operating system loads, the drive, memory, or board is the likely cause, and that is when a shop test saves you time."),
        ("Is it worth repairing an older computer?", "If the data and the basic tasks matter, an SSD and memory upgrade can extend its life for a small cost. If the repair is close to the price of a new machine, or the board is failing, replacing it is usually the better spend."),
        ("Should I open the case to clean it?", "Yes, if you can do it safely. Unplug the machine, hold the power button to drain the board, and blow dust out with short bursts. Do not spin a fan with compressed air, and do not touch the inside of a power supply."),
    ],
    "before": "Back up before you open anything, and unplug the machine and hold the power button for a few seconds before touching parts. Work on a table, keep screws in a cup, and do not touch the inside of a power supply. If the machine is under warranty, check the terms first.",
    "cta_title": "Get a computer repair quote before you replace parts",
    "cta_text": "Ask for a diagnosis, the parts they would use, and a total price before work starts. A clear quote makes it easy to compare a shop against the cost of a new machine.",
    "related": [
        ("Computer Repair: Start With the Symptom, Not the Part", "page250_computer-computer-repairs.html"),
        ("Electronics Repair: What a Technician Can and Cannot Fix", "page224_electronics-electronics-repair.html"),
        ("Mobile Phone Repair: What to Expect and How to Choose", "page264_mobile-mobile-repair.html"),
        ("Phone Repair: Symptoms, Costs, and When to Replace", "page284_phone-phone-repair.html"),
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
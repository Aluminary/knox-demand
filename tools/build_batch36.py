"""Batch 36: door, jewelry, and computer repair hubs."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page88_doors-doors-repairs.html",
    "url": "page88_doors-doors-repairs.html",
    "title": "Door Repair: Hinge, Latch, and Swelling Fixes That Work",
    "desc": "Door repair usually starts with the hinge, the latch, or the wood. Learn to fix a sagging door, a sticking door, a failed strike, and when a new door is needed.",
    "h1": "Door Repair: Start With the Hinge, the Latch, and the Swing",
    "crumb": "Doors",
    "img": "img-front-door.jpg",
    "alt": "A solid front door with a deadbolt and a brass kick plate",
    "answer": "A door repair is usually one of four things: a hinge that has lost its grip, a latch or strike plate that is out of alignment, wood that has swollen or shrunk, or damage to the door, frame, or jamb. The first two are adjust-and-parts jobs. The third is a sand-and-seal job in mild cases. The fourth is where a repair may stop making sense.",
    "body": """
<h2>What a door repair covers</h2>
<p>A door repair covers hinges, latches and strike plates, swollen wood, and damage to the door or frame. The work is usually cheap when it is an adjustment, and it gets expensive when the frame or the door itself is involved.</p>
<p>Start by watching the door work, not by buying parts. Open and close it slowly and note where it rubs, when it catches, and which direction the problem moves. A door that drags at the top and clears at the bottom has a different cause than one that rubs at the latch side and clears at the top. The location of the rub tells you which hinge or which part is out.</p>

<h2>Start with the symptom</h2>
<ul>
<li><strong>Squeaking</strong>: dry hinge pins, worn hinge barrels, or a loose hinge screw.</li>
<li><strong>Sticking or dragging</strong>: swollen wood, a sagging door, or a strike plate that is out of line.</li>
<li><strong>Will not latch</strong>: the latch is not reaching the strike, or the strike is too high or too low.</li>
<li><strong>Rattling or loose</strong>: loose hinge screws, a worn hinge, or a door that has moved out of square.</li>
<li><strong>Cracked or split</strong>: impact, moisture, or age. Small cracks can be filled; through-cracks and core damage are different.</li>
</ul>
<p>Write down the gap at the top, middle, and bottom of the door, and the gap around the latch side. A uniform gap is normal. A gap that gets wider toward the top means the door is sagging. A gap that is tight at the latch and loose at the head usually points to a hinge or frame problem. A tape measure and a pencil are enough for this first pass.</p>

<h2>Fix the hinge side first</h2>
<p>Most door problems start on the hinge side. Tighten the screws on the hinge leaves, starting with the top hinge. Use the screwdriver that fits the head. A loose screw that turns freely is stripped, and tightening it again will not hold.</p>
<p>For a stripped hinge hole, try a longer screw that reaches the framing behind the door. A three-inch screw can pull the hinge back into solid wood and stop the sag. Do not use a longer screw on the side of the door that faces the room if the frame is thin or the door is hollow, because it can protrude. If the door is hollow-core, add a reinforcement plate or move the hinge rather than relying on the hollow panel.</p>
<p>If a longer screw does not fix it, plug the hole with a hardwood dowel or a wooden matchstick and wood glue, let it cure, and re-drive the screw into the plug. Move the hinge up or down one hole if the door has clearance. A shim behind the hinge leaf can also change the alignment, but a shim changes the gap on the latch side, so test the door before and after.</p>

<h2>Fix a door that sticks or drags</h2>
<p>A door that sticks is usually swollen wood or a hinge that has let the door drop. Check the high spots with a pencil or a coin. Run a thin blade along the edge where it rubs. If the wood is soft and the mark is light, a few passes with a sandpaper block on a straight edge will fix it. Sand with the grain, and stop when the door swings freely. Do not sand through a veneer or into a stain.</p>
<p>Swelling is often seasonal. In a humid summer, wood takes on moisture and the door grows. In a dry winter, it shrinks and the door may rattle. Improve the conditions before you plan to sand: fix a leaking roof or gutter, seal the bottom of the door, add a weatherstrip or a door sweep, and keep the room from staying damp. A door that is sanded down in August may stick again in October.</p>
<p>Check the hinges while you are at it. A door that has dropped will rub along one edge even after you sand. Tighten or shim the hinges first, then see whether the rub is still there. If the door is square and the problem is only a tight spot, sanding is enough. If the door is out of square, the hinge or frame is the real issue.</p>

<h2>Fix a door that will not latch</h2>
<p>A latch that does not catch is usually an alignment problem. Close the door and look at the gap between the latch face and the strike plate. If the latch hits high, the strike is low or the door has dropped. If it hits low, the strike is high or the door has risen. Loosen the strike plate screws and move the plate a few millimeters in the direction that lets the latch seat. File or enlarge the strike opening if the latch is binding on the plate.</p>
<p>If the latch itself is too short to reach the strike, the problem is the door or the jamb, not the plate. A longer latch or a strike on the jamb can help, but check that the latch has room to throw. On a deadbolt, the throw must clear the strike by a small amount. A deadbolt that binds can wear the frame and make the door hard to lock, so fix it before it damages the strike.</p>
<p>Test the lock with the door open and closed. A lock that works with the door open but not closed is an alignment issue. A lock that works neither way may be a broken mechanism or a door that is not sitting in the frame. Do not force the knob or the deadbolt. A bent spindle or a stripped cam can turn a simple adjustment into a replacement.</p>

<h2>Locks, deadbolts, and security doors</h2>
<p>A deadbolt is only as good as the hole around it. The screws that hold the deadbolt and the strike plate should go into solid wood, not into the thin face of a hollow door. If the screws strip, use longer screws that reach the frame, or add a strike plate with a longer throw. A strike plate that only catches a few millimeters of the latch is easy to defeat.</p>
<p>Glass doors and framed doors use different hardware. Hinges for glass doors are sized for the weight and the glass thickness, and they should not be mixed with standard steel hinges. A cracked or chipped glass pane is not a repair. Tempered glass breaks in pieces, and a crack can spread. Replace the pane or the door. If the glass is laminated, a crack may be repairable in some cases, but that is a glazier's call.</p>
<p>Security doors and doors with a heavy steel skin need hardware rated for the weight. A standard hinge may pull out of the frame under load. If the door is a security door, the frame and the hinges are part of the security system. Repair the hardware with the same or better rating, and have the frame checked if it has been forced.</p>

<h2>When the door or frame needs replacing</h2>
<p>Replace the door when the core is damaged, the frame is rotten, or the door is no longer square and cannot be shimmed into place. A hollow-core door with a crushed bottom or a large dent may be cheaper to replace than to repair. A solid-door slab with a surface dent can sometimes be filled and refinished, but a cracked slab usually cannot be saved.</p>
<p>Frame rot is the other stop sign. Probe the jamb and the header with an awl or a screwdriver. Soft, crumbly wood that punches through is rot. Surface stain is not rot. If the rot is in the jamb, the repair may involve cutting out the damaged section and splicing in new wood, which is a carpentry job. If the rot reaches the structural framing, stop and get a contractor.</p>
<p>If the door is original to a historic house, replacement may hurt the character and the value. A matched repair or a sympathetic replacement may be possible. Ask before you order a slab. A door that is the wrong size for the opening can sometimes be rehung or trimmed, but trimming a door changes the match to the frame and may not be worth it.</p>

<h2>What a door repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Lubrication, hinge tightening, and minor adjustment</td><td>$0-$20 DIY</td></tr>
<tr><td>Hinge, strike plate, or latch replacement</td><td>$20-$80 in parts</td></tr>
<tr><td>Sanding, weatherstripping, and door sweep</td><td>$20-$80 in parts and a few hours</td></tr>
<tr><td>Door slab replacement</td><td>$150-$600+ for the door, plus hardware</td></tr>
<tr><td>Frame or jamb repair</td><td>$150-$500+ depending on rot and access</td></tr>
<tr><td>Full door and frame replacement</td><td>$200-$1,000+ installed, depending on size and material</td></tr>
</table>
<p>Prices vary by region, door size, and whether the work is simple adjustment or carpentry. A hinge adjustment is a cheap job that a careful homeowner can finish in an evening. A frame replacement is a different scale, and it may need a permit if the opening changes. Get a second number before you commit to a slab or a frame job.</p>

<h2>When to stop and call someone</h2>
<p>Stop if you see rot in the frame, a door that will not hold in the frame, a crack that runs through the door, or a lock that has been forced. Stop if the door is a fire door, a security door, or a door with a closer that controls the swing. Those have code or safety requirements that a general adjustment does not cover. Stop if you cannot get the door to hang square after two adjustment rounds. At that point the frame or the hinge pattern is the problem, and a pro can measure it.</p>
""",
    "before": "Close the door and check the hinge and strike with the door open. Wear gloves when you handle a broken pane or a rusty hinge. Stop at rot in the frame, a cracked glass pane, or a lock that will not hold.",
    "faqs": [
        ("Why does my door stick in humid weather?", "Wood takes on moisture and swells. Find the high spot, sand it lightly with the grain, and improve the humidity in the room. Check the hinges at the same time, because a dropped door can rub along one edge even after you sand. If the door sticks again every summer, the wood may be taking on water from a gutter, a leak, or a failed weather seal."),
        ("How do I fix a door that will not latch?", "Look at the gap between the latch and the strike plate. Move the strike plate a few millimeters in the direction that lets the latch seat, and file the opening if the latch is binding. If the latch is too short, the problem is the door or the jamb, not the plate. Test the lock with the door open and closed, and do not force the knob or deadbolt."),
        ("Can I fix a stripped hinge screw hole myself?", "Often, yes. Try a longer screw that reaches the framing behind the door. If that does not hold, plug the hole with a hardwood dowel or a matchstick and wood glue, let it cure, and re-drive the screw. For a hollow-core door, add a reinforcement plate or move the hinge instead of relying on the thin panel."),
        ("When should I replace a door instead of repairing it?", "Replace the door when the core is damaged, the frame is rotten, or the door is out of square and cannot be shimmed into place. A surface dent on a solid slab can sometimes be filled and refinished, but a cracked slab or a crushed hollow-core door is usually not worth saving. A frame repair is a separate decision and may need a contractor."),
    ],
    "cta_title": "Make the door swing smooth",
    "cta_text": "Browse more home guides, or use these checks when you are deciding whether a door job is a hinge adjustment or a frame repair.",
    "related": [
        ("How to Repair a Door: Complete Guide", "page82_doors-doors-repair.html"),
        ("Railing Repair: Fix Loose Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
        ("How to Repair a Deck: Boards, Joists, and Loose Rails", "page128_deck-deck-repairs.html"),
        ("How to Repair Siding: Panels, Rot, and Failed Seams", "page108_siding-siding-repairs.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page210_jewelry-jewelry-repairs.html",
    "url": "page210_jewelry-jewelry-repairs.html",
    "title": "Jewelry Repair: Loose Stones, Clasps, Sizing, and Cleaning",
    "desc": "Jewelry repair usually means a loose stone, a worn clasp, tarnish, or a ring that no longer fits. Learn what you can clean at home and what needs a jeweler.",
    "h1": "Jewelry Repair: Check the Setting, the Clasp, and the Fit",
    "crumb": "Jewelry",
    "img": "img-jewelry.jpg",
    "alt": "A gold ring with a center stone and a pair of earrings on a cloth",
    "answer": "Jewelry repair is usually a setting problem, a clasp problem, a sizing problem, or a cleaning and polish problem. A loose stone is the most common call. A worn clasp is second. A ring that no longer fits is third. Tarnish and dirt are maintenance, not repair, but they are the reason people bring a piece in.",
    "body": """
<h2>What jewelry repair covers</h2>
<p>The work covers settings and prongs, clasps and chains, ring sizing, and the cleaning that keeps a piece looking right. A loose stone is the most common call, and a worn clasp is second. Tarnish and dirt are maintenance, not repair, but they are often the reason a piece comes in.</p>
<p>The first question is whether the piece can be repaired without losing value. A plain gold band can often be sized and soldered. A ring with a center stone, a wide setting, or an antique look may need a different approach. A costume piece with glued stones may not be repairable at all. Know what the piece is before you spend money on a repair.</p>

<h2>Know the metal and the stone first</h2>
<p>Gold is sold by karat. Eighteen-karat gold is softer and more yellow than fourteen, and both are alloys, not pure gold. Platinum is denser and more durable in some settings. Sterling silver is sterling silver, and it tarnishes. Gold-plated and vermeil pieces have a thin layer over a base metal, and the layer wears. A costume piece may be brass, pot metal, or a base metal with a finish.</p>
<p>The stone matters as much as the metal. Diamond, sapphire, ruby, and moissanite are hard enough to clean with mild soap and a soft brush. Pearls, opals, emeralds, turquoise, tanzanite, and many treated stones are softer or more porous. They can be damaged by heat, chemicals, or a sudden temperature change. Ultrasonic cleaners can loosen stones or damage fractures. When you do not know the stone, clean it by hand and keep it away from heat and solvents.</p>

<h2>Check the setting and the prongs</h2>
<p>Look at the setting under good light. A loose stone often has a prong that is bent, worn, or shiny where it should be gripping. A bezel setting grips the edge, so a loose stone may show a gap or a chip. A channel setting has stones set side by side, and a missing stone can let a neighbor chip. A pavé setting has many small stones, and one loose stone can be hard to see.</p>
<p>Do not pull on a loose stone and do not try to push it back with a pin. That can bend a prong further or knock the stone out. If the stone is moving, stop wearing the piece. Keep it in a soft pouch away from other jewelry, and take it to a jeweler. A stone that falls out can sometimes be recovered, but the setting still needs work.</p>

<h2>Clean by metal and stone</h2>
<p>For most hard gems and solid gold or platinum, use a few drops of mild dish soap in lukewarm water, a soft baby toothbrush, and a lint-free cloth. Soak briefly, brush gently around the setting, rinse, and dry. Remove rings before cleaning if they have a wide band or a stone that traps dirt. Dry the piece completely before wearing it.</p>
<p>Do not use toothpaste, baking soda, or abrasive cleaners on a finished piece. They can dull a polish and scratch soft stones. Do not use bleach or ammonia on pearls, opals, emeralds, or turquoise. Do not put jewelry in the sink where it can fall out, and do not clean it over a drain you cannot block. If the piece has a glued stone or a foil backing, skip the soak and use a dry cloth.</p>
<p>Ultrasonic and steam cleaners are useful for sturdy diamonds and some sapphires and rubies. They are not safe for every stone, and they can loosen a setting that is already loose. If the piece has a loose stone, clean it by hand or have the setting checked first. A jeweler can run the piece through the machine only after confirming the stone and the setting.</p>

<h2>Fix a loose stone or a bent prong</h2>
<p>A jeweler can usually tighten a prong that is bent but not broken. The work involves checking each prong, straightening it with the right pliers, and testing the stone. If the prong is broken or the setting is worn, the jeweler may re-tip the prong, replace the prong, or reset the stone. A reset is more work and more expensive, and it can change the look of the piece.</p>
<p>Ask what the repair includes before you approve it. A prong tightening should say which prongs were touched and whether the stone was checked for chips. A reset should say whether the original stone is being reused and whether the setting will be re-tipped. A repair quote that only says "stone setting" is not enough.</p>
<p>Some stones are easier to damage than others. A fracture-filled diamond, a treated sapphire, or an emerald with inclusions can be damaged by heat or pressure. Tell the jeweler what you know about the treatment, and ask if the stone has been treated before they work on it. If you do not know, assume the worst and let them test.</p>

<h2>Clasps, chains, and earring backs</h2>
<p>A clasp that does not stay closed is usually worn. A lobster claw with a weak spring, a box clasp with a worn tongue, or a spring ring that has stretched can be replaced. The replacement must match the size and the style. A clasp that is slightly too small will be hard to open; one that is too large may not close securely.</p>
<p>Chain repair depends on how the chain is made. A soldered chain can be reopened at a joint and re-soldered. A crimped chain may need a section replaced. A chain with a skipped link can sometimes be fixed by opening the adjacent jump ring, but the work is fiddly. Use the right pliers, support the chain, and do not twist the links. If the chain is a valuable piece, a jeweler or a jeweler's apprentice can do it without stretching the wire.</p>
<p>Earring backs are a common loss point. A screw back that no longer tightens, a push back that has gone flat, or a hinge that is bent can be replaced with the correct size. Keep the old back as a template. If the earring is valuable, take the old back to the jeweler and match the gauge and the style.</p>

<h2>Resizing a ring</h2>
<p>Ring sizing usually means cutting the band, adding or removing metal, and soldering it back together. A sizing bar lets the jeweler open the ring and measure the finger. Sizing down removes metal; sizing up adds metal. Both change the ring's profile slightly, and a wide band may need more metal than a narrow one.</p>
<p>A ring with a stone in the center needs care. The setting can shift if the ring is opened unevenly, and the jeweler may need to remove the stone or protect it. A ring with an engraving or a distinctive inside design may lose part of it. Ask about the stone and the design before the work starts.</p>
<p>Finger size changes with heat, weight, and time. A ring that fits in winter may be tight in summer. If the ring is tight at the knuckle, size for the knuckle, not just the finger base. A jeweler can add a sizing tag or an inner lip, but those are compromises. If the ring is very valuable or very old, get an appraisal before resizing, because the repair can affect the value.</p>

<h2>What jewelry repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Cleaning and light polishing</td><td>$0-$50, often free with a purchase</td></tr>
<tr><td>Clasp or spring replacement</td><td>$25-$150</td></tr>
<tr><td>Prong tightening</td><td>$25-$75 per piece</td></tr>
<tr><td>Stone reset or replacement</td><td>$50-$300+ depending on stone and setting</td></tr>
<tr><td>Ring sizing</td><td>$50-$150 depending on metal and design</td></tr>
<tr><td>Chain repair or re-solder</td><td>$50-$200+ depending on length and metal</td></tr>
</table>
<p>Prices depend on the metal, the stone, and whether the piece has to be shipped. A simple clasp on a silver chain is a quick job. A reset of a large stone in an antique setting is not. Ask for a written quote that includes the labor, the materials, and any tax, and ask how long the piece will be away.</p>

<h2>When to stop and go to a jeweler</h2>
<p>Go to a jeweler when a stone is loose or falling out, a prong is bent or broken, a clasp is failing, a ring needs sizing, or the piece is antique, handmade, or valuable. Go sooner if the piece is your only one or if you cannot replace it. Do not try to solder, cut, or re-tip a setting yourself. Soldering requires flux, heat, and ventilation, and a mistake can ruin the metal or the stone.</p>
<p>If the piece is broken but the stone is secure, stop wearing it and keep it separate from other jewelry. If the stone is loose, stop wearing it. If the piece is water-damaged or has a battery, stop and ask. A jeweler can tell you what is safe and what will change the value.</p>
""",
    "before": "Stop if a stone is loose or falling out, a prong is bent, a clasp is failing, or the piece is antique or valuable. Do not pull on a stone, solder, cut, or re-tip a setting yourself. Keep the piece dry and take it to a jeweler.",
    "faqs": [
        ("Can I tighten a loose stone myself?", "No. Prongs need proper tools, magnification, and a setting that can be straightened without knocking the stone out. A jeweler can tighten a bent prong or reset the stone. If the stone is loose, stop wearing the piece and keep it in a soft pouch until it is checked."),
        ("How do I clean jewelry at home?", "Use a few drops of mild dish soap in lukewarm water, a soft brush, and a lint-free cloth for most hard gems and solid gold or platinum. Rinse and dry completely. Keep pearls, opals, emeralds, turquoise, and other soft or porous stones away from soaking and harsh cleaners. Do not use toothpaste or abrasive polish."),
        ("Can a ring be resized down?", "Yes. A jeweler cuts the band, removes metal, and soldered it back together. The work depends on the metal, the width of the band, and whether a stone or engraving is involved. A wide band or a ring with a center stone may need more care, and the repair can affect the value or the warranty. Ask for the stone to be protected before the ring is opened."),
        ("How much does jewelry repair cost?", "It depends on the job. Cleaning and light polishing are often free or under $50. A clasp or prong tightening is usually in the $25-$150 range. A stone reset, a chain repair, or a complex setting can run into the hundreds or more. Ask for a written quote that lists the labor, the materials, and the turnaround time."),
    ],
    "cta_title": "Save the piece",
    "cta_text": "Browse more personal-item repair guides, or take loose stones, broken clasps, and a ring that no longer fits to a jeweler.",
    "related": [
        ("How to Repair a Watch: Battery, Strap, and Crystal", "page170_watch-watch-repairs.html"),
        ("How to Repair Eyeglasses: Complete Guide", "page184_optical-optical-repair.html"),
        ("How to Repair Shoes and Boots: Complete Guide", "page144_footwear-footwear-repair.html"),
        ("How to Repair Jewelry: Complete Guide", "page204_jewelry-jewelry-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
    ],
})

PAGES.append({
    "file": "page250_computer-computer-repairs.html",
    "url": "page250_computer-computer-repairs.html",
    "title": "Computer Repair: Diagnose Power, Storage, Heat, and Software",
    "desc": "A computer repair starts with the symptom: no boot, slow performance, noise, or crashes. Check power, storage, heat, and software, and know when to shop.",
    "h1": "Computer Repair: Start With the Symptom, Not the Part",
    "crumb": "Computers",
    "img": "img-computer.jpg",
    "alt": "A desktop computer tower with the side panel open and a cable visible",
    "answer": "Computer repair is diagnosis before parts. The symptoms split into a few groups: no power, no boot, slow or freezing, noise and heat, and crashes or data loss. Each group has a short list of likely causes, and the first job is to narrow the list without replacing parts you do not need.",
    "body": """
<h2>What computer repair covers</h2>
<p>The work covers power and boot problems, slow or frozen performance, noise and heat, crashes, and data recovery. A desktop is easier to open and service than a laptop, and the symptoms usually point to one component or one software layer.</p>
<p>Laptops are the harder case. A laptop has soldered memory on some models, a battery that can be a fire risk, and a chassis that is expensive to reassemble. Know which type you have before you start. If the machine is under warranty, opening it or replacing a part may void coverage. Check the terms first.</p>

<h2>Back up before you open anything</h2>
<p>Back up the files you cannot replace before you change hardware, run a repair tool, or reinstall the operating system. Copy the important folders to an external drive or a cloud account. If the drive is already failing, copying may take a long time or fail. Start with the smallest and most important files, and check that the copies open.</p>
<p>If the computer will not boot, you may need to remove the drive and connect it to another machine to copy the files. Do not do that until you are sure the drive is not dying. If the drive is clicking or making grinding noise, stop and get professional help. Continued power can turn a failing drive into a lost drive.</p>

<h2>No power or no boot</h2>
<p>Start with the power. Check the outlet, the power strip, the cable, and the switch on the back of the power supply. A desktop power supply has a voltage switch on some models. Make sure it matches the outlet. Try a different cable and a different outlet. If the power light is on but the fans do not spin, the problem may be the power supply, the power button, or the motherboard.</p>
<p>If the fans spin but the screen stays black, check the monitor input and the cable. Try a different monitor or a different cable. If the monitor works with another device, the computer is not sending a picture. Then check RAM and the drive. Reseat the memory modules with the power off and the cord unplugged. Try one stick at a time. Reseat the drive if it is easy to reach.</p>
<p>Listen for beeps and watch the lights. A pattern of beeps or a diagnostic light can point to memory, video, or another part. The pattern is different for each board, so check the manual or the manufacturer's page. If the computer boots into the BIOS but not the operating system, the hardware is partly alive and the problem may be the drive, the boot order, or the operating system.</p>

<h2>Slow, freezing, or crashing</h2>
<p>A slow computer is often a storage problem. Check free space on the system drive. A drive that is nearly full can slow down badly. Run a drive health check if the tool supports it. An old hard drive may be failing, and an SSD is usually a large improvement. Replacing a hard drive with an SSD is a common upgrade, but it requires cloning or a clean install, so back up first.</p>
<p>Check startup programs and running tasks. A machine that is slow right after boot may have too many things starting at once. Disable what you do not need, one item at a time, and test. Run a malware scan with a tool you trust. A scan that finds nothing is useful, but it is not proof that the machine is clean.</p>
<p>Heat can slow a computer without showing an error. Listen for a loud fan and feel the exhaust. A laptop with a clogged vent will throttle and may freeze. Blow out the vents with short bursts of compressed air, held at an angle, and keep the fan from spinning freely. If the noise is a grinding or rattling bearing, the fan may need to be replaced. Thermal paste is a repair for a machine that is already apart; it is not a first step for a slow laptop.</p>

<h2>Noise and overheating</h2>
<p>A fan that rattles is often a worn bearing. A drive that clicks or grinds is failing. A power supply that buzzes may be dying. These sounds are worth writing down with when they happen. A noise that appears only under load points to a fan or a power supply. A noise that appears at boot points to a drive or a fan.</p>
<p>Overheating can come from dust, a failed fan, dried thermal paste, or a blocked intake. Clean the vents and the fan area first. If the machine still runs hot, check the temperatures with a monitoring tool. A desktop with a lot of dust may need a full cleaning. A laptop with a blocked vent may need the fan and heatsink cleaned. If you are not comfortable opening the case, a repair shop can do it.</p>

<h2>When the problem is the drive or your data</h2>
<p>If the drive is failing, the order is: stop using it, make a copy if you can, and then decide whether to repair the machine or replace the drive. Do not run a repair tool that writes to the failing drive. Do not reinstall the operating system on it. If the data matters more than the machine, stop and ask about recovery before you do anything else.</p>
<p>Data recovery is not the same as a repair. A shop may image the drive first and work from the image. That is slower and more expensive, but it is safer. If the drive is making noise, do not keep powering it on. A professional recovery lab has clean tools and a different plan.</p>

<h2>What a repair shop does that you should not</h2>
<p>A shop can test the power supply, the memory, the drive, and the board with tools you do not own. It can replace a power supply, a motherboard, or a graphics card. It can recover data from a failing drive. It can also replace a part that was not the problem. Ask for a diagnosis in writing and a price before the work starts. If the shop replaces several parts without explaining why, ask what each part showed.</p>
<p>Some jobs are not worth doing yourself. A power supply holds charge even after it is unplugged. Do not open one. Motherboard repair involves soldering and microcomponents. Liquid damage may need a board-level repair. A laptop battery can be a fire risk if it is swollen. If the case is swollen, the smell is chemical, or the battery is puffing, stop using the machine.</p>

<h2>What computer repair costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Diagnostic fee</td><td>$50-$100, often applied to the repair</td></tr>
<tr><td>SSD upgrade or replacement</td><td>$50-$250 depending on capacity</td></tr>
<tr><td>Memory upgrade</td><td>$30-$100 depending on capacity and type</td></tr>
<tr><td>Cleaning and thermal paste</td><td>$50-$150</td></tr>
<tr><td>Labor, per hour</td><td>$75-$200</td></tr>
<tr><td>Power supply or motherboard replacement</td><td>$200-$600+ depending on the system</td></tr>
<tr><td>Data recovery</td><td>$300-$2,500+ depending on the drive and the failure</td></tr>
</table>
<p>The diagnostic fee is the part people forget. A shop may charge for the diagnosis even if you do the repair elsewhere, so ask before you leave the machine. A repair that costs more than half the price of a comparable new machine is usually a signal to replace. A repair that is a fraction of the price and fixes the real problem is usually worth it.</p>

<h2>Repair or replace</h2>
<p>Compare the repair price with the value of the machine after the repair. An older computer with a new drive, new memory, and a cleaned fan can last several more years. A laptop with a failing screen, a worn battery, and a board problem is often a different decision. If the machine has important software or data that is hard to move, that has value too.</p>
<p>If the repair shop wants to replace the motherboard, ask whether a used or refurbished board is an option and whether the warranty covers the work. If the machine is under a manufacturer's warranty, use that path first. Keep the receipt and the warranty document for the new part.</p>
""",
    "before": "Back up what you can before you open the case or run a repair tool. Unplug the machine and ground yourself before touching parts. Stop if you smell burning, see smoke, or find a swollen battery. Do not open a power supply.",
    "faqs": [
        ("My computer will not turn on. What should I check first?", "Check the outlet, the power strip, the cable, and the switch on the power supply. Try a different cable and outlet. If the fans spin but the screen is black, check the monitor input and cable, then reseat the memory and the drive with the power off. A beep pattern or a diagnostic light can point to the failing part."),
        ("Should I replace the drive or buy a new computer?", "It depends on the age, the value, and the data. An SSD upgrade is often a small fraction of the price of a new machine and can make an older computer feel new. If the repair costs more than half of a comparable new machine, or the laptop has several failing parts, replacement is usually the better spend. Keep the data that matters either way."),
        ("How do I recover files from a failing drive?", "Stop using the drive and do not run repair tools that write to it. Make a copy if the drive still responds, and check that the copies open. If the drive is clicking or grinding, stop powering it on and ask a professional recovery lab. Recovery is different from a repair, and it is safer to image the drive first."),
        ("Can I clean the inside of a desktop myself?", "Yes, with the power off and the cord unplugged. Ground yourself, hold the compressed air at an angle, and keep the fan from spinning freely. Do not touch the contacts on the memory or the components, and do not open the power supply. If you are not comfortable, a repair shop can clean it and replace thermal paste."),
    ],
    "cta_title": "Get the computer running",
    "cta_text": "Browse more tech and home maintenance guides, or back up and check power, storage, heat, and software before you buy a part.",
    "related": [
        ("How to Repair Electronics at Home: Safe Checks and Fixes", "page224_electronics-electronics-repair.html"),
        ("How to Repair a Mobile Device: Complete Guide", "page264_mobile-mobile-repair.html"),
        ("How to Repair a Phone: Complete Guide", "page284_phone-phone-repair.html"),
        ("How to Repair a Computer: Complete Guide", "page244_computer-computer-repair.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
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
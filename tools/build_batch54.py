"""Batch 54: finish the three thinnest pages (page14 paint, page164 watch, page62 windows)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page14-paint.html",
    "url": "page14-paint.html",
    "title": "How to Paint a Room: Prep, Sheen, Coats, and the Real Cost",
    "desc": "Prep, patch, sand, prime, cut in, and roll without lap marks. Room paint estimates, sheen choices, two thin coats, dry times, and the mistakes that show later.",
    "h1": "How to Paint a Room: Prep, Sheen, and Coats That Hold",
    "crumb": "Painting",
    "img": "img-home-improvement.jpg",
    "alt": "Paint cans, a roller, and a tray set out for a room paint job",
    "answer": "A room goes wrong at the prep stage, not on the roller. Clean the walls, patch and sand the spots, prime bare areas, cut in the edges, and roll in thin coats. The sheen you choose and the time you give each coat decide whether the finish looks even a week later.",
    "body": """
<h2>Measure the room before you buy anything</h2>
<p>Start with the walls, then the ceiling, then the trim, because those are three different jobs. A wall is width times height. A 10-foot wall with an 8-foot ceiling is 80 square feet, and a 12-foot wall is 96. Subtract a door about 20 square feet and a window about 15 if they cover most of the wall. Ceiling area is width times length and needs its own paint, usually flat, because wall paint is harder to wipe clean. Trim and doors are a third product with a harder sheen.</p>
<p>One gallon covers roughly 350 to 400 square feet of wall per coat on a smooth surface. A 10 by 12 room with 8-foot walls has about 350 square feet, so one gallon per coat is the starting point, and you will likely want a second can for the ceiling, the trim, and the second wall coat. Buy from the same batch when you can and write the can number on a label taped inside the lid. Two cans opened at the same time mix better than one opened today and another next month.</p>

<h2>Choose the sheen before the color</h2>
<p>Sheen is how much light the paint bounces back. Flat and matte hide wall imperfections and feel soft, but they scuff and clean poorly. Eggshell is a practical default for living rooms and bedrooms. Satin is more durable and works well in kids' rooms, kitchens, and bathrooms. Semi-gloss and gloss belong on trim, doors, and cabinets, where you want a hard, washable film. Dark colors show every flaw and every lap mark, so they need better prep and more careful rolling than a light color does.</p>
<p>Paint a sample board or a patch of wall and look at it in morning light and again at night. A color that reads soft in one light can look sharp in another. Keep the sample next to the wall while you decide, and buy enough paint for the whole job in one order.</p>

<h2>What you need</h2>
<ul>
<li>Screwdriver, putty knife, spackle, sandpaper in two grits, and a sanding block.</li>
<li>Drop cloths, painter's tape, and something to cover the floor and furniture.</li>
<li>Primer, paint, rollers with the right nap, a tray, and a brush for cutting in.</li>
<li>An extension pole, a stir stick, rags, and gloves.</li>
<li>A ladder or step stool that reaches the top of the wall safely.</li>
<li>A damp cloth and a trash bag for the cleanup.</li>
</ul>

<h2>Prep: clean, patch, sand, and prime</h2>
<p>Cleaning is the step people skip. Grease, hand oils, and nicotine keep paint from sticking, and a clean wall is the difference between a finish that lasts and one that peels in a year. Wash with a mild cleaner, rinse, and let the wall dry. Then patch holes and dents with spackle, let it dry fully, and sand it flush. Feather the edges so the patch does not read as a bump under paint.</p>
<p>Bare drywall, patched spots, knots in the wood, and water stains need primer. Primer blocks stains and gives paint a uniform surface to grip. A stain-blocking product is worth the extra cost on water marks and smoke. You do not need primer over every inch of a wall that is already sound, the same color, and in good condition.</p>
<ol>
<li>Remove hardware, outlet covers, and anything that will get in the way.</li>
<li>Clean the walls and let them dry completely.</li>
<li>Fill holes and cracks, let the spackle dry, and sand it flush.</li>
<li>Prime bare patches, knots, and stains.</li>
<li>Sand lightly, dust off, and tape the edges you want to protect.</li>
<li>Cut in the corners and edges with a brush before you roll.</li>
</ol>

<h2>Cut in before you roll</h2>
<p>Cutting in means painting the edges and corners by hand with a brush so the roller never has to reach them. Do it before the roller work and keep a wet edge: cut in a section, then roll that section right away while the brush paint is still wet. If you cut in the whole room and come back an hour later, the dried brush edge shows as a ridge under the rolled paint.</p>
<p>Load the brush about two-thirds, not to the ferrule. Use a steady wrist and a slightly angled tip, and work in a strip about as wide as your hand. Pull the paint toward the corner rather than pushing it into the line. Press the tape down firmly along its edge, and pull it off while the paint is still soft, not after it has fully cured.</p>

<h2>Roll without lap marks</h2>
<p>Use a roller that fits the wall, with a nap that matches the texture. A short nap for smooth walls and a thicker nap for rough or textured surfaces. Load it evenly, roll it out in the tray until it is not dripping, and start about a foot from the corner. Roll in a W or a V pattern to spread the paint, then roll vertically to even it out. Do not go back over paint that is starting to set.</p>
<p>Keep a wet edge by working in sections that meet before the paint dries. If a section starts to cure, stop and let the whole wall recover rather than blending into a dry edge. Two thin coats beat one thick coat every time. A thick coat sags, drips, and dries with a different texture on top.</p>

<h2>Coats, dry time, and the finish</h2>
<p>Most water-based paint recoats in two to four hours, but the label is the authority. Oil-based paint can take 16 to 24 hours, and cold or humid rooms push that longer. Do not rush the second coat to get the room back in use. A second coat applied too early can trap solvent and leave a dull or smeary finish.</p>
<p>Remove the tape while the paint is still slightly soft, pulling back at a low angle. If the paint has fully dried, it can tear along the tape line. Touch up the corners and any thin spots with the leftover paint, and clean brushes and trays with the right cleaner before the paint dries in them.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Paint and primer for a standard room</td><td>$40–150</td></tr>
<tr><td>Ceiling paint</td><td>$25–60</td></tr>
<tr><td>Trim and door paint</td><td>$25–75</td></tr>
<tr><td>Rollers, tray, and extension pole</td><td>$20–50</td></tr>
<tr><td>Brushes and cut-in supplies</td><td>$15–40</td></tr>
<tr><td>Painter's tape and drop cloths</td><td>$20–60</td></tr>
<tr><td>Spackle, sandpaper, and sanding block</td><td>$15–40</td></tr>
<tr><td>Primer for bare spots and stains</td><td>$20–50</td></tr>
<tr><td>Color sample or test patch</td><td>$0–10</td></tr>
<tr><td>Ladder rental or extra step stool</td><td>$0–40</td></tr>
<tr><td>Hired painter, labor per room</td><td>$300–800</td></tr>
<tr><td>Hired painter, room with trim</td><td>$500–1,200</td></tr>
<tr><td>Leftover paint and cleanup supplies</td><td>$10–30</td></tr>
</tbody>
</table>

<h2>Mistakes that show up later</h2>
<ul>
<li>Painting over grease or nicotine without cleaning the wall first.</li>
<li>Skipping primer on bare drywall or a water stain.</li>
<li>Rolling too thick, which sags and drips.</li>
<li>Cutting in after the wall is rolled, which leaves a visible line.</li>
<li>Rushing the second coat before the first is dry.</li>
<li>Pulling the tape after the paint has fully hardened.</li>
<li>Using wall paint on trim, where it wears through.</li>
<li>Buying paint in separate batches without noting the color number.</li>
</ul>

<h2>When to fix something else first</h2>
<p>Water damage, mold, or a cracked ceiling is not a paint problem. Paint over it and the stain comes through or the problem spreads. If the wall is soft, smells musty, or has a bubbling patch, find the source and dry it out first. A ceiling that sags or a wall that springs a leak needs attention before you open a can.</p>
""",
    "faqs": [
        ("How much paint do I need for a 12 by 12 room?", "About one gallon per coat for the walls, plus a separate gallon or half-gallon for the ceiling and trim, depending on height and how porous the surface is."),
        ("Do I need primer over old paint?", "Usually not if the wall is clean, sound, and the same or a similar color. Use it on bare drywall, patches, knots, and stains."),
        ("How long should I wait between coats?", "Follow the label. Most water-based paints need two to four hours, and oil-based paint can need a full day."),
        ("Can I paint over wallpaper?", "Only if it is firmly attached and the paint is made for it. Peeling wallpaper will take the new coat with it, so remove or seal it first."),
    ],
    "before": "Move furniture to the center, cover the floor, and test the ladder on a level surface. Do not paint near an open flame or a running pilot light, and stop if the room smells strongly of solvent with the windows closed.",
    "cta_title": "Get a clean first coat",
    "cta_text": "Prep is the work. If the wall is clean, patched, and primed, the roller job is short and even. Start with one small wall and keep the leftover paint for touch-ups.",
    "related": [
        ("Home Improvement: Plan the Job Before You Buy Anything", "page134_home-improvement-home-improvement.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Home Repair Basics: What to Fix Yourself vs. Call a Pro", "page194_fix-fix-repair.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
    ],
})

PAGES.append({
    "file": "page164_watch-watch-repair.html",
    "url": "page164_watch-watch-repair.html",
    "title": "Watch Repair: Is It a Battery, Strap, or a Watchmaker Job?",
    "desc": "Triage a stopped, slow, or scratched watch by symptom. Battery swaps, strap and spring bars, water damage, and when a movement needs a watchmaker, with costs.",
    "h1": "Watch Repair: Diagnose the Problem Before You Touch It",
    "crumb": "Watch repair",
    "img": "img-wristwatch.jpg",
    "alt": "A wristwatch with its case back open for repair",
    "answer": "Most watch problems are easier to sort once you name the symptom. A stopped quartz watch is usually a dead battery. A strap that snaps at the buckle is a strap or a spring bar. A watch that got wet needs its seals checked, not a new dial. The line between a home fix and a watchmaker usually runs through the movement and the case, not the price tag.",
    "body": """
<h2>Start with the symptom</h2>
<p>Name what the watch is doing before you buy a part. A stopped quartz watch and a stopped automatic watch have different causes, and a strap that broke at the buckle is not a movement problem. The table below matches the symptom to the likely cause, the first check, and whether the job belongs on your wrist or at a watchmaker.</p>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>Check first</th><th>DIY or watchmaker</th></tr></thead>
<tbody>
<tr><td>Quartz watch stopped</td><td>Dead battery or corroded contacts</td><td>Battery age and the cell size</td><td>DIY battery swap</td></tr>
<tr><td>Automatic watch stopped</td><td>Left still, weak mainspring, or a worn movement</td><td>Wind it and see if it runs</td><td>Watchmaker if it stays stopped</td></tr>
<tr><td>Running slow or fast</td><td>Regulation, magnet exposure, or wear</td><td>Whether it was recently serviced</td><td>Watchmaker for regulation</td></tr>
<tr><td>Case got wet</td><td>Failed gasket or a loose caseback</td><td>When and how it got wet</td><td>Watchmaker for drying and seals</td></tr>
<tr><td>Cracked crystal</td><td>Impact or a drop</td><td>Whether the movement is touching it</td><td>DIY on a basic watch, watchmaker on a valuable one</td></tr>
<tr><td>Strap broke at the buckle</td><td>Wear at the connector or a torn strap</td><td>Whether the strap or the buckle gave way</td><td>DIY strap replacement</td></tr>
<tr><td>Spring bar snapped</td><td>The bar that holds the strap to the lug</td><td>The lug and the strap end</td><td>DIY with the right tool</td></tr>
<tr><td>Crown will not turn</td><td>Crown engaged in a setting, or a seized crown</td><td>The position of the crown</td><td>Watchmaker if it is seized</td></tr>
<tr><td>Deep scratches or scuffs</td><td>Wear, not a fault</td><td>Whether it affects function or only looks</td><td>Polishing only, and only with care</td></tr>
<tr><td>Screen or face is cracked</td><td>Impact on a smartwatch or a crystal</td><td>Whether it still reads and touches</td><td>Device repair for a smartwatch</td></tr>
<tr><td>Lock or clasp will not close</td><td>Worn clasp or a bent tongue</td><td>Whether the clasp still aligns</td><td>Watchmaker or a leather shop</td></tr>
<tr><td>Watch was opened before</td><td>Unknown prior work or a bad seal</td><td>Who opened it and what they used</td><td>Watchmaker for a full inspection</td></tr>
<tr><td>Value is high or the watch is sentimental</td><td>Any fault that changes the movement</td><td>The model and the movement</td><td>Watchmaker, and get a diagnosis first</td></tr>
<tr><td>Watch runs but loses minutes a day</td><td>Regulation or a dirty movement</td><td>Whether the loss is steady or sudden</td><td>Watchmaker</td></tr>
</tbody>
</table>

<h2>Tell a quartz watch from a mechanical one</h2>
<p>Quartz watches run on a battery and a tiny circuit, and they are the type most people own. A mechanical watch is wound by hand or by motion and uses a mainspring, gears, and an escapement. Look for a battery compartment, a model number on the caseback, or a screw-down back. A smartwatch adds a screen, a charger, and software, and its repair is closer to a device than a timepiece. The movement type decides whether a battery swap is the whole job or the start of a service.</p>

<h2>What you can do at home</h2>
<ul>
<li>Swap a quartz battery with the correct size and a case tool that fits the back.</li>
<li>Replace a strap or band with a spring bar tool, matching the lug width.</li>
<li>Clean the outside of the case and the bracelet with a soft cloth and the right cleaner.</li>
<li>Check the crown and buttons, and confirm the watch is not in a setting or pairing mode.</li>
<li>Replace a rubber gasket only when you have the exact part and know the case design.</li>
</ul>
<p>Work over a light-colored towel so a dropped screw or gasket does not disappear. Use the right tool and do not force a caseback. A bent caseback is a permanent problem, and a dropped screw inside the case is a repair you did not need to make.</p>

<h2>What needs a watchmaker</h2>
<p>Mechanical service, movement replacement, water damage, a crystal on a valuable watch, and a screw-down case on a piece you care about all belong with a watchmaker. A watchmaker can clean, lubricate, regulate, and replace parts without changing the character of the watch. A general repair shop may swap a module or send the movement out. That can be the right answer or a mistake, depending on the watch, so ask what is actually being replaced.</p>

<h2>Water is the fault that spreads</h2>
<p>Water inside a watch can ruin the movement, the dial, and the hands, and it often does not show up for days. If the case got wet, stop wearing it, do not charge a smartwatch, and skip the rice trick. Have the case opened, the movement dried and cleaned, and the seals checked. A watch that was open or rained on may need a new gasket and a pressure test before it goes back on the wrist.</p>

<h2>What each repair costs</h2>
<table>
<thead><tr><th>Repair</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Quartz battery swap, done at home</td><td>$10–25</td></tr>
<tr><td>Battery swap at a repair shop</td><td>$20–60</td></tr>
<tr><td>Strap or band replacement</td><td>$20–150</td></tr>
<tr><td>Spring bar replacement</td><td>$5–25</td></tr>
<tr><td>Crystal replacement</td><td>$30–200</td></tr>
<tr><td>Movement clean and service</td><td>$150–400</td></tr>
<tr><td>Rebuild or movement replacement</td><td>$400–1,000 and up</td></tr>
<tr><td>Water damage cleaning and reseal</td><td>$100–350</td></tr>
<tr><td>Regulation</td><td>$50–150</td></tr>
<tr><td>Smartwatch battery or screen work</td><td>$80–300</td></tr>
<tr><td>Case gasket and pressure test</td><td>$40–120</td></tr>
<tr><td>Full service on a vintage mechanical</td><td>$300–1,500 and up</td></tr>
</tbody>
</table>

<h2>When a watch is not worth repairing</h2>
<p>If the watch is a common value model, a movement repair can cost more than the watch is worth. If it is sentimental, a repair may still be worth it even at the high end. Ask for a diagnosis and a written estimate before work starts, and ask whether the watchmaker is cleaning the movement, replacing a part, or rebuilding it. Those are different jobs with different prices, and a quote that does not say which one it is not a quote.</p>
""",
    "faqs": [
        ("Why did my quartz watch stop?", "Usually a dead battery, sometimes corroded contacts. Swap the battery with the correct size and check the contacts before assuming the movement is dead."),
        ("Can I change a watch battery myself?", "Often, with the right case tool and a clean surface. Snap-back cases and cemented cases are harder, and a slipped tool can damage the case or the gasket."),
        ("Why is my watch running fast or slow?", "Quartz watches can be slightly off after a battery change, and mechanical watches need regulation. Magnet exposure and worn parts also change rate."),
        ("When should a watch go to a watchmaker?", "For mechanical service, water damage, a movement replacement, or a valuable watch with a screw-down case. A battery and a strap are usually homeowner jobs."),
    ],
    "before": "Work over a light-colored towel, use the correct case tool, and do not force a caseback. If the watch has been in water, the case is cracked, or the movement is unknown, stop and have it checked before you wear or charge it.",
    "cta_title": "Decide the job, not just the part",
    "cta_text": "Match the symptom to the cause before you order a battery, a strap, or a service call. A watch that gets the right first repair is cheaper than one that gets three guesses.",
    "related": [
        ("How to Repair a Watch: Battery, Strap, and Crystal", "page170_watch-watch-repairs.html"),
        ("How to Repair Jewelry: Complete Guide", "page204_jewelry-jewelry-repair.html"),
        ("Optical Repairs: Eyeglasses, Contacts, and Lens Care", "page190_optical-optical-repairs.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
        ("Home Repair Basics: What to Fix Yourself vs. Call a Pro", "page194_fix-fix-repair.html"),
    ],
})

PAGES.append({
    "file": "page62_windows-windows-repair.html",
    "url": "page62_windows-windows-repair.html",
    "title": "Window Repair: What to Fix, What to Seal, When to Replace",
    "desc": "Drafty, sticking, or fogged windows: match the symptom to the fix, weatherstrip, adjust hardware, and decide if a sealed unit or full window is the better call.",
    "h1": "How to Repair Windows: Diagnose It, Fix It, or Replace It",
    "crumb": "Windows",
    "img": "img-window.jpg",
    "alt": "A window and its frame with the sash open for inspection",
    "answer": "A window repair starts with the symptom, not the part. A draft is weatherstripping or a gap. A fogged pane is a failed sealed unit that cannot be resealed from inside. A sticking sash is usually paint, swelling, or track debris. Fix the cheap cause first, and check the exterior drainage before you seal anything from the inside.",
    "body": """
<h2>Start with the symptom</h2>
<p>Name what the window is doing before you buy weatherstrip or glass. A draft, a fog, a crack, a sticking sash, and water on the sill are five different problems, and the fix for one can make another worse. The table below matches the symptom to the likely cause, the first check, and whether a small repair is realistic.</p>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>Check first</th><th>DIY or replacement</th></tr></thead>
<tbody>
<tr><td>Draft around the frame</td><td>Missing or hardened weatherstripping, or a gap at the jamb</td><td>Close the sash and look for light</td><td>DIY weatherstrip</td></tr>
<tr><td>Fog between the panes</td><td>Failed sealed unit</td><td>Whether the moisture is inside the glass</td><td>Sealed unit or window replacement</td></tr>
<tr><td>Cracked or broken glass</td><td>Impact, temperature, or old glass</td><td>Size, type, and whether it is tempered</td><td>DIY on a simple sash, pro for tempered glass</td></tr>
<tr><td>Sash sticks or will not close</td><td>Paint, swollen wood, a bent track, or worn rollers</td><td>Clean the track and test the sash</td><td>DIY adjustment, pro if the frame is twisted</td></tr>
<tr><td>Sash falls out of the frame</td><td>Failed balance or a broken roller</td><td>The bottom of the sash and the track</td><td>Watchmaker-level hardware help, or a pro</td></tr>
<tr><td>Water on the sill or wall</td><td>Failed sill flashing, clogged weep holes, or poor grading</td><td>The exterior path and the sill slope</td><td>Fix drainage first, pro for flashing</td></tr>
<tr><td>Rattling or a loose sash</td><td>Loose fasteners or worn hardware</td><td>Screws, hinges, and the track</td><td>DIY tightening, pro for replacement hardware</td></tr>
<tr><td>Lock will not engage</td><td>Worn lock, a bent tongue, or a sagging sash</td><td>Whether the sash sits square</td><td>Adjust first, replace the lock if worn</td></tr>
<tr><td>Condensation on the room side</td><td>High indoor humidity, not a window fault</td><td>Everyday moisture and ventilation</td><td>Reduce humidity, no window repair</td></tr>
<tr><td>Rot at the frame or sill</td><td>Long-term water intrusion</td><td>Probe the wood and check the sill</td><td>Pro for rot and structural repair</td></tr>
<tr><td>Window is high or hard to reach</td><td>Safety, not a repair difficulty</td><td>Whether you can work safely</td><td>Pro for any high work</td></tr>
<tr><td>Crack in one pane of a double window</td><td>Impact, with the seal still intact</td><td>Whether the seal and the other pane are sound</td><td>Pane replacement, pro for a large sash</td></tr>
<tr><td>Old single pane, high heat loss</td><td>The window design, not a failure</td><td>Age, glazing, and the frame</td><td>Replacement makes more sense</td></tr>
<tr><td>Draft that returns after weatherstripping</td><td>A gap weatherstrip cannot cover, or a frame problem</td><td>Where the air is coming from</td><td>Pro for a frame or structural cause</td></tr>
</tbody>
</table>

<h2>Check the frame and drainage first</h2>
<p>The glass is the easiest part to see and often not the source of a leak. A sill that slopes toward the house holds water against the frame. Clogged weep holes let water sit in the track. A failed head flashing lets wind-driven rain run down behind the frame. Caulking the inside of a leak without fixing the exterior path is a common mistake, and it usually moves the problem into the wall.</p>
<ol>
<li>Check the sill slope and clear the weep holes with a thin tool.</li>
<li>Look at the head flashing and the joint where the frame meets the wall.</li>
<li>Probe the frame and sill for soft wood, and probe from the outside as well as inside.</li>
<li>Check the grading and the ground level against the sill.</li>
<li>Only then seal the gap you can see from inside.</li>
</ol>

<h2>Fix air leaks with the right material</h2>
<p>Weatherstripping is for a sash that moves. Foam tape, a v-strip, or a brush seal compresses when the sash closes and fills the gap between the sash and the frame. Rope caulk or a removable seal is for a gap that stays open for a season. Caulk is for a joint that does not move, such as where the frame meets the wall. Each product goes in a different place, and the wrong one will either tear loose or trap water.</p>
<ul>
<li>Use a removable seal or rope caulk for a gap you may open in the fall.</li>
<li>Use exterior caulk on a fixed joint, and tool it smooth before it cures.</li>
<li>Use weatherstripping on the sash, not the frame, so the sash still closes.</li>
<li>Check the product label for the temperature range and whether it is for interior or exterior use.</li>
<li>Test the seal by closing the sash and looking for light, then running a damp hand around the gap.</li>
</ul>

<h2>Adjust hardware and sashes</h2>
<p>Sticking is often hardware, not wood. Tighten loose screws, adjust the hinge or the balance, clean the track, and use a silicone lubricant on metal contacts. Avoid heavy grease in a track, because it collects grit and turns into a paste. If the sash is out of square, adjust the hardware before you add new weatherstrip, because a new seal will not fix a sash that no longer closes evenly.</p>
<p>Work with the sash supported so it cannot drop, and keep the hardware parts in a cup as you remove them. If a screw spins without grabbing, the hole is stripped. A toothpick and a little adhesive can restore a light hold, but a large stripped hole in a structural member needs a pro.</p>

<h2>Fogged panes and broken glass</h2>
<p>A fogged double-pane window has a failed seal between the panes. The moisture is inside the glass unit, so cleaning the room side does nothing. The options are a sealed unit replacement, a full window replacement, or a temporary interior product that reduces condensation without restoring the seal. A broken pane is a different job: remove the glazing, replace the glass, and put it back with the right compound. Some glass is tempered and must be replaced as a whole pane, and some frames are not designed to take a new pane without new glazing.</p>

<h2>What a window repair costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Weatherstripping and supplies</td><td>$20–75</td></tr>
<tr><td>Caulk and a small gap seal</td><td>$15–60</td></tr>
<tr><td>Hardware adjustment and lubrication</td><td>$0–150</td></tr>
<tr><td>Roller or balance replacement</td><td>$50–250</td></tr>
<tr><td>Sealed unit, small window</td><td>$200–450</td></tr>
<tr><td>Sealed unit, large window</td><td>$450–1,000</td></tr>
<tr><td>Pane replacement in a simple sash</td><td>$150–500</td></tr>
<tr><td>Frame rot repair</td><td>$200–800</td></tr>
<tr><td>Full window replacement, standard size</td><td>$500–1,500</td></tr>
<tr><td>Full window replacement, large or custom</td><td>$1,500–4,000 and up</td></tr>
<tr><td>Exterior flashing repair</td><td>$300–1,000</td></tr>
<tr><td>High window or hard-to-reach access</td><td>Add 50–100%</td></tr>
<tr><td>Temporary draft product for a season</td><td>$10–40</td></tr>
</tbody>
</table>

<h2>When replacement makes more sense</h2>
<p>A sealed unit on an old window can cost a large share of a new window, and the new window will come with a fresh frame, insulation, and a warranty. If the frame is rotted, if several seals have failed, or if the window is single-pane and you are fighting heat loss, replacement often costs less per year of use than repeated repairs. Compare the repair quote with the replacement quote and the number of years you expect to stay in the house. A repair that buys one winter is a different decision from a repair that buys a decade.</p>
""",
    "faqs": [
        ("Why is my window foggy inside?", "The seal between the panes has failed. The moisture is inside the glass unit, so cleaning the room side does not fix it."),
        ("Can I stop a draft with caulk?", "For a small, still gap, yes. Use exterior caulk on a joint that stays still, and weatherstripping on a sash that moves."),
        ("Why is my window sticking?", "Paint, swollen wood, a bent track, or worn rollers. Clean and lubricate the hardware first, and check whether the sash is out of square."),
        ("When should a window be replaced?", "When the frame is rotted, the glass seal fails on an old window, or repairs no longer stop the drafts and the heat loss."),
    ],
    "before": "Clear the area, put a drop cloth down, and keep the sash operable before you start. Do not work on a broken pane without eye and hand protection, and do not seal a leak from the inside until you have checked the exterior path.",
    "cta_title": "Match the symptom to the job",
    "cta_text": "Fix the cheap cause first, check the exterior drainage, and compare repair with replacement before you buy glass or a whole window.",
    "related": [
        ("How to Repair Windows: Seals, Glass, and Moving Parts", "page68_windows-windows-repairs.html"),
        ("How to Repair Siding: Panels, Rot, and Failed Seams", "page108_siding-siding-repairs.html"),
        ("How to Repair a Roof Leak and Clean the Gutters", "page10-roof-gut.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
        ("Home Repair Basics: What to Fix Yourself vs. Call a Pro", "page194_fix-fix-repair.html"),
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
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    print(f"{p['file']}: title={len(t)} desc={len(d)}")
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
    assert "<table>" in h and h.count("<tr>") >= 9, p["file"] + " table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"  ok words={words} rows={h.count('<tr>')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
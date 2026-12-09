"""Batch 59: rebuild three thin template pages with the full article template.

Targets: deck repair, footwear repair, and plumbing cost. Each page is written
from its own notes, not from the old blob.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page122_deck-deck-repair.html",
    "url": "page122_deck-deck-repair.html",
    "title": "How to Repair a Deck: Fix Rot, Boards, and Railings",
    "desc": "Deck repair starts with the cause: loose fasteners, soft wood, or a failed ledger. Fix boards, railings, and stairs, and know when a structural fix needs a pro.",
    "h1": "How to Repair a Deck: Fix Rot, Boards, and Railings",
    "crumb": "Deck Repair",
    "img": "img-wooden-deck.jpg",
    "alt": "A wood deck with a railing and steps, viewed from the yard",
    "answer": "Most deck problems are loose fasteners, soft lumber, or a failed ledger. Repair the boards and railings in the right order, and treat structural or footing problems as a job for someone with the right tools and experience.",
    "body": """
<h2>Start with the cause, not the board</h2>
<p>A deck that rocks or sags usually has more than one loose part. Tighten the visible screws first only if the wood around them is solid. Check the ledger where the deck meets the house, the posts, the footings, and the joists. If the deck moves at the house, the problem is the attachment, not the decking. If it moves at the posts, the footing or the post is the problem. If only one board moves, the board or its fastener is the problem. Diagnosing the location keeps you from replacing three good boards while the ledger flashes through the rot.</p>

<h2>What to check before you buy lumber</h2>
<ul>
<li>Walk the deck with a straightedge and probe suspect wood with an awl or a screwdriver. Soft, crumbly, or punky wood is rotted. Paint and stain hide it, so probe before you trust a coat of finish.</li>
<li>Check the ledger where the deck meets the house. Water should drain away from the house, not behind the board. Missing or failed flashing is a common cause of rot at the top of the house side.</li>
<li>Look at post bases. Concrete sleeves, standoffs, or galvanized post anchors keep wood out of the ground. Wood set in soil or concrete rots from the bottom up.</li>
<li>Look for insect damage, especially in humid months. Termite damage can look soft and may show mud tubes or hollow wood.</li>
<li>Look at the underside. You cannot judge a deck from the top. Use a flashlight and a safe ladder, or hire someone if you cannot see the joists and connections.</li>
<li>Note any permit or HOA limits before you change the footprint or the height.</li>
</ul>

<h2>Loose boards and squeaks</h2>
<p>Most squeaks are fasteners working against the board or the board rubbing a joist. Find the squeak by pressing on the board and walking slowly. Tighten the screws if the heads are proud and the wood is solid. If a screw will not hold, the hole is stripped. Move the screw half an inch, drill a small pilot hole, and use a longer screw that reaches the joist. Do not drive a bigger screw into a stripped hole. It will split the board.</p>
<ul>
<li>Match the board material and thickness. Pressure-treated pine, cedar, and composite are not interchangeable in thickness or fastener pattern.</li>
<li>Pre-drill near ends and edges. Fresh treated lumber can split, especially in dry weather.</li>
<li>Use screws rated for outdoor use. Hot-dip galvanized or stainless steel. Standard coated screws rust and leave stains.</li>
<li>Follow the manufacturer's fastener pattern. Overtightening cups the board and traps water.</li>
<li>Cut the replacement to the same profile. A board that sits proud holds water and wears faster.</li>
</ul>

<h2>Railings, stairs, and guard posts</h2>
<p>Guard rails are a safety system, not a cosmetic detail. A guard that can be pushed or leaned on is a fall hazard. Check the posts by pushing hard in several directions. The post should not move relative to the deck or the stringer. Loose brackets can be replaced with new lag screws and structural washers, but only if the post and the framing behind it are sound. A rotted post, or a post that is not connected to a proper footing, needs replacement.</p>
<ul>
<li>Keep the guard at the height your local code requires, usually 36 inches above the walking surface.</li>
<li>Space balusters so a 4-inch sphere cannot pass through.</li>
<li>Connect stairs and guards to the structure, not just to the deck surface.</li>
<li>Use corrosion-resistant hardware and check it after storms.</li>
<li>Replace a guard or a section that fails a firm push, even if it looks fine from the ground.</li>
</ul>

<h2>Rot, moisture, and the ledger</h2>
<p>Rot is a symptom. Remove the wet material, correct the water path, and replace the damaged wood with pressure-treated lumber rated for ground contact where it touches soil or concrete. If the rot is at the ledger, the flashing and the house side matter as much as the board. A new board over a wet wall will rot again. Check the siding, the drip edge, and the grade. Gutters that dump water next to the deck keep the rim joist wet all summer.</p>
<ul>
<li>Cut back to sound wood and test the cut with a screwdriver.</li>
<li>Seal end grain and any new cut faces before rain returns.</li>
<li>Do not caulk over rot. It traps moisture and hides the problem.</li>
<li>Fix the source first: a gutter, a downspout, a grade slope, or a missing drip edge.</li>
</ul>

<h2>A repair sequence that works</h2>
<ol>
<li>Photograph the deck from four sides and mark the problem areas.</li>
<li>Shade or cover the area if you are working above a window or a neighbor's yard.</li>
<li>Remove the damaged board or railing section and set the old pieces aside for matching.</li>
<li>Cut new lumber to fit, pre-drill, and fasten with corrosion-resistant screws.</li>
<li>Check level and square as you go. A deck that is straight in one direction may be out in the other.</li>
<li>Reinstall flashing or sealant only after the wood is dry and the repair is solid.</li>
<li>Test the rail and stair by applying weight and rocking gently.</li>
<li>Wait for the wood to dry if it was wet, then seal or stain if the manufacturer allows it.</li>
</ol>

<h2>What it costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Replace a deck board</td><td>$15 to $60 per board</td><td>Materials only; labor adds up fast</td></tr>
<tr><td>Replace a railing board or baluster</td><td>$10 to $40 each</td><td>Match the profile and spacing</td></tr>
<tr><td>Repair a loose railing post</td><td>$150 to $600</td><td>Depends on brackets and framing</td></tr>
<tr><td>Replace a deck post</td><td>$300 to $1,200</td><td>New post, footing, and hardware</td></tr>
<tr><td>Repair or replace the ledger</td><td>$800 to $3,000</td><td>Includes flashing and house access</td></tr>
<tr><td>Fix structural joist or beam issues</td><td>$1,000 to $5,000+</td><td>Often a pro job with a permit</td></tr>
<tr><td>Repair stair stringers or steps</td><td>$200 to $1,000</td><td>More complex than a flat deck</td></tr>
<tr><td>Replace a section of decking, about 100 sq ft</td><td>$400 to $1,200</td><td>Material and simple install</td></tr>
<tr><td>Deck rebuild or full replacement</td><td>$4,000 to $12,000+</td><td>Size, material, and access vary</td></tr>
<tr><td>Permit and inspection</td><td>$50 to $400</td><td>Required for structural work in many areas</td></tr>
<tr><td>Pressure washing and stain after repair</td><td>$200 to $600</td><td>Wait for the wood to dry first</td></tr>
<tr><td>Emergency removal of a loose guard</td><td>$150 to $500</td><td>Safety call, not a weekend project</td></tr>
</tbody>
</table>
<p>Those are typical US ranges. A small board repair sits at the low end. A ledger or structural job sits at the high end, and the price depends on what has to come out of the wall or the ground.</p>

<h2>When to call a pro</h2>
<ul>
<li>Soft or spongy joists, or a sag that runs between supports.</li>
<li>Rot at the ledger, the post bases, or anywhere you cannot reach safely.</li>
<li>Railings that move when you push them, or stairs with uneven treads.</li>
<li>Work that requires a permit or an inspection.</li>
<li>Anything above a finished surface you cannot reach without a stable platform.</li>
</ul>

<h2>Prevent the next repair</h2>
<ul>
<li>Inspect twice a year, in spring and fall. Look for soft wood, loose fasteners, and water marks.</li>
<li>Clean gutters and downspouts so water moves away from the deck.</li>
<li>Keep plants and mulch a few inches away from the house and the ledger.</li>
<li>Re-stain or seal every two to three years, or when water stops beading.</li>
<li>Fix small soft spots early while the repair is still cheap.</li>
<li>Keep snow and standing water off the deck.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Humidity and freeze-thaw cycles wear fasteners and wood faster than a dry climate. Pressure-treated lumber needs time to dry before you stain it, so do not seal it the week you install it. Ask a local deck builder about guard height, stair handrails, and egress requirements before you change the layout. A quick inspection after a storm is cheaper than a replacement after a winter of trapped water.</p>
""",
    "faqs": [
        ("Why does my deck rock in one spot?",
         "Check whether the movement is at the board, the post, or the house connection. A loose fastener or a settled board is a small repair. Movement at the ledger or the post base usually means water damage or a footing problem."),
        ("Can I replace one deck board without replacing the whole section?",
         "Usually yes, if you can match the material, thickness, and profile. Check the joist underneath and pre-drill the new board. Composite decks may need a specific board and fastener pattern, so follow the manufacturer's instructions."),
        ("How do I know if a railing post is rotted?",
         "Probe the base and the inside of the post with a screwdriver. Soft, crumbly wood is rotted. Push the post firmly in several directions; movement means the connection or the footing is the problem. Replace it rather than bracing it."),
        ("How often should I seal a wood deck?",
         "Every two to three years is a common range, depending on sun, rain, and the finish you use. Composite decks need less frequent cleaning and generally do not need film-forming sealers. Follow the product label."),
    ],
    "before": "Work in dry weather, wear eye and ear protection, and keep the deck clear. Check for power lines above, and never work on a railing you cannot support or a ladder you cannot steady.",
    "cta_title": "Start with the loose board, not the whole deck",
    "cta_text": "A deck repair that ignores the water path will come back. Fix the cause first, then make the repair solid.",
    "related": [
        ("Repair a Deck Before the Rot Reaches the House", "page128_deck-deck-repairs.html"),
        ("Deck Repair Tips: 10 Mistakes Homeowners Make", "page126_deck-deck-repair-tips.html"),
        ("Deck Checklist: What to Inspect Before You Start", "page130_deck-deck-repair-checklist.html"),
        ("Deck Repair Guide: How to Plan and Fix a Deck", "page134_deck-deck-repair-guide.html"),
        ("How Much Does Deck Repair Cost in 2026?", "page136_deck-deck-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page144_footwear-footwear-repair.html",
    "url": "page144_footwear-footwear-repair.html",
    "title": "How to Repair Shoes and Boots: Soles, Heels, and Seams",
    "desc": "Repair soles, heels, seams, and straps on shoes and boots, or know when a cobbler is the better call. Practical fixes, cost ranges, and care that lasts.",
    "h1": "How to Repair Shoes and Boots: Soles, Heels, and Seams",
    "crumb": "Footwear Repair",
    "img": "img-shoes.jpg",
    "alt": "A pair of worn leather shoes and boots lined up for repair",
    "answer": "Most footwear repairs are soles, heels, seams, or straps. Simple stitching and strap work is a reasonable DIY job. Sole replacement and structural repairs need a cobbler with the right equipment.",
    "body": """
<h2>Start with the construction</h2>
<p>The first question is how the sole is attached. A cemented sole is glued to the upper. A stitch-down or welt construction has stitches or a ridge that holds the sole, which makes a proper resole possible. A glued shoe can sometimes be patched, but a full resole usually needs a cobbler's press and lasting frame. Look at the sole edge. If the sole is separated all the way around, a glue patch is temporary. If the separation is one small spot, a patch may buy you time.</p>
<ul>
<li>Check the upper for cracks at the flex point. Leather that cracks when the shoe bends will keep cracking after a resole.</li>
<li>Check the insole and the midsole. A collapsed or crumbling midsole means the shoe is closer to replacement than repair.</li>
<li>Check the heel. A heel that is worn through the top layer can be capped or replaced. A heel that is broken at the top needs a new block.</li>
<li>Check the stitching. Loose threads at the welt or the toe are easy to fix, but a seam that is opening along its length needs a closer look.</li>
</ul>

<h2>Soles and heels</h2>
<p>Tread wear is the most common reason people hand over a shoe. A cobbler can cut away the worn tread and attach a new sole, or add a tap or a plate to extend the life of a shoe you wear often. Heel tips are inexpensive and replaceable. Replace them before the heel block wears through, because the block is the part that carries the shoe.</p>
<ul>
<li>Use a patch kit for a flat spot on a cement sole. Roughen the area, clean it, and follow the kit's cure time.</li>
<li>Do not try to resole through a welt. The stitches need to be replaced, not glued over.</li>
<li>Match the sole material to the shoe. A rubber sole on a dress shoe changes the look and the feel.</li>
<li>Check the shank. A metal shank that is bent or broken can make a new sole fail.</li>
</ul>

<h2>Seams, straps, and zippers</h2>
<p>A loose stitch is often a small repair. Use matching thread, a needle that fits the material, and a backstitch at both ends. For leather, a stitching awl and waxed thread give a cleaner result than a hand needle alone. If the seam is on a strap, reinforce the area with a small piece of leather or a rivet. A rivet should go through a metal plate on both sides, or it will tear the leather.</p>
<ul>
<li>Replace a zipper slider first. A new slider often fixes a zipper that separates at the bottom.</li>
<li>If the zipper tape is torn, the whole zip has to come out. That is a cobbler job on a good boot.</li>
<li>Reinforce a strap where it meets the buckle. That is where straps usually fail.</li>
<li>Test the repair under light load before you wear the shoe for a full day.</li>
</ul>

<h2>Leather, suede, and mesh care</h2>
<p>Clean before you condition. A leather shoe that is cleaned and conditioned every few weeks ages better than one that is only polished when it looks dirty. Suede needs a brush and a protector, not oil. Mesh and synthetic uppers usually need a mild soap and water, and they should not be soaked. Dry shoes stuffed with paper, away from direct heat. A radiator or a dryer can shrink leather and crack the bond.</p>
<ul>
<li>Use a cleaner made for the material. Harsh chemicals can strip color and finish.</li>
<li>Condition leather sparingly. Too much product softens the leather and darkens it.</li>
<li>Insert shoe trees while the shoes are dry to hold the shape.</li>
<li>Rotate pairs so each shoe has a full day to dry between wears.</li>
</ul>

<h2>What it costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Replace heel tips</td><td>$10 to $30</td><td>Cheapest way to add wear life</td></tr>
<tr><td>Replace a heel block</td><td>$25 to $80</td><td>Includes the tip and hardware</td></tr>
<tr><td>Strap or seam repair</td><td>$15 to $60</td><td>Depends on material and access</td></tr>
<tr><td>Zipper repair or replacement</td><td>$20 to $80</td><td>Slider first, full zip if the tape is torn</td></tr>
<tr><td>Cobbler resole</td><td>$40 to $200+</td><td>Common for sneakers and casual shoes</td></tr>
<tr><td>Full sole replacement</td><td>$75 to $250</td><td>More work on structured shoes</td></tr>
<tr><td>Stitch-down resole</td><td>$150 to $350</td><td>Welted boots and dress shoes</td></tr>
<tr><td>Leather cleaning and conditioning</td><td>$20 to $60</td><td>Often bundled with a repair</td></tr>
<tr><td>Polishing or simple refinish</td><td>$15 to $40</td><td>Cosmetic, not structural</td></tr>
<tr><td>Repair a cemented sneaker</td><td>$25 to $75</td><td>Patch or partial sole only</td></tr>
<tr><td>Replace a buckle or rivet</td><td>$10 to $40</td><td>Hardware, not the whole strap</td></tr>
<tr><td>Cobbler inspection</td><td>$25 to $50</td><td>Often credited toward the repair</td></tr>
</tbody>
</table>
<p>These are typical US ranges. A basic sneaker repair sits at the low end. A welted dress shoe or a specialized boot sits at the high end, and the shop may charge for the setup even if the repair is simple.</p>

<h2>When to use a cobbler</h2>
<ul>
<li>The shoe has a welted or stitch-down construction and needs a proper resole.</li>
<li>The damage is structural, such as a broken shank or a cracked midsole.</li>
<li>The shoe is expensive, sentimental, or hard to replace.</li>
<li>You have already made a repair that failed.</li>
<li>The repair requires a press, a lasting frame, or a specialized sole.</li>
</ul>

<h2>Prevent the next repair</h2>
<ul>
<li>Alternate two or three pairs so each one dries between wears.</li>
<li>Use shoe trees when the shoes are dry and clean.</li>
<li>Clean mud off while it is soft, and let the shoes dry naturally.</li>
<li>Replace heel tips before the block wears through.</li>
<li>Repair a small strap tear before it spreads.</li>
<li>Store shoes in a dry place with airflow, not in a hot car or a damp closet.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Humidity and winter salt can dry out leather and attack stitching. A boot that spends the rainy season wet needs time to dry slowly, and a shoe that goes back on damp will wear faster. A local cobbler can often match a heel or a strap in person, which saves a round trip. Ask whether the quote includes the hardware and the finish, not just the labor.</p>
""",
    "faqs": [
        ("Can I resole a sneaker at home?",
         "A patch or a partial sole can be a temporary fix with a cement and proper prep. A full resole needs a lasting frame, a press, and the right sole material. If the shoe is a daily wear item, a cobbler is usually the better long-term choice."),
        ("How do I know if a shoe is worth repairing?",
         "Compare the repair cost with the cost of a good replacement, and check the structure. If the upper is sound and the sole is the only problem, repair is usually worth it. If the midsole or the shank is failing, replacement is the smarter choice."),
        ("What causes a sole to come off?",
         "Age, moisture, poor surface prep, and repeated flexing are the usual causes. A sole that is separated in one spot can often be patched. A sole that is lifting all around usually needs a proper resole."),
        ("How do I stop leather shoes from cracking?",
         "Clean them, condition them sparingly, and keep them in shape with shoe trees. Avoid drying them on a radiator or in a dryer, and replace heel tips before the block wears through."),
    ],
    "before": "Work on a clean, dry shoe. Test glue and thread on a hidden area first, and keep sharp tools away from the lining and the padding.",
    "cta_title": "Fix the small wear before it becomes structural",
    "cta_text": "A heel tap or a strap stitch can add months of wear. If the sole or the structure is failing, let a cobbler take a look before you make it worse.",
    "related": [
        ("Footwear Repair Tips: 10 Mistakes to Avoid", "page148_footwear-footwear-repair-tips.html"),
        ("How to Repair Shoes and Boots: What a Cobbler Can Fix", "page150_footwear-footwear-repairs.html"),
        ("Shoe Repair Checklist: What to Check Before You Start", "page152_footwear-footwear-repair-checklist.html"),
        ("Footwear Repair Guide: A Project Plan for Soles, Seams, and More", "page156_footwear-footwear-repair-guide.html"),
        ("Footwear Repair Cost: What You Should Expect to Pay", "page158_footwear-footwear-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page116_plumbing-repair-plumbing-repair-cost.html",
    "url": "page116_plumbing-repair-plumbing-repair-cost.html",
    "title": "How Much Does Plumbing Repair Cost in 2026? (Local Ranges)",
    "desc": "Plumbing repair costs in 2026 by job, from faucets and drains to water heaters and repipes, plus what moves a quote and how to compare plumbers in Knoxville.",
    "h1": "How Much Does Plumbing Repair Cost in 2026? (Local Ranges)",
    "crumb": "Plumbing Repair Cost",
    "img": "img-plumbing-repair.jpg",
    "alt": "A plumbing repair under a kitchen sink with a bucket and a wrench",
    "answer": "Plumbing repair ranges from about $150 for a fixture part to $2,000 or more for a repipe. Diagnostics often run $75 to $150 and are credited toward the work. Access, hidden damage, and emergency calls are the big cost drivers.",
    "body": """
<h2>What the range actually covers</h2>
<p>A plumbing quote is not just the price of a part. It includes the visit, the diagnosis, the parts, the labor, and sometimes a permit or a disposal fee. A $20 cartridge can turn into a $300 repair because the plumber has to shut off the water, remove the faucet, and test the new part. A visible fixture repair is not the same job as a wall repair, and the price should reflect the access. Ask what the number includes before you compare two quotes.</p>

<h2>Typical costs by job</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th><th>What usually drives it</th></tr></thead>
<tbody>
<tr><td>Faucet repair or replacement</td><td>$150 to $600</td><td>Cartridge vs full fixture, and access</td></tr>
<tr><td>Drain clog clearing</td><td>$150 to $500</td><td>Plunger, snake, or camera and jetting</td></tr>
<tr><td>Toilet repair</td><td>$150 to $400</td><td>Flapper, fill valve, or a new toilet</td></tr>
<tr><td>Water heater repair</td><td>$200 to $2,500+</td><td>Element, valve, tank, or a full replacement</td></tr>
<tr><td>Water heater replacement</td><td>$1,200 to $2,500</td><td>Fuel type, size, and permit</td></tr>
<tr><td>Leak detection or hidden leak</td><td>$200 to $800</td><td>Equipment, time, and where the leak is</td></tr>
<tr><td>Repipe, partial to full</td><td>$2,000 to $8,000+</td><td>Pipe material, access, and number of fixtures</td></tr>
<tr><td>Main line or sewer repair</td><td>$1,500 to $6,000</td><td>Depth, material, and excavation</td></tr>
<tr><td>Gas line work</td><td>$300 to $1,000+</td><td>Licensed work and code requirements</td></tr>
<tr><td>Fixture install or replacement</td><td>$200 to $800</td><td>Removal, disposal, and old parts</td></tr>
<tr><td>Emergency or after-hours call</td><td>$200 to $500+</td><td>Time of day and the size of the job</td></tr>
<tr><td>Diagnostic visit</td><td>$75 to $150</td><td>Often credited toward the repair</td></tr>
</tbody>
</table>
<p>These are typical US ranges, not quotes. Knoxville is usually near the middle of the national range for a straightforward job. A hidden leak, a wall opening, or a main line job can push a quote past the top of the table.</p>

<h2>What moves the price</h2>
<ul>
<li>Access. Behind a wall, under a slab, or in a ceiling adds demolition and repair.</li>
<li>Material. PEX, copper, and brand-name fixtures cost different amounts, and the finish level matters.</li>
<li>Scope. A part swap is not the same as a full replacement. Permits and code work add cost.</li>
<li>Timing. Nights, weekends, and burst-pipe calls cost more.</li>
<li>Location. Knoxville rates are typically below big-coast metros, but travel and disposal add up.</li>
<li>Age. Old galvanized steel or clay pipe can turn a small repair into a larger one.</li>
</ul>

<h2>Diagnostic fees and credits</h2>
<p>Ask whether the diagnostic is a flat fee, what it covers, and whether the fee is credited toward the repair if you proceed. A good plumber will tell you before they start. If the visit includes a camera inspection, ask what the camera finds and whether the inspection is included in the quote. Get the findings in writing, especially if the problem is behind a wall or under a slab. A quote that says "repair the leak" without naming the part or the access is not a quote you can compare.</p>

<h2>Do it yourself or call a pro</h2>
<p>Reasonable DIY work includes a flapper, an aerator, a supply line, a P-trap, and a slow drain cleared with a plunger or a hand snake. Shut the water off first, and test the shutoff before you disassemble anything. Call a pro for the main line, the sewer, gas, a wall or floor opening, a water heater, or anything you cannot shut off. If a repair has failed once, a second attempt usually costs more than the first one.</p>

<h2>How to avoid overpaying</h2>
<ul>
<li>Get two or three written quotes and compare the scope, not just the total.</li>
<li>Ask whether the diagnostic is credited toward the repair.</li>
<li>Confirm parts versus labor, the warranty, and the payment schedule in writing.</li>
<li>Do not approve demolition before the diagnosis is complete.</li>
<li>Check license and insurance, and ask for a local reference.</li>
<li>Ask what would make the price go up and what they would do if the damage is worse than it looks.</li>
</ul>

<h2>When the cheap fix is not cheap</h2>
<p>A recurring clog can mean a main-line or root problem. A temporary patch on a hidden leak can turn into mold and structural damage. An old system may be cheaper to replace than to keep repairing, especially if the repair approaches the cost of a new unit. A plumber who will not put a guarantee in writing is telling you something. Compare the long-term cost, not just today's number.</p>

<h2>Knoxville notes</h2>
<p>Older homes in Knoxville may have galvanized supply lines or clay sewer line sections that need a different approach than a new build. Ask the plumber to look at the line material before they price a repipe or a sewer repair. Freeze protection matters in the shoulder seasons, and a small leak near a foundation can be worse than it looks. A camera inspection is often the fastest way to find a hidden problem without opening up a wall.</p>
""",
    "faqs": [
        ("Why is plumbing repair so expensive?",
         "Labor, parts, access, and the risk of water damage drive the cost. A small visible fix can become a larger job once the plumber finds what is behind the wall or under the floor."),
        ("What is the cheapest common repair?",
         "An aerator, a flapper, a supply line, and a simple clog are usually the lowest-cost fixes. The cheapest fix is still the one that addresses the cause instead of the symptom."),
        ("Does the diagnostic cost extra?",
         "Often it is a flat fee, and many plumbers credit it toward the repair if you proceed. Ask before the visit so there are no surprises."),
        ("Should I repair or replace?",
         "Repair when the cost is well below replacement and the system is otherwise sound. Replace when the system is old, the repair is recurring, or the number is close to replacement cost."),
    ],
    "before": "Shut off the water and test the shutoff before any work. Keep the old parts, and photograph the connections before you take them apart.",
    "cta_title": "Get two or three written quotes before work starts",
    "cta_text": "Compare the scope, the parts, the warranty, and whether the diagnostic is credited. The cheapest number is not the cheapest job.",
    "related": [
        ("Plumbing Repair: Fix Leaks, Clogs, and Drains at Home", "page16-pipe.html"),
        ("Local Plumbing Repair: How to Hire a Plumber and Plan a Job", "page104_plumbing-repair-plumbing-repair-near-me.html"),
        ("Plumbing Repair Tips: 10 Mistakes Homeowners Make", "page106_plumbing-repair-plumbing-repair-tips.html"),
        ("Plumbing Repair Checklist: What to Inspect Before You Start", "page110_plumbing-repair-plumbing-repair-checklist.html"),
        ("Plumbing Services: What to Expect", "page59_service-plumbing-services.html"),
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
    assert p["body"].count("<tr>") >= 9, p["file"] + " table rows: " + str(p["body"].count("<tr>"))
    print(f"  ok rows={p['body'].count('<tr>')}")

for p in PAGES:
    h = render(p)
    with open(os.path.join(CONTENT, p["file"]), "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
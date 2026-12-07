"""Batch 58: rebuild the three broken template pages in the clothing, fabric-cost,
and plumbing clusters (page76, page98, page16) with the full article template."""
import os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page76_clothing-clothing-repair-guide.html",
    "url": "page76_clothing-clothing-repair-guide.html",
    "title": "Clothing Repair Guide: Fix Buttons, Seams, and Hems at Home",
    "desc": "A practical guide to fixing clothes at home: sew on a button, close a seam, re-hem a pair of pants, and know when a tailor is the better call for the garment.",
    "h1": "Clothing Repair Guide: Fix Buttons, Seams, and Hems at Home",
    "crumb": "Clothing Repair",
    "img": "img-clothing.jpg",
    "alt": "A homeowner repairing a button on a shirt at a kitchen table",
    "answer": "Most clothing repair is not a tailoring problem. It is a materials problem: the wrong thread, the wrong needle, or a seam that was never stabilized before it was loaded with stress. Fix the right part with the right stitch, and the garment keeps working.",
    "body": """
<h2>What counts as a clothing repair</h2>
<p>A button, a seam, a hem, a zipper, a tear in a knit, or a stain that has not set. Those are the jobs worth attempting yourself. Anything that changes the fit of a garment, a full lining replacement, or work on a piece with real sentimental value is worth a quote first. The line is not difficulty. It is whether a mistake stays visible when you are done.</p>

<h2>What you need before you start</h2>
<ul>
<li>A hand needle that matches the fabric weight. A sharp needle for wovens, a ballpoint for knits.</li>
<li>Polyester thread. It is stronger than cotton and handles stretch better. Match the thread weight to the fabric, not always the color.</li>
<li>Fabric scissors or a sharp pair of shears. Seam rippers and kitchen scissors will nick a garment you are trying to save.</li>
<li>A seam ripper. It opens stitches without slicing the fabric beside them.</li>
<li>A thimble, a needle threader, and small scissors for clipping thread.</li>
<li>A sewing machine only if you already know how to thread it and sew a straight line. A machine will not sew a buttonhole by itself.</li>
<li>Fabric glue for temporary fixes only. It stiffens the fabric and fails in the wash.</li>
</ul>

<h2>Buttons: the repair that pays for itself</h2>
<p>A loose button is not a lost cause, and it is usually a short job. Thread a needle with a double strand. Bring the needle up through the fabric where the button sits, then down through the first hole and up through the second. Work four to six passes through the holes.</p>
<p>Before the final pass, wrap the thread around the shank, the gap between the button and the fabric, two or three times. That gap lets the button sit flat on a thick fabric and gives the stitch somewhere to go. Finish with a knot on the underside. Add a small backing button if the fabric is thin or the button is heavy.</p>
<p>If the buttonhole is torn, repair the hole first. A button with no hole is a decoration. Run a small ladder stitch along the tear, then reinforce the base with a few stitches on the underside.</p>

<h2>Seams and tears: stabilize before you stitch</h2>
<p>A split seam fails the same way a loose button falls off: the thread pulled through the fabric. Open the seam, press it flat, and pin the edges back together with the right sides facing. Sew with a backstitch at both ends, a stitch length near 2.5 mm, and a stitch that is slightly longer than the fabric's own.</p>
<p>For a tear in a knit, do not pull the edges together. Knits are built to stretch, and pulling them distorts the shape. Spread the tear with a light steam, pin it flat, and sew a small ladder or whip stitch across the gap, taking small bites of fabric on each side. If the knit is valuable, a darning egg or a small patch underneath gives the repair something to lie against.</p>
<p>For a hole in a woven, a patch is often cleaner than a stitch. Cut the patch slightly larger than the hole, round the corners, and sew it down on the underside with a whip stitch that catches both the patch and the garment. Press it flat. The patch should match the weight of the fabric, or it will feel like a stiff spot.</p>

<h2>Hems: the repair people avoid for no good reason</h2>
<p>A hem that is too long is the most common clothing repair there is. Measure with the garment on, or have someone hold it where you want the hem to fall. Mark the new length, then cut with about 1.5 cm of allowance for a second fold.</p>
<p>For a folded hem, press the fold, press the raw edge under, and stitch close to the fold. A blind stitch hides the thread on the right side. For a no-sew fix, hemming tape works for a single wear, but it fails after washing and can leave a shiny line. If the garment is wool or a heavy cotton, tape is not the tool.</p>
<p>If the waistband is the problem, stop. Taking in a waist means re-sewing the waist seam, and the result depends on how that seam was constructed. That is a tailor job, not a first project.</p>

<h2>Zippers: replace the slider before you replace the zipper</h2>
<p>A zipper that sticks is usually a dirty or misaligned slider, not a broken zipper. Clean the teeth with a toothbrush, work a pencil or a little zipper wax into the slider, and close it slowly. If the slider has slipped off the track, a new slider of the same size can often be fitted with pliers.</p>
<p>If the teeth are missing or the tape is torn, the zipper has to come out. That is a real repair: the garment is opened, the old zipper removed, and the new one sewn or glued in place. Do it if you have done it before. If you have not, a tailor will usually charge less than a replacement jacket.</p>

<h2>Stains: the order matters more than the product</h2>
<p>Blot, do not rub. Rubbing pushes a stain deeper into the fibers and can tear the fabric. Work from the outside of the stain inward so you do not spread it. Test any cleaner on a hidden area first, especially on silk, wool, and anything with a print.</p>
<p>Cold water for blood, dairy, and most protein stains. Warm water and dish soap for grease. White vinegar for mineral deposits and some coffee stains. Rubbing alcohol for ink, tested first. Never put a stained garment in the dryer before the stain is gone. Heat sets it permanently.</p>
<p>If the stain has already been ironed or dried, it may be permanent. That is a fabric problem, not a cleaning problem. Dye or fabric paint can disguise it, but it is no longer a stain removal job.</p>

<h2>What it costs, honestly</h2>
<table>
<thead><tr><th>Repair</th><th>Skill</th><th>Typical cost</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Sew on a button</td><td>Beginner</td><td>$0 to $20</td><td>10 to 20 minutes</td></tr>
<tr><td>Replace a torn buttonhole</td><td>Beginner to intermediate</td><td>$10 to $30</td><td>30 to 45 minutes</td></tr>
<tr><td>Close a split seam</td><td>Beginner</td><td>$0 to $20</td><td>20 to 40 minutes</td></tr>
<tr><td>Re-hem pants or a skirt</td><td>Beginner to intermediate</td><td>$10 to $40</td><td>45 to 90 minutes</td></tr>
<tr><td>Replace a zipper slider</td><td>Intermediate</td><td>$8 to $25 in parts</td><td>30 to 60 minutes</td></tr>
<tr><td>Replace a full zipper</td><td>Intermediate</td><td>$15 to $60</td><td>1 to 2 hours</td></tr>
<tr><td>Patch a hole in knitwear</td><td>Intermediate</td><td>$0 to $25</td><td>45 to 90 minutes</td></tr>
<tr><td>Darn a sweater</td><td>Intermediate</td><td>$0 to $25</td><td>1 to 3 hours</td></tr>
<tr><td>Take in a waist or seam</td><td>Professional</td><td>$25 to $75</td><td>1 to 2 hours</td></tr>
<tr><td>Any professional alteration</td><td>Professional</td><td>$30 to $150</td><td>Varies</td></tr>
</tbody>
</table>
<p>Those are typical US prices for a homeowner or a small tailor shop. Knoxville sits close to the middle of the national range. A local tailor who alters for a living will charge more for a complex job and less for a simple one.</p>

<h2>When to call a tailor instead</h2>
<p>Call a tailor when the repair changes the fit, when the garment has a lining, when the fabric is silk, wool, or something with a structured shoulder, or when the repair would be visible on the right side. A tailor can re-hem with a blind stitch, take in a waist, replace a zipper, and match a pattern. Those are the jobs where a good result is worth the price.</p>
<p>Also call a professional if you have already made a repair that failed. A second attempt on the same seam is harder to fix than the original problem.</p>
""",
    "faqs": [
        ("Can I fix a buttonhole myself?",
         "Yes, with a hand needle and a steady hand. Stitch a ladder across the tear, then reinforce the base so the new button has something to hold. If the tear runs along a seam, stop and let a tailor re-sew it."),
        ("What thread should I use for clothing repair?",
         "Polyester thread is the safe default. It is strong, resists stretching, and holds up to washing. Match the thread weight to the fabric, and use a needle size that lets the eye pass without forcing the fabric."),
        ("How much does it cost to re-hem pants?",
         "A tailor typically charges $15 to $40 for a simple hem, depending on fabric and whether the waist needs work. Doing it yourself costs a needle and thread and an evening."),
        ("Should I repair the garment or replace it?",
         "Repair first if the fabric is sound and the repair costs less than half of a good replacement. Replace if the item is cheap, the fabric is worn through, or the repair would be visible on the right side."),
    ],
    "before": "Work on a clean, flat surface with good light. Pin every repair before you sew it, and test the stitch on a scrap of the same fabric first.",
    "cta_title": "Fix the one thing that is actually broken",
    "cta_text": "Start with the button, seam, or hem that is costing you the most. A good repair is usually cheaper than a replacement and looks better than a patch.",
    "related": [
        ("Clothing Repair: Fix the Button, the Seam, and the Hem", "page160_clothing-clothing-repairs.html"),
        ("Repair Fabric Before a Tear Turns Into a Hole in Knoxville", "page174_fabric-fabric-repair.html"),
        ("Repair Upholstery Before You Replace the Chair in Knoxville", "page114_upholstery-upholstery-repair.html"),
        ("Prepare Clothes for Dry Cleaning and Get Better Results", "page104_dry-cleaning-dry-cleaning.html"),
        ("How to Repair Shoes and Boots: What a Cobbler Can Fix", "page150_footwear-footwear-repairs.html"),
    ],
})

PAGES.append({
    "file": "page98_fabric-fabric-repair-cost.html",
    "url": "page98_fabric-fabric-repair-cost.html",
    "title": "How Much Does Fabric Repair Cost in 2026? (Real Ranges)",
    "desc": "What fabric repair costs in 2026: tears, seams, re-cover work, and curtains, plus the price drivers that move a quote by hundreds of dollars. Local ranges.",
    "h1": "How Much Does Fabric Repair Cost in 2026? (Real Ranges)",
    "crumb": "Fabric Repair",
    "img": "img-fabric.jpg",
    "alt": "A close-up of a fabric tear being prepared for repair",
    "answer": "Fabric repair prices depend on the item, the damage, and whether the work is a stitch, a patch, or a full re-cover. The ranges below are what a homeowner or a small shop should expect in 2026, and the questions that separate a fair quote from a guess.",
    "body": """
<h2>What the phrase covers</h2>
<p>"Fabric repair" gets used for four very different jobs: a stitch in a curtain, a patch on a sofa, a re-cover of a chair, and cleaning or treatment of a whole textile. The first costs about the price of an hour. The last can cost more than a new item. Knowing which one you are buying is most of the cost.</p>

<h2>What moves the price most</h2>
<ul>
<li>The item. A curtain hem is flat and accessible. A tufted sofa seat is not.</li>
<li>The damage. A small tear is a stitch. A seam that has come apart along its line is a re-sew. A hole in a cushion cover may need a new panel.</li>
<li>The fabric. Wool, silk, and broken-in upholstery are harder to sew and harder to match. Cheap cotton is forgiving.</li>
<li>Removal and reinstallation. Re-covering a chair means taking the frame apart. That labor often costs more than the fabric.</li>
<li>Whether the quote includes parts, labor, or both. Bundled numbers are hard to compare.</li>
<li>Timing. A same-week repair usually costs more than a scheduled one.</li>
</ul>

<h2>What it costs by item</h2>
<table>
<thead><tr><th>Job</th><th>What it usually involves</th><th>Typical range</th></tr></thead>
<tbody>
<tr><td>Small tear in fabric</td><td>Straight or ladder stitch, possibly a backing patch</td><td>$20 to $75</td></tr>
<tr><td>Seam or hem repair</td><td>Re-sew along the existing seam line</td><td>$25 to $100</td></tr>
<tr><td>Curtain resew or re-hem</td><td>Measure, cut, and re-stitch the hem</td><td>$50 to $150</td></tr>
<tr><td>Cushion cover replacement</td><td>New cover, same or close fabric</td><td>$60 to $250 per cushion</td></tr>
<tr><td>Chair re-cover</td><td>Remove upholstery, new fabric, refasten</td><td>$80 to $300</td></tr>
<tr><td>Sofa re-cover</td><td>Full or partial re-cover with new fabric</td><td>$400 to $1,500</td></tr>
<tr><td>Mattress cover or pad repair</td><td>Seal, patch, or replace the cover</td><td>$50 to $150</td></tr>
<tr><td>Jacket lining repair</td><td>Replace a torn lining or zip-out panel</td><td>$100 to $300</td></tr>
<tr><td>Tent or outdoor gear patch</td><td>Patch kit or professional seam seal</td><td>$25 to $100</td></tr>
<tr><td>Fabric cleaning or treatment</td><td>Spot clean, full clean, or protective finish</td><td>$75 to $300</td></tr>
<tr><td>Window treatment repair</td><td>Re-hook, re-stitch, or replace a valance</td><td>$40 to $200</td></tr>
</tbody>
</table>
<p>These are typical US ranges, not quotes. A small job on flat fabric sits at the low end. A re-cover on a framed piece sits at the high end.</p>

<h2>Repair or replace: the simple math</h2>
<p>Add the repair cost, the cost of any parts you are buying anyway, and the time it takes you. If that total is more than half of a good replacement, replacement is usually the better answer, especially on a cheap item. If the piece is a favorite, older, or hard to replace, repair first even when the number is higher.</p>
<p>Run the same comparison for a stain. A $200 re-cover is not worth it for a $60 chair. It may be worth it for a $900 sofa you love. The number does not decide. The value does.</p>

<h2>What a fair quote should include</h2>
<ol>
<li>A diagnosis, not just a price. What is wrong, and why.</li>
<li>Parts described and priced separately from labor.</li>
<li>Whether the number is fixed or an estimate that can change.</li>
<li>Disposal of the old material, if it is being replaced.</li>
<li>A warranty or guarantee, in writing, with a term.</li>
<li>A measurement or photos of the actual piece, not a similar one.</li>
</ol>

<h2>How to keep the quote from ballooning</h2>
<p>Send two or three clear photos: the whole item, the damage close up, and the back or underside if the repair will be seen there. Measure the area. If you can, bring the item to the work area instead of paying someone to lift it. Ask for the itemized version before you approve. Then ask what would make the price go up, and what they would do if the damage is worse than it looks.</p>

<h2>When repair is the wrong call</h2>
<p>If the fabric is worn thin, if the repair will show, if the item is a design piece you cannot replace, or if the quote exceeds a fair replacement, stop and compare. A repair that fails in six months is not a bargain, and a shop that will not put a guarantee in writing is telling you something.</p>

<h2>Knoxville notes</h2>
<p>Local upholstery and curtain shops are the right first call for anything with a frame. They can usually measure in person, which matters more than a national price range. For small repairs, a sewing shop or a skilled neighbor is often cheaper and better.</p>
""",
    "faqs": [
        ("Why is upholstery repair more expensive than curtain repair?",
         "Upholstery work involves a frame, foam, and access to the back of the piece. Curtain work is flat and usually done in one position. The labor is different, not just the fabric."),
        ("Can you repair a hole in a sofa without re-covering it?",
         "Sometimes. A small hole in a flat panel can be patched from the underside. If the hole is on a seat cushion or along a seam, a patch may show. Ask for a photo of the finished repair on a similar piece."),
        ("What is the difference between re-covering and re-upholstering?",
         "Re-covering puts new fabric over the existing frame. Re-upholstering takes the piece apart and rebuilds it. Re-covering is cheaper and faster; re-upholstering is for worn frames or a piece you want to keep for good."),
        ("How long does a curtain repair take?",
         "A simple re-hem is often one to three days, including the shop's schedule. A re-cover or a full seam repair depends on whether the fabric has to be ordered."),
    ],
    "before": "Photograph the item and the damage, measure the area, and ask whether the quote includes parts, labor, and disposal. Those three answers usually explain the price.",
    "cta_title": "Get a number you can compare",
    "cta_text": "Ask the same six questions before you approve a quote. The itemized answers tell you more than the total.",
    "related": [
        ("Fabric Repair: A Complete Guide for Knoxville Homeowners", "page96_fabric-fabric-repair-guide.html"),
        ("Fabric Checklist: What to Inspect Before You Start", "page92_fabric-fabric-repair-checklist.html"),
        ("Fabric Tips: 10 Mistakes That Cost Homeowners Money", "page88_fabric-fabric-repair-tips.html"),
        ("Repair Upholstery Before You Replace the Chair in Knoxville", "page114_upholstery-upholstery-repair.html"),
        ("How to Choose a Dry Cleaner and Prepare Clothes for Pickup", "page122_dry-cleaning-dry-cleanings-near-me.html"),
    ],
})

PAGES.append({
    "file": "page16-pipe.html",
    "url": "page16-pipe.html",
    "title": "Plumbing Repair: Fix Leaks, Clogs, and Drains at Home",
    "desc": "Shut off the water, find the leak, and fix the fitting or fixture yourself. Steps for clogs, running toilets, and drips, plus what needs a licensed plumber.",
    "h1": "Plumbing Repair: Fix Leaks, Clogs, and Drains at Home",
    "crumb": "Plumbing Repair",
    "img": "img-plumbing-repair.jpg",
    "alt": "A homeowner checking a plumbing connection under a sink",
    "answer": "Most plumbing repairs are small, visible, and accessible: a fitting, a trap, a cartridge, a flapper. The work is manageable if you shut the water off first and know which problems are out of bounds.",
    "body": """
<h2>What is a reasonable DIY plumbing job</h2>
<p>Replacing a flapper, a supply line, a shower head, a faucet cartridge, or a P-trap is standard homeowner work. Clearing a slow drain with a plunger or a hand snake is too. Anything involving the main line, the sewer, gas, a wall you have to open, or a leaking water heater is a plumber or a specialist.</p>
<p>The other line is code. If the job requires a permit or a change to the supply or drain system, stop. A plumber pulls the permit and carries insurance. You will not.</p>

<h2>Find the shutoff before you turn anything</h2>
<p>Know where your main shutoff is before you have a leak, not during one. It is usually near the water meter, in a basement, crawlspace, or utility area. Turn it clockwise until it stops. Test it by opening a tap; the flow should slow or stop.</p>
<p>Fixture shutoffs are the small valves under sinks and behind toilets. If one is stuck or broken, you need the main. Do not force a corroded valve. A broken valve turns a small repair into a flood.</p>

<h2>Leaks at a fitting</h2>
<p>Dry the area with a paper towel and wrap a dry cloth around the joint. Run the water and look for a fresh drip. Most leaks at a fitting are loose, cracked, or a bad washer.</p>
<ul>
<li>Compression fittings: tighten the nut a quarter turn, no more. If it still leaks, the ferrule or the pipe end may be damaged.</li>
<li>P-trap: unscrew the slip nuts, clean the trap, and reseat the washers. Hand-tight is usually enough.</li>
<li>Supply lines: replace the braided line rather than re-tightening an old one. Match the diameter and length.</li>
<li>Faucet: the cartridge or O-ring is usually the source. Shut off both supply valves, remove the handle, and take the old part to the hardware store.</li>
</ul>

<h2>Clogs: start with the plunger, not the bottle</h2>
<p>A plunger handles most clogs in a sink, tub, or toilet. Use a cup plunger for sinks and tubs, a flange plunger for toilets. Fill the basin with enough water to cover the cup, then pump firmly for 20 to 30 seconds.</p>
<p>If that fails, a hand snake is the next tool. Feed it into the drain, turn the handle as it meets resistance, and pull it back. Do not force it. A snake can scratch an old plastic pipe if you push too hard.</p>
<p>Avoid chemical drain cleaners. They are dangerous on a standing clog, can damage older pipes, and make the next repair harder for a professional. If a drain is still blocked after a plunger and a snake, the clog is likely past the trap. That is a camera job.</p>

<h2>Running toilet</h2>
<p>A running toilet is usually the flapper, the fill valve, or the chain. Turn off the water, flush to empty the tank, and lift the flapper. If it is warped, cracked, or coated with mineral film, replace it. It is a few dollars and fits by size.</p>
<p>If the flapper is fine, check the fill valve. A bad valve can run water continuously or fail to fill the tank. Adjust the float, or replace the valve. If the water level sits above the overflow, the fill valve is not seating.</p>

<h2>Dripping faucet</h2>
<p>Shut off the supply valves under the sink, open the faucet to release pressure, and plug the drain so a small part does not disappear. Remove the handle, the retaining nut, and the cartridge or stem. Take the old part to the store and match it.</p>
<p>Ceramic cartridges are common on single-handle faucets and are usually one piece. Replace the O-rings and the seat if they are pitted. Reassemble and test before you close the cabinet.</p>

<h2>Water heater and gas</h2>
<p>If the water heater is leaking, shut off the power or gas and the cold water supply, then call a professional. A tank leak can flood a floor, and a gas problem is a utility call, not a project.</p>
<p>A pilot that will not stay lit, a noisy heater, or a tank that needs flushing is often maintenance. Follow the manufacturer's instructions. If you smell gas at any point, leave the house and call the gas company.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Job</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Dripping faucet cartridge</td><td>$50 to $150</td><td>Parts are cheap; labor is most of the cost</td></tr>
<tr><td>Running toilet repair</td><td>$40 to $200</td><td>Flapper or fill valve, often under an hour</td></tr>
<tr><td>Clear a slow drain</td><td>$75 to $250</td><td>Plunger or snake; camera if it returns</td></tr>
<tr><td>Clear a blocked main</td><td>$200 to $600</td><td>Jetting or camera, often a separate call</td></tr>
<tr><td>Replace a toilet</td><td>$150 to $400</td><td>Installed, including removal and disposal</td></tr>
<tr><td>Repair a supply line</td><td>$100 to $300</td><td>Braided line, shutoff, and test</td></tr>
<tr><td>Fix a leak under a sink</td><td>$100 to $350</td><td>Trap, fitting, or access to the pipe</td></tr>
<tr><td>Replace a P-trap</td><td>$75 to $250</td><td>Parts and a snug fit, no wall opening</td></tr>
<tr><td>Water heater flush</td><td>$80 to $150</td><td>Maintenance, not a repair</td></tr>
<tr><td>Water heater replacement</td><td>$1,200 to $2,500</td><td>Includes install and permit in many areas</td></tr>
<tr><td>Sewer line repair</td><td>$1,500 to $6,000</td><td>Depends on depth, material, and access</td></tr>
<tr><td>Gas line work</td><td>$300 to $1,000 or more</td><td>Licensed professional only</td></tr>
</tbody>
</table>
<p>Ranges are typical US prices for a homeowner or a local plumber. Knoxville is usually near the middle. A permit, a hidden leak, or a main line job can push a quote past the top of the table.</p>

<h2>When to call a plumber</h2>
<ul>
<li>A main line break or a sewer backup.</li>
<li>Any work that requires opening a wall or a floor.</li>
<li>Gas lines, gas water heaters, or any smell of gas.</li>
<li>A shutoff that will not close.</li>
<li>A repair that has failed once already.</li>
<li>Anything you cannot shut off, or that sits above a finished ceiling.</li>
</ul>

<h2>Prevent the next repair</h2>
<p>Fix drips early. A slow supply leak can waste water and damage a cabinet for months. Insulate exposed pipes in cold areas. Run water through a rarely used faucet now and then. Keep a plunger and a hand snake where you can find them, and know where the main shutoff is before you need it.</p>
""",
    "faqs": [
        ("How do I know if I can fix a leak myself?",
         "If the leak is at a fitting or fixture, you can shut the water off, and it does not involve gas or a wall opening, it is usually a reasonable DIY job. If you cannot shut the water off, stop."),
        ("Why did my drain clog again right after I snaked it?",
         "The snake cleared the trap, but the clog may be farther down the line. A recurring blockage often means a buildup in the main or a root intrusion. A camera inspection is the next step."),
        ("How much does it cost to replace a toilet?",
         "Plan on $150 to $400 installed, including the old toilet removal and disposal. The toilet itself ranges from a basic model to a high-efficiency unit, and that changes the number."),
        ("Should I use chemical drain cleaner?",
         "No, not as a first step. It is hazardous on a standing clog, can damage older pipes, and leaves residue that makes a professional's job harder. A plunger or a hand snake is safer."),
    ],
    "before": "Shut off the water and test it before you disassemble anything. Keep the old parts, and photograph the connections before you take them apart.",
    "cta_title": "Shut off the water, then start with the fixture",
    "cta_text": "Begin with the faucet, toilet, or trap that is actually leaking. A small, clear job done well beats a large one that goes wrong.",
    "related": [
        ("Plumbing Repair: Fix Leaks, Clogs, and Water Damage at Home", "page53_service-plumbing-service.html"),
        ("Local Plumbing Repair: How to Hire a Plumber and Plan a Job", "page104_plumbing-repair-plumbing-repair-near-me.html"),
        ("Plumbing Repair Tips: 10 Mistakes Homeowners Make", "page106_plumbing-repair-plumbing-repair-tips.html"),
        ("Plumbing Repair Checklist: What to Inspect Before You Start", "page110_plumbing-repair-plumbing-repair-checklist.html"),
        ("How Much Does Plumbing Repair Cost in 2026?", "page116_plumbing-repair-plumbing-repair-cost.html"),
    ],
})

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

import os.path as op

srcs = set()
for l in open(op.join(CONTENT, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

for p in PAGES:
    low = p["body"].lower()
    found = [w for w in AI_WORDS if w in low]
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    assert "\u2014" not in p["body"] and "\u2014" not in p["desc"] and "\u2014" not in p["title"], p["file"] + " has em dash"
    t, d = p["title"], p["desc"]
    print(f"{p['file']}: title={len(t)} desc={len(d)} faqs={len(p['faqs'])} related={len(p['related'])}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert len(p["faqs"]) == 4, p["file"] + " faq count"
    assert len(p["related"]) == 5 and len({u for _, u in p["related"]}) == 5, p["file"] + " related count"
    for _, u in p["related"]:
        assert u not in srcs and op.exists(op.join(CONTENT, u)), p["file"] + " bad link " + u
    assert p["file"] not in {u for _, u in p["related"]}, p["file"] + " self-linked"
    assert "\u2014" not in p["answer"], p["file"] + " answer em dash"
    assert p["body"].count("<tr>") >= 9, p["file"] + " table rows: " + str(p["body"].count("<tr>"))
    print(f"  ok rows={p['body'].count('<tr>')}")

for p in PAGES:
    h = render(p)
    with open(op.join(CONTENT, p["file"]), "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")
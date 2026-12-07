"""Batch 24: toilet tips; hearing guide and services; footwear guide and cost."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page246_toilet-toilet-repair-tips.html",
    "url": "page246_toilet-toilet-repair-tips.html",
    "title": "Toilet Repair Tips: Habits That Prevent Water Waste",
    "desc": "Practical toilet tips: stop running water, fix flappers early, keep rim jets clear, skip in-tank tablets, and catch leaks before they show up on the bill.",
    "h1": "Toilet Repair Tips: Habits That Save Water and Avoid Calls",
    "crumb": "Plumbing",
    "img": "img-toilet.jpg",
    "alt": "A toilet in a bathroom",
    "answer": "Most toilet waste is not a dramatic failure. It is a flapper that has stopped sealing, a fill valve that never shuts off, or a leak under the base that you notice months later. The useful tips are the ones that catch those early: watch the tank, keep the rim jets clear, and flush only what a toilet is built for.",
    "body": """
<h2>Start with the tank, because that is where the waste happens</h2>
<p>Lift the lid and look inside. A healthy tank fills, the flapper closes, and the supply stops. If the water level is above the overflow tube, the fill is not shutting off and the tank is constantly refilling. If the flapper sits at an angle or hangs below the seat, it is not sealing. If you see water trickling into the bowl, the flapper is leaking even though nothing is running loudly.</p>
<p>Set the water level to about an inch below the top of the overflow tube. A float that is set too high makes the fill valve work harder and can mask a flapper problem. Adjust the float or the fill valve according to its instructions rather than cranking the adjustment screw.</p>

<h2>Run the dye test once a month, or after any repair</h2>
<p>Put a few drops of food coloring in the tank and wait fifteen to thirty minutes without using the toilet. If color appears in the bowl, water is passing the flapper. That is the fastest way to tell a silent leak from a real problem. Repeat after replacing a flapper or fill valve so you know the repair worked.</p>
<p>For a leak you cannot see, check the water meter. Turn off every fixture and note the meter reading, wait an hour without using water, and check again. A moving meter means water is escaping somewhere. If the meter is digital and does not move, look at the toilet supply line, the base, and the ceiling below.</p>

<h2>Keep the rim jets clear so the flush actually works</h2>
<p>A weak or uneven flush is often mineral buildup in the rim jets, not a clogged trap. Run water into the overflow opening with a small brush or a stiff bottle brush, and soak the area with white vinegar if the manufacturer allows it. Clear jets improve flush pressure without any parts. Do not pour drain cleaner into the bowl to fix a flush problem; it does not clear a rim jet and creates a splash and chemical hazard if you then plunge.</p>

<h2>Skip the in-tank cleaning tablets</h2>
<p>Most in-tank tablets and dyes contain chlorine or bleach that attacks the flapper, seals, and fill valve over time. They can also stain the bowl and leave residue that complicates a repair. If you want scent or freshness, use a cleaner designed for the bowl, applied per the label, rather than a tank tablet that sits against the flapper.</p>

<h2>Flush only what the toilet is designed for</h2>
<p>"Flushable" wipes, paper towels, feminine products, and dental floss do not break down like toilet paper and are a common cause of recurring clogs. Grease and food scraps belong in the trash or drain, not the toilet. Flushing a small amount of toilet paper at a time, rather than a large wad, reduces the chance of a plug in the trapway.</p>

<h2>Use the plunger the right way</h2>
<p>A cup plunger works best on a toilet. Block the overflow opening with a wet cloth so air does not escape, seal the cup over the drain, and use short, firm thrusts rather than hard yanks. If plunging does not clear it, stop. Repeated force can pop a loose wax seal or damage a weak flange, and a clog that needs a professional is better left alone after one reasonable attempt.</p>

<h2>Protect the supply and the shutoff</h2>
<p>Know where the main water shutoff is, and test the toilet's own supply valve occasionally so it turns when you need it. Old valves can seize or start leaking when forced. Tighten compression fittings by hand plus a small quarter turn; overtightening cracks washers and causes slow leaks. Replace a braided supply line that is bulging, corroded, or more than about a decade old, especially if the toilet is being replaced anyway.</p>

<h2>Handle the base and bolts carefully</h2>
<p>If the toilet rocks, the usual fix is a new wax ring, not shims alone. Shims can mask a poor seal and concentrate stress on the flange. If you remove the toilet, replace the wax ring, inspect the flange and floor for rot, and tighten the closet bolts evenly in stages. Do not crank them hard; porcelain and plastic flanges crack, and a cross-threaded bolt is a leak waiting to happen.</p>

<h2>Prepare for cold weather and long absences</h2>
<p>If the home will be unheated, shut off the supply and drain the toilet and nearby pipes before the freeze. For a short absence, close the supply valve and, if the toilet will not be used for weeks, consider shutting it off to limit damage from a failing fill. Do not store cleaners, brushes, or anything heavy in the tank; they can crack the porcelain or interfere with the flapper.</p>

<h2>When a tip is not the fix</h2>
<p>Recurring clogs, water spreading under the base, a soft or spongy floor, a cracked tank or bowl, a shutoff that will not close, or a toilet that rocks and leaks are not habits. They point to the flange, subfloor, or supply plumbing. Stop using the toilet and get it assessed; water damage is far more expensive than the repair.</p>
""",
    "before": "If water is spreading, the floor is soft, the bowl or tank is cracked, or you cannot stop the water, stop using the toilet and call. Tips and cheap parts do not fix a broken flange or a failing shutoff.",
    "faqs": [
        ("How much water can a running toilet waste?", "A silent flapper leak can waste hundreds of gallons a day, and a fill valve that never shuts off can waste far more. The dye test and the water meter make the loss visible."),
        ("Are in-tank cleaning tablets bad for my toilet?", "Many contain chlorine or bleach that degrades flappers, seals, and fill valves, and they can stain the bowl. Use a bowl cleaner instead, and avoid anything that sits against the flapper."),
        ("What should I not flush?", "Wipes, paper towels, feminine products, dental floss, grease, and food scraps. Only human waste and toilet paper are designed to break down in a toilet."),
        ("How do I know if my toilet is leaking under the base?", "Use the dye test and check the floor around the base and the ceiling below. A soft floor, a rocking toilet, or recurring water means the wax ring or subfloor needs attention."),
    ],
    "cta_title": "Fix the small stuff before it grows",
    "cta_text": "Compare toilet repair options, or use these habits to catch a leak before it shows up on your water bill.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Toilet", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair Checklist", "page250_toilet-toilet-repair-checklist.html"),
        ("Toilet Repair Guide", "page254_toilet-toilet-repair-guide.html"),
        ("Toilet Repair Cost", "page256_toilet-toilet-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page136_hearing-hearing-repair-guide.html",
    "url": "page136_hearing-hearing-repair-guide.html",
    "title": "Hearing Aid Repair Guide: From Symptom to Tested Fix",
    "desc": "How hearing aid repair works: what fails, what gets replaced or cleaned, how a shop tests a repaired device before you accept it, and how to ship it safely.",
    "h1": "Hearing Aid Repair Guide: What Happens From Symptom to Tested Device",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid being prepared for repair",
    "answer": "Hearing aid repair is usually one of three jobs: cleaning and performance service, replacement of a worn component, or replacement of the device. The useful part is knowing which one you have, what a shop will actually open, and how to confirm the repaired device works before you accept it.",
    "body": """
<h2>Start by naming the symptom, not the part</h2>
<p>A hearing aid that is quiet, whistling, distorted, or cutting in and out points to different places. One ear only, or a sudden change, can be a medical issue as much as a device issue. Sudden hearing loss, ear pain, drainage, or a sudden change in hearing deserves a medical or audiology evaluation before anyone spends money on a repair.</p>
<ul class="plain">
<li><strong>No sound, or very quiet:</strong> battery or charging, wax or debris at the microphone or receiver, a blocked tube or earmold, or a component fault.</li>
<li><strong>Feedback or whistling:</strong> fit and earmold, volume or program, a damaged receiver, or placement near a speaker.</li>
<li><strong>Distortion or scratchy sound:</strong> low battery, moisture, a dirty receiver, or a failing component.</li>
<li><strong>Intermittent cutouts:</strong> battery contacts, moisture, a loose or cracked tube, or pairing and connection problems.</li>
<li><strong>Only in noise:</strong> often a program, fit, or setting issue rather than a broken part.</li>
</ul>

<h2>Cleaning, programming, and repair are not the same thing</h2>
<p>Cleaning and performance service covers wax removal, moisture control, tubing clearing, and a check of settings. It can fix a lot of "broken" hearing aids. Component repair means opening the device to replace or rebuild a part: receiver or speaker, microphone, tubing, battery door or contacts, or the housing. Remaking an earmold is a separate job that needs an impression. Programming and fitting changes belong with a hearing professional, especially if the device is custom or your hearing has changed.</p>

<h2>What a shop will usually check</h2>
<p>A proper intake starts with the model, serial number, age, how it is worn, and exactly when the problem started. Then comes a diagnostic: battery or charge test, audio check, visual inspection of the microphone and receiver ports, tubing, earmold, and housing, and a moisture indicator if the device has one. The shop should tell you what it found before it quotes work, including whether the fix is a clean, a part replacement, or not worth repairing.</p>

<h2>Common component repairs</h2>
<ul class="plain">
<li><strong>Wax or debris:</strong> cleaning, replacing a wax guard, or clearing the tube and receiver path. Often the whole fix.</li>
<li><strong>Receiver or speaker:</strong> the part that delivers sound to the ear; a common wear item in many devices.</li>
<li><strong>Microphone:</strong> blocked or failed, which can make the device sound thin or one-sided.</li>
<li><strong>Tube or earmold:</strong> cracked, yellowed, or loose; replacement or remaking may be needed.</li>
<li><strong>Housing or battery compartment:</strong> cracks, broken clips, or worn contacts, which need careful work to avoid moisture traps.</li>
<li><strong>Moisture damage:</strong> corrosion may be cleaned, but it is not always reliably repaired; ask what the warranty covers.</li>
</ul>

<h2>Test the device before you accept it</h2>
<p>Ask for an in-device check and a real wear test, not just a visual inspection. Use it in a quiet room and in background noise, check for feedback at normal volume, confirm both ears if you wear a pair, verify programs and any Bluetooth or phone connection, and watch battery drain over a short period. If the device is program-dependent, the fitter should confirm settings with your audiologist rather than guessing. Write down what was tested and what was replaced.</p>

<h2>Shipping and handling if you mail it in</h2>
<p>Clean and dry the device, remove the battery or follow the shop's instructions, and pack it in its original box with padding if you have it. Photograph the device and the packaging before shipping, use tracking and insurance, and declare the value. Confirm the turnaround, whether shipping both ways is included, and whether the repair warranty still applies to a mail-in job. Keep the tracking number and the receipt.</p>

<h2>Warranty, RMA, and what voids a repair</h2>
<p>Keep the purchase receipt, serial number, model, symptom history, and a record of what was replaced. A manufacturer return merchandise authorization may be required for warranty work, and an independent shop may not be authorized for every brand. Ask about the repair warranty in writing, what voids it (water, drops, unauthorized service), and who pays return shipping if the repair fails.</p>

<h2>When repair stops making sense</h2>
<p>Discontinued models with unavailable parts, corrosion that has spread through the housing, or a repair cost close to replacement are common stopping points. A repaired device can perform well when the right component is replaced and the device is tested, but a repair that only addresses the symptom may fail again. Compare the quote with replacement, and keep your audiologist in the loop if the device is custom or your hearing has changed.</p>

<h2>Preventing the next failure</h2>
<p>Remove devices before showering, swimming, or heavy sweating, and dry them routinely with a proper cleaning routine rather than heat. Avoid hair dryers and direct sun. Clean the microphone and receiver openings as directed, replace filters or wax guards on schedule, and handle the housing rather than the tubing. Small habits prevent the moisture and wax problems that cause most repeated repairs.</p>
""",
    "before": "Sudden hearing loss, ear pain, or drainage needs medical care first. If the device is still under warranty, ask about manufacturer service before paying an independent shop, because unauthorized repair can affect coverage.",
    "faqs": [
        ("Can I fix a hearing aid myself?", "You can clean it, replace a battery or wax guard if it is designed for that, and check settings. Opening the housing or replacing a receiver or microphone needs a shop; moisture and tiny parts make DIY repair risky."),
        ("What should I bring to a repair?", "The device and charger, model and serial number, a description of when and how the problem happens, what you have already tried, and any purchase or warranty information."),
        ("Is a repaired hearing aid as good as new?", "It can be, when the right component is replaced and the device is tested for sound, feedback, and battery life. Ask what was replaced and for the repair warranty before you accept it."),
        ("Does moisture ruin hearing aids?", "Moisture can corrode contacts and components over time. Dry them as directed, use a drying case or routine, and avoid heat and steam; persistent moisture is a reason to have the device checked."),
    ],
    "cta_title": "Get a diagnosis first",
    "cta_text": "Compare hearing aid repair options, or use this guide to describe the symptom clearly when you request a quote.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Hearing Aid", "page124_hearing-hearing-repair.html"),
        ("Hearing Aid Tips", "page128_hearing-hearing-repair-tips.html"),
        ("Hearing Aid Checklist", "page132_hearing-hearing-repair-checklist.html"),
        ("Hearing Aid Repair Cost", "page138_hearing-hearing-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page140_hearing-hearing-repair-services.html",
    "url": "page140_hearing-hearing-repair-services.html",
    "title": "Hearing Aid Repair Services: Choosing a Shop or Mail-In",
    "desc": "Compare hearing aid repair options: in-person clinics, independent shops, mail-in service, and manufacturer returns, plus what each covers and what to ask.",
    "h1": "Hearing Aid Repair Services: How to Choose Where to Take It",
    "crumb": "Hearing",
    "img": "img-hearing-aid.jpg",
    "alt": "A hearing aid being prepared for repair",
    "answer": "The right hearing aid repair service depends on the brand, the failure, and how much turnaround you can tolerate. In-person service is best when you need an assessment now or the shop services your model directly; mail-in is often practical for routine work and remote areas. The quote, the parts source, and the warranty matter more than the label on the door.",
    "body": """
<h2>Know the four service routes</h2>
<ul class="plain">
<li><strong>Local hearing clinic or audiologist:</strong> good for fit, programming, and device checks; they may clean the device or send it to a manufacturer or repair partner. Ask whether they handle the repair in-house or refer it out.</li>
<li><strong>Independent repair shop:>often works across brands and can turn devices around quickly, but authorization and parts sourcing vary. Confirm they have experience with your model.</li>
<li><strong>Mail-in service:</strong> convenient for routine repairs and for people who cannot travel; add shipping both ways, tracking, and insurance to the cost and the risk.</li>
<li><strong>Manufacturer return:</strong> the authorized route for warranty work and complex or proprietary repairs, often with the longest turnaround.</li>
</ul>
<p>Not every shop is authorized for every brand. If the device is under warranty, ask before authorizing work elsewhere, because unauthorized repair can affect coverage.</p>

<h2>What a service visit should include</h2>
<p>A good service starts with an intake: model, serial number, how it failed, when it started, what you have tried, and how you use it. Then a diagnostic, a written estimate, and a clear explanation of the options. Work should include the repair itself, any programming or fitting needed, testing, and documentation. Ask whether the diagnostic fee is credited to the repair, whether programming is included, and whether the device is returned tested.</p>

<h2>Choose on the things that go wrong otherwise</h2>
<ul class="plain">
<li><strong>Model experience:</strong> have they worked on your brand and model, and can they source the part?</li>
<li><strong>Parts and turnaround:</strong> where does the part come from, and what is the realistic timeline, including shipping?</li>
<li><strong>Warranty:</strong> written coverage for labor and parts, and what voids it.</li>
<li><strong>Backup plan:</strong> a loaner, a spare device, or a clear plan if the repair takes weeks.</li>
<li><strong>Communication:</strong> will they call with findings and a quote before working, or just start?</li>
</ul>

<h2>Mail-in versus in person</h2>
<p>In person lets someone look at the device immediately, avoids shipping risk, and may let the shop test it before you leave. It can still end in a parts order. Mail-in suits routine work and remote locations, but it adds two shipping legs and more delay. If you mail it, clean and dry it, pack it in the original box with padding, photograph the device and package, use tracked and insured shipping, and confirm the shop's policy if it is lost or damaged.</p>

<h2>How the pricing is structured</h2>
<p>Expect a diagnostic or intake fee, a repair price that may be flat or based on labor and parts, and shipping. Some shops credit the diagnostic fee to the repair; others charge it separately. Ask whether parts are billed at cost or with a markup, whether programming or fitting is included, and what happens if the part is unavailable. A written all-in estimate is more useful than a verbal range, especially for mail-in work.</p>

<h2>Warranty, closeout, and records</h2>
<p>Get the repair warranty in writing, including duration and what it covers. Keep the receipt with the work performed, parts used, serial number, and any RMA or authorization number. If the repair fails, confirm who pays return shipping and what the replacement or redo policy is. For a mail-in job, keep tracking records until the device is back and tested.</p>

<h2>Protect the device while it is away</h2>
<p>Follow the shop's instructions for batteries and charging, clean and dry the device before packing, and use padding that will not press on the microphone or receiver. If you are traveling while it is in the shop, ask about a loaner or a realistic return date before you drop it off. For a pair, confirm whether both devices will be serviced together and whether programming settings will be preserved.</p>
""",
    "before": "Get the findings, the all-in estimate, the turnaround, and the warranty in writing before work starts. If the shop will not commit to a range or a warranty, get a second opinion, especially for a device under warranty.",
    "faqs": [
        ("Should I mail my hearing aid or bring it in?", "If you can reach a shop that services your brand, in person is usually simpler and avoids shipping risk. Mail-in is practical for routine work or remote locations when you use tracked, insured shipping and confirm the turnaround."),
        ("Is a mail-in repair safe?", "With a reputable shop, proper packaging, tracking, and insurance, it can be. Confirm the return policy if the device is lost or damaged, and keep proof of shipment and value."),
        ("What if the repair costs close to a new device?", "Ask for a written quote and compare it with replacement, including any trade-in or warranty. Sometimes repair is still the better choice if the device is newer or custom-fit."),
        ("Will repair affect my warranty?", "It can, especially if the device is under manufacturer warranty and the service is not authorized. Ask the manufacturer or the shop before approving work."),
    ],
    "cta_title": "Compare repair options",
    "cta_text": "Browse more hearing guides, or use these questions when you call for a diagnosis and estimate.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Hearing Aid", "page124_hearing-hearing-repair.html"),
        ("Hearing Aid Repair Guide", "page136_hearing-hearing-repair-guide.html"),
        ("Hearing Aid Tips", "page128_hearing-hearing-repair-tips.html"),
        ("Hearing Aid Repair Cost", "page138_hearing-hearing-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page156_footwear-footwear-repair-guide.html",
    "url": "page156_footwear-footwear-repair-guide.html",
    "title": "Footwear Repair Guide: Fix Soles, Seams, and Heels",
    "desc": "A step-by-step footwear repair guide: choose the right method for glued, stitched, and cemented soles, then clean, glue, stitch, cure, and test the repair.",
    "h1": "Footwear Repair Guide: A Project Plan for Soles, Seams, and Heels",
    "crumb": "Footwear",
    "img": "img-shoes.jpg",
    "alt": "Shoes being prepared for repair",
    "answer": "Most at-home footwear repairs fail for the same reason: the method does not match how the shoe is made. A cemented sole needs a adhesive and clamp plan, a stitched or welt sole needs a different approach, and a heel tap is a separate, easier job. Match the method to the construction before you buy anything.",
    "body": """
<h2>Choose the method by how the shoe is built</h2>
<ul class="plain">
<li><strong>Cemented or glued sole:</strong> common in casual shoes and many sneakers. The sole is bonded to the upper; a like-for-like glue repair is possible when the upper and sole are sound, but it is not the same as a lasting resole.</li>
<li><strong>Stitch-down or welt construction:</strong> the sole is stitched to the upper, often with a shank. These are the shoes a cobbler can resole with lasting. DIY stitching is possible but demanding, and the tools and spacing matter.</li>
<li><strong>Injection-molded or glued sneaker soles:</strong> often designed to be replaced with an adhesive-backed sole. Check whether the new sole is compatible with the upper and whether the original bonding surface is intact.</li>
<li><strong>Heel taps and tips:</strong> a separate, simpler repair that can often be done at home without a full resole.</li>
<li><strong>Straps and seams:</strong> stitching or adhesive depending on the material and the load the seam carries.</li>
</ul>

<h2>Work out whether the shoe is actually worth repairing</h2>
<p>Look at the upper as closely as the sole. A torn upper that is torn through the stitching, a crushed or collapsed shank, a sole that has separated from a stretched upper, or rot in a boot upper can make a resole a false economy. Also check whether the repair will change the fit: resoling a shoe that has stretched or worn unevenly can alter how it sits. If the shoe is inexpensive and the repair approaches replacement cost, the honest answer may be to replace it.</p>

<h2>Gather the right materials before you start</h2>
<ul class="plain">
<li><strong>Contact cement</strong> rated for leather and rubber, applied in a ventilated area, not a household craft glue for structural joints.</li>
<li><strong>An awl or stitching awl,</strong> heavy needles, and waxed thread for stitched work; a stitching saddle helps with even spacing.</li>
<li><strong>A sole rasp or abrasive,</strong> cleaner, and a cloth for prepping both surfaces.</li>
<li><strong>Clamps, weights, or a former</strong> to hold the sole aligned while the adhesive cures.</li>
<li><strong>Heel taps,</strong> a small screwdriver or punch if the tap is screwed rather than glued.</li>
<li><strong>A shoe tree or stuffing</strong> to hold the shape while adhesive cures.</li>
</ul>

<h2>Stitch a strap or seam</h2>
<p>Clean and dry the area, then mark the stitch line so the spacing is even. Punch or stitch through the upper and the strap or seam with a needle and waxed thread, using a saddle stitch where possible so the repair does not loosen from one side. Keep tension even, bury the ends, and trim close. For a load-bearing seam, consider a small reinforcement patch on the inside; a stitch that only pulls the two edges together can reopen under load.</p>

<h2>Glue a sole or heel</h2>
<ol class="steps">
<li>Remove the old adhesive carefully. Scrape or grind without gouging the upper, and clean up residue that will prevent a new bond.</li>
<li>Roughen both the sole and the upper where they will join, clean with a suitable cleaner, and let everything dry completely.</li>
<li>Do a dry fit and mark alignment. The sole must sit straight under the shoe, not twisted.</li>
<li>Apply a thin, even coat of contact cement to both surfaces, then let it flash to the tacky stage described on the label.</li>
<li>Align, press firmly, and clamp or weight the shoe. Wipe away squeeze-out before it cures.</li>
<li>Let it cure fully before walking. The label's cure time is a minimum, and a sole that is walked on too early can shift or peel.</li>
</ol>

<h2>Replace a heel tap</h2>
<p>Remove the old tap and clean the surface. If the new tap is screwed, pilot and drive it straight; if it is glued, roughen the surface, apply the adhesive, press into place, and let it cure. Check the wear pattern and alignment after the first walk, and replace both heels on a pair when one is worn through so the wear stays even.</p>

<h2>What a full resole involves</h2>
<p>A stitch-down or welt resole removes the old sole, opens the upper if needed, stitches or welds a new sole to the upper, and finishes the edge. A cemented resole is more about preparing and bonding. If the shoe needs a lasting, a new shank, or a reshape, that is specialist work. Ask the shop to confirm the construction before they quote, because the method changes the price and the outcome.</p>

<h2>Cure, finish, and test</h2>
<p>Let adhesive and any finish cure fully. Clean the edges, condition leather with a suitable leather conditioner or dubbin, and use a waterproofing product matched to the material; suede and nubuck need different products than smooth leather. Test on carpet first, then take short walks. Check the seam and sole edge for gaps, rubbing, or twisting. If the repair flexes oddly or the shoe rubs, stop and correct it before the failure returns.</p>

<h2>Mistakes that waste the repair</h2>
<ul class="plain">
<li>Too much glue, which squeezes into places it cannot be removed and weakens the joint.</li>
<li>Gluing before the surfaces are clean, dry, and properly prepared.</li>
<li>Stitching through the wrong layer or skipping the shank, which creates a new failure point.</li>
<li>Clamping without support, so the sole bends out of alignment while it cures.</li>
<li>Walking on a sole before the adhesive has fully cured.</li>
<li>Using a household adhesive on a structural joint because it was what was on hand.</li>
</ul>
""",
    "before": "Work in a ventilated area, keep adhesives away from skin and eyes, and follow the adhesive label for cure time. If the shoe needs lasting, a shank, or a reshape, stop and take it to a cobbler; the tools and skill are not worth improvising.",
    "faqs": [
        ("Can I resole sneakers myself?", "Sometimes, if the sole is a compatible replacement and the upper and bonding surface are sound. A lasting resole with a shank is specialist work; a glue-on sole is a different, more limited job."),
        ("What adhesive should I use for a shoe sole?", "A contact cement rated for leather and rubber, applied evenly and given the label's flash time before pressing. Household superglue is not a structural substitute for a sole joint."),
        ("How long before I can wear the repair?", "Follow the adhesive label, and treat the full cure time as a minimum. Some adhesives need longer than the stated handling time before the joint can take weight."),
        ("When is a cobbler cheaper than DIY?", "When the shoe needs lasting, stitching, a shank, or a reshape. A cobbler may cost more up front but avoids a second repair when a home attempt fails."),
    ],
    "cta_title": "Pick the right method",
    "cta_text": "Browse more footwear guides, or compare cobbler, mail-in, and DIY options before you start the repair.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Shoes and Boots", "page144_footwear-footwear-repair.html"),
        ("Footwear Repair Tips", "page148_footwear-footwear-repair-tips.html"),
        ("Footwear Repair Checklist", "page152_footwear-footwear-repair-checklist.html"),
        ("Footwear Repair Services", "page160_footwear-footwear-repair-services.html"),
        ("Footwear Repair Cost", "page158_footwear-footwear-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page158_footwear-footwear-repair-cost.html",
    "url": "page158_footwear-footwear-repair-cost.html",
    "title": "Footwear Repair Cost: Resoles, Heels, and Stitches",
    "desc": "What footwear repair costs: typical ranges for heel tips, resoles, strap and seam stitches, lining, and waterproofing, plus DIY and mail-in trade-offs.",
    "h1": "Footwear Repair Cost: What You Should Expect to Pay",
    "crumb": "Footwear",
    "img": "img-shoes.jpg",
    "alt": "Shoes with a worn sole before repair",
    "answer": "Footwear repair pricing is driven more by construction than by the brand name. A heel tap is inexpensive, a glued resole is mid-range, and a stitched or welt resole by a cobbler is the highest-common job. Mail-in adds shipping both ways, and DIY changes the math by trading money for time, tools, and the risk of a second repair.",
    "body": """
<h2>Typical footwear repair costs</h2>
<p>These are general U.S. ranges for a common repair; local prices, shoe type, and materials move them. Treat the table as a planning range, not a quote.</p>
<table>
<tr><th>Repair</th><th>Typical range</th></tr>
<tr><td>Heel tap or tip replacement</td><td>$10–40 at a cobbler; less for a simple DIY kit</td></tr>
<tr><td>Strap or seam stitch</td><td>$15–60, depending on length and material</td></tr>
<tr><td>Lining replacement</td><td>$20–70</td></tr>
<tr><td>Leather crack or surface repair</td><td>$20–80, plus any refinishing</td></tr>
<tr><td>Glued-on sole or resole (simple)</td><td>$40–120 per shoe at a cobbler</td></tr>
<tr><td>Stitched or welt resole</td><td>$80–200+ per shoe, more for specialty or large sizes</td></tr>
<tr><td>Waterproofing or full refinish</td><td>$30–100, depending on coverage and product</td></tr>
</table>

<h2>What drives the price</h2>
<ul class="plain">
<li><strong>Construction:</strong> cemented, stitch-down, and welt shoes need different methods and skills. A stitch-down resole is more work than bonding a replacement sole.</li>
<li><strong>Materials:</strong> leather, suede, knit, and synthetic uppers take different prep and finishing; exotic materials cost more to repair.</li>
<li><strong>Shoe value and wear:</strong> a well-made boot that can be resoled is a different job from a disposable fashion shoe.</li>
<li><strong>Parts:</strong> heel taps and soles are common; specialized uppers, shanks, or hard-to-find materials add cost and delay.</li>
<li><strong>Where you go:</strong> a local cobbler, a mail-in service, or DIY changes the labor and shipping mix.</li>
<li><strong>One shoe or a pair:</strong> many shops price per shoe, but pair pricing or a minimum charge can apply.</li>
</ul>

<h2>DIY versus a cobbler</h2>
<p>A simple heel tap or a like-for-like glue repair can be a reasonable DIY job with the right adhesive and clamps. A resole on a stitch-down or welt shoe usually requires lasting, stitching, or a press, and a failed attempt can damage the upper and make the cobbler's job harder. Compare the kit cost and your time with the cobbler's price, and be honest about whether you can match the alignment and finish the first time. A repair that fails and gets redone is often more expensive than doing it once correctly.</p>

<h2>Mail-in economics</h2>
<p>Mail-in services can be cheaper for routine work, but add shipping both ways, tracking, insurance, and turnaround time. Compare the all-in total with a local shop, and confirm what happens if the repair fails or the part is unavailable. A cheap repair line that costs more in shipping and a lost week is not a bargain.</p>

<h2>When repair is not worth it</h2>
<p>If the repair approaches the cost of a comparable replacement, if the upper is damaged beyond practical repair, if the shoe is a low-cost fashion item, or if the failure is safety-critical such as a failing heel or sole on a work boot, replacement may be the better choice. Repair still makes sense when the shoe is well made, the repair is under roughly half the replacement cost, or the pair is sentimental or specifically fitted.</p>

<h2>Getting a fair price</h2>
<p>Send clear photos of the damage and the sole edge, describe the shoe and its construction if you know it, and ask for a written estimate. Ask what is included: materials, labor, finishing, cure time, and whether a second visit is needed. Compare two or three quotes on scope, not just the bottom line, and confirm the warranty and turnaround before work starts.</p>
""",
    "before": "Get a written estimate that covers materials, labor, and any shipping, and confirm the warranty before work starts. If the quote is dramatically lower than the others, ask what is excluded.",
    "faqs": [
        ("How much does it cost to resole a pair of shoes?", "Simple glued-on repairs often run about $40–120 per shoe, while stitched or welt resoles can run $80–200+ per shoe. Prices vary by construction, materials, and location."),
        ("Is it worth repairing shoes?", "Usually when the shoe is well made and the repair is under roughly half the cost of a comparable replacement. If the upper is damaged or the repair approaches replacement cost, replacing may be smarter."),
        ("Why does mail-in repair cost more?", "Shipping both ways, tracking, insurance, and turnaround add to the price. Compare the all-in total with a local option rather than the repair line alone."),
        ("Can I repair a shoe with a glued sole at home?", "Sometimes, with a compatible replacement sole and a proper contact cement. It is not the same as a lasting resole, and fit or alignment problems are hard to correct after curing."),
    ],
    "cta_title": "Compare repair options",
    "cta_text": "Browse more footwear guides, or use these ranges when you compare a cobbler, mail-in, and DIY quote.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Shoes and Boots", "page144_footwear-footwear-repair.html"),
        ("Footwear Repair Guide", "page156_footwear-footwear-repair-guide.html"),
        ("Footwear Repair Tips", "page148_footwear-footwear-repair-tips.html"),
        ("Footwear Repair Services", "page160_footwear-footwear-repair-services.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        t, d = p["title"], p["desc"]
        assert 50 <= len(t) <= 60, (p["file"], "title", len(t), t)
        assert 150 <= len(d) <= 160, (p["file"], "desc", len(d), d)
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
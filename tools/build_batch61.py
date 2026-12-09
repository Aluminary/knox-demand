"""Batch 61: rebuild the three remaining thin optics, lighting, and clothing pages.

Targets: eyeglasses (page184), lighting (page62), and clothing (page154).
Each page is written from its own notes with the full article template.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page184_optical-optical-repair.html",
    "url": "page184_optical-optical-repair.html",
    "title": "How to Repair Eyeglasses: Hinges, Nose Pads, and Lenses",
    "desc": "A practical eyeglasses repair guide: adjust loose hinges and tight frames, replace worn nose pads, clean lenses, and know when a cracked lens needs an optician.",
    "h1": "How to Repair Eyeglasses: Hinges, Nose Pads, and Lenses",
    "crumb": "Eyeglass Repair",
    "img": "img-eyeglasses.jpg",
    "alt": "A pair of eyeglasses resting on a clean wooden table",
    "answer": "Most eyewear problems are loose hinges, worn nose pads, a bent frame, or a scratched lens. Adjustments and nose pads are often do-it-yourself; a cracked lens or a bent metal frame needs an optician.",
    "body": """
<h2>What counts as eyeglass repair</h2>
<p>A pair of glasses is a small mechanical device with a prescription lens mounted in a frame. Most failures are in the hinges, the screws, the nose pads, or the temple tips. The lens is the least likely part to fail unless it is scratched through the coating, cracked, or sitting in a worn groove. That distinction matters because it tells you where to start and what not to spend money on.</p>
<p>A frame that pinches, a lens that scratches, and a nose pad that has worn flat are three different problems with three different fixes. Diagnose by symptom before you buy a tool kit. A small screwdriver solves many calls to the optician and saves the cost of a lens you did not need replaced.</p>

<h2>What you need</h2>
<ul>
<li>A small plastic or brass-handled eyeglass screwdriver. The tip must fit the screw head without rounding it.</li>
<li>A clean soft cloth and a bowl of lukewarm water with a drop of mild dish soap.</li>
<li>Cotton swabs for the hinge area and the bridge.</li>
<li>A magnifying glass or a phone camera with zoom, so you can see a bent hinge or a loose screw.</li>
<li>A soft tray or a towel on a table, so a screw does not roll under the fridge.</li>
<li>A small cup to hold screws in the order they come out.</li>
</ul>
<p>Do not use household tools that are too large, and do not use super glue. Glue stiffens a hinge and makes the next adjustment impossible. It can also bond to the lens coating and pull it off.</p>

<h2>Start with the symptom</h2>
<p>Use the table to sort the problem before you change anything.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>Safe first step</th></tr>
<tr><td>Frame pinches your head</td><td>Frame too narrow or bent at the temples</td><td>Check the bend with the lenses facing away; stop if the frame is metal and springy</td></tr>
<tr><td>Frames slide down your nose</td><td>Worn nose pads or loose temple tips</td><td>Check the pad shape and the screws behind the pads</td></tr>
<tr><td>One lens sits higher than the other</td><td>Frame is bent or the lens is loose in its groove</td><td>Look for a gap around the lens; stop if the lens is loose</td></tr>
<tr><td>Screw falls out at the hinge</td><td>Worn screw or a stripped hinge</td><td>Inspect the screw and the hinge with a magnifier</td></tr>
<tr><td>Hinge feels loose or wobbles</td><td>Loose screw or a cracked hinge boss</td><td>Tighten the screw with the correct driver, or replace it</td></tr>
<tr><td>Lens is scratched in one spot</td><td>Cleaning grit, a dry wipe, or a rough surface</td><td>Rinse the lens and clean it with a soft cloth and soapy water</td></tr>
<tr><td>Lens is cracked or chipped</td><td>Impact or a stressed frame</td><td>Stop wearing it and take it to an optician</td></tr>
<tr><td>Nose pads are yellow or rough</td><td>Skin oils and plastic wear</td><td>Replace the pads with the same size and shape</td></tr>
</table>

<h2>Adjust a loose hinge</h2>
<p>The hinge is a small metal pivot with a screw through it. Tighten the screw with a driver that fits the head. If the screw turns but the hinge still moves, the screw may be stripped or the hinge boss may be cracked. A stripped screw can sometimes be gripped with a rubber band or a pair of pliers, but if the metal is cracked, stop.</p>
<p>Turn the screw clockwise to tighten and counterclockwise to loosen. Make small turns only. A hinge that is a quarter turn out of alignment can make the frame sit crooked. If the screw will not tighten, replace it with the same size and type. A longer screw will hit the lens or the frame.</p>

<h2>Adjust a frame that is too tight or too loose</h2>
<p>Plastic frames can be adjusted gently with heat from a hair dryer on a low setting, warm for about 20 to 30 seconds at the hinge or temple. Warm the metal, not the lens. Then bend the frame slightly with flat, even pressure. Heat a metal frame only if the manufacturer allows it, and never bend a frame that has a spring hinge or a laminated lens.</p>
<p>The safe direction is to move the temple tips slightly outward for a tighter fit and slightly inward for a looser one. Make a change, try the glasses on, and stop when the fit is right. A frame that is too tight can crack at the hinge, and a frame that is too loose will slide and twist.</p>

<h2>Replace nose pads</h2>
<p>Nose pads are the small pieces that rest on your nose. They wear, yellow, and lose their shape. Take the old pads and screws to the shop or to the bin, and buy replacements that match the size, shape, and material. Acetate pads are common; silicone pads grip better for some faces.</p>
<p>Remove the screws with the correct driver, pull the old pads, and clean the area. Screw the new pads on finger-tight, then test the fit. If the pads sit too far apart, the frame will pinch. If they sit too close, the glasses will rock.</p>

<h2>Clean lenses without scratching them</h2>
<p>Rinse the lens under lukewarm water to lift grit before you wipe it. Dry grit is the most common cause of a fine scratch. Use a drop of mild dish soap in water, wash both sides with your fingertips, rinse, and blot with a clean, dry, lint-free cloth. Never use paper towels on a coated lens, and never wipe a dry lens with a clothing fabric.</p>
<p>For smudges, a clean microfiber cloth is enough. Skip ammonia-based glass cleaners and vinegar solutions on coated lenses, and do not use toothpaste or baking soda. They look like they would work and they remove the anti-reflective coating along with the smudge.</p>

<h2>Scratches, cracks, and lens replacement</h2>
<p>A deep scratch usually cannot be polished out of a coated lens. A light polish on a plastic lens may reduce the look of a scratch, but it can change the prescription surface and cost more than a new lens. If the scratch is on the coating only, it will keep spreading.</p>
<p>A cracked or chipped lens should be replaced. A crack spreads with temperature changes and every time you blink. An optician can edge the lens to the frame and mount it with the correct prescription. If you only need a new lens and keep the frame, bring the old lenses so the prescription can be checked and ask about a same-day or walk-in option.</p>

<h2>What it costs</h2>
<p>The ranges below are typical for a standard pair of single-vision glasses in the Knoxville area. Designer frames, progressive lenses, and high-index materials move the lens cost up.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Hinge screw tightening</td><td>Free to $20</td></tr>
<tr><td>Screw replacement</td><td>$5 to $25</td></tr>
<tr><td>Nose pad replacement</td><td>$10 to $40 per pair</td></tr>
<tr><td>Temple tip or earpiece repair</td><td>$15 to $60</td></tr>
<tr><td>Frame adjustment visit</td><td>$0 to $50</td></tr>
<tr><td>Simple frame bend or alignment</td><td>$25 to $75</td></tr>
<tr><td>Lens replacement, single vision</td><td>$50 to $150</td></tr>
<tr><td>Lens replacement, progressive</td><td>$150 to $400+</td></tr>
<tr><td>Lens replacement, high-index or coatings</td><td>$200 to $600+</td></tr>
<tr><td>Emergency same-day repair</td><td>$25 to $100</td></tr>
</table>

<h2>When to see an optician</h2>
<ul>
<li>A lens is cracked, chipped, or loose in the frame.</li>
<li>The frame is metal and the hinge or temple is bent.</li>
<li>The screw is stripped or the hinge is cracked.</li>
<li>The prescription changed, or you need a new pair with the same frame.</li>
<li>You are not comfortable adjusting a frame near your eyes.</li>
<li>The glasses are a safety item, such as for work or driving.</li>
</ul>

<h2>Knoxville notes</h2>
<p>Local opticians can often adjust a frame, replace nose pads, and swap a screw in one visit. Ask whether the adjustment is free and whether a repair on a warranty pair affects the warranty. If the glasses are expensive or the prescription is complex, a shop that does eyeglass work on site is a better choice than a general repair shop. Keep the glasses in a hard case when they are not on your face.</p>
""",
    "faqs": [
        ("Can I fix a loose hinge myself?",
         "Yes, if the screw is not stripped and the hinge is not cracked. Tighten it with the correct eyeglass driver. If the screw spins without holding, replace it or take the frame in."),
        ("Why do my glasses keep sliding down?",
         "Usually worn nose pads, loose temple tips, or a frame that is too wide for your face. Replace or adjust the pads first, then check the temple fit."),
        ("Can I polish out a scratch?",
         "Usually not a good idea. Polishing a coated lens can remove the coating and make the scratch worse. A new lens is the reliable fix for a deep scratch."),
        ("When should a lens be replaced?",
         "When it is cracked, chipped, deeply scratched through the coating, or no longer gives clear vision. A lens with a hairline crack should not be used daily."),
    ],
    "before": "Keep a cracked or bent pair out of daily use and away from children. Do not force a bent frame, and do not loosen the screws to test the fit. If the lens is loose or cracked, take the glasses to an optician rather than pressing on them.",
    "cta_title": "Get your glasses adjusted before the hinge gives way",
    "cta_text": "Bring the glasses in for a fit check and a screw or nose pad replacement. Ask about the warranty and whether the adjustment is free.",
    "related": [
        ("Optical Repairs: Adjust the Frame, Clean the Lens, and More", "page190_optical-optical-repairs.html"),
        ("Jewelry Repair: Check the Setting, the Clasp, and the Fit", "page210_jewelry-jewelry-repairs.html"),
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
        ("What a Handyman Will and Won't Take On: A Complete Guide", "page133_handyman-handyman.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page62_lighting-lighting-repair.html",
    "url": "page62_lighting-lighting-repair.html",
    "title": "How to Repair Lighting: Fixtures, Switches, and Bulbs",
    "desc": "A practical lighting repair guide: fix a flickering fixture, replace bulbs or tubes, reset a breaker, and know when a switch or wiring job needs an electrician.",
    "h1": "How to Repair Lighting: Fixtures, Switches, and Bulbs",
    "crumb": "Lighting Repair",
    "img": "img-lighting.png",
    "alt": "A ceiling light fixture with a warm glowing bulb in a living room",
    "answer": "Most lighting problems are a bad bulb, a loose connection, a switch or dimmer, or a failed fixture. Work the safe checks first, replace bulbs and simple parts with the power off, and call an electrician for anything inside the panel or on fixed wiring.",
    "body": """
<h2>What counts as lighting repair</h2>
<p>A lighting problem is usually one of four things: the bulb, the socket or connection, the switch or dimmer, or the fixture itself. The power source is the last thing to assume. Before you buy a replacement fixture, confirm that the breaker is on and that the bulb is the right type.</p>
<p>Safety comes first. Every job that involves wiring should start with the breaker off and a lamp or tester proving the circuit is dead. Replacing a bulb or a tube is a different job from opening a switch plate. Know which one you are doing before you touch anything.</p>

<h2>What you need</h2>
<ul>
<li>The correct bulb or tube, matched by base, wattage, and shape.</li>
<li>A non-contact voltage tester or a plug-in tester if you are checking a circuit.</li>
<li>A screwdriver that fits the fixture or switch screws.</li>
<li>A step stool or ladder that is stable and on a level floor.</li>
<li>A soft cloth and, for glass shades, mild soap and water.</li>
<li>Electrical tape and wire nuts if you are reconnecting a fixture.</li>
</ul>

<h2>Start with the symptom</h2>
<p>Use the table to sort the problem before you buy parts.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>Safe first step</th></tr>
<tr><td>Light flickers or dims</td><td>Bulb, loose connection, or dimmer compatibility</td><td>Try a known-good bulb and check the dimmer settings</td></tr>
<tr><td>No light in one fixture</td><td>Bulb, switch, breaker, or fixture</td><td>Check the bulb, then the breaker and the switch</td></tr>
<tr><td>Half of a multi-bulb fixture is dark</td><td>One bulb or one socket failed</td><td>Replace the dark bulb and test the fixture again</td></tr>
<tr><td>Buzzing or humming light</td><td>Loose connection, dimmer, or failing ballast</td><td>Turn it off and check the bulb or call an electrician</td></tr>
<tr><td>Light is hot or smells burnt</td><td>Overload or a wiring fault</td><td>Turn off the breaker and stop using the fixture</td></tr>
<tr><td>Breaker trips when the light is on</td><td>Short, overload, or a failing device</td><td>Reset once, then call an electrician if it repeats</td></tr>
<tr><td>Switch feels loose or buzzes</td><td>Worn switch or a loose screw</td><td>Turn off the breaker and replace the switch if the wiring is sound</td></tr>
<tr><td>Flickers only when the furnace or fridge runs</td><td>Voltage drop or a loose connection</td><td>Check the bulb and the wiring; call an electrician if it continues</td></tr>
</table>

<h2>Replace a bulb or tube</h2>
<p>Turn off the switch and the breaker. Let a halogen or incandescent bulb cool before you touch it, because a hot bulb can burn your hand or crack the glass. Match the base type and the wattage. A bulb with a higher wattage than the fixture is rated for can overheat the wiring.</p>
<p>For a fluorescent tube, turn off the power and let it cool before you lift it. Tubes are fragile, and some contain mercury. Follow the manufacturer's handling steps and recycle the old tube at a designated drop-off if your area requires it.</p>

<h2>Fix a loose fixture or socket</h2>
<p>If the fixture wiggles or the socket is loose, turn off the breaker at the panel and confirm the power is off. Remove the shade or cover, check the screw that holds the fixture to the box, and look for a loose wire connection. A fixture that is loose on its box can pull the wires apart over time.</p>
<p>Replace a cracked or burned-out socket with the same type and wiring configuration. If the wiring is brittle, the colors are unclear, or the box is loose in the wall, stop and call an electrician. That is not a bulb-level repair.</p>

<h2>Replace a switch or dimmer</h2>
<p>A switch that feels loose, buzzes, or does not turn the light off cleanly should be replaced. Turn off the breaker, test the wires, and take a photo of the wiring before you disconnect anything. Match the new switch to the old one, including the number of wires and the ground.</p>
<p>Dimmer switches only work with dimmable bulbs and with a dimmer rated for the load. A dimmer that is incompatible can flicker, buzz, or overheat. If the fixture is older or the wiring is aluminum, get an electrician involved.</p>

<h2>When to call an electrician</h2>
<ul>
<li>You smell burning, see sparks, or feel a warm plate or switch.</li>
<li>The breaker trips more than once after a reset.</li>
<li>The work is inside the panel or involves new circuits.</li>
<li>The wiring is old cloth insulation, aluminum, or has no ground.</li>
<li>Water is near the fixture or the switch.</li>
<li>You cannot find the breaker or the circuit is shared with another room.</li>
</ul>

<h2>What it costs</h2>
<p>Prices depend on the fixture, the access, and whether the work is a part swap or a wiring repair. The ranges below are typical for a standard fixture in the Knoxville area.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Replacement bulb</td><td>$2 to $25</td></tr>
<tr><td>Fluorescent tube</td><td>$10 to $40</td></tr>
<tr><td>Socket or connector repair</td><td>$10 to $50</td></tr>
<tr><td>Switch or plate replacement</td><td>$5 to $30</td></tr>
<tr><td>Dimmer replacement</td><td>$15 to $80</td></tr>
<tr><td>Replacement fixture, basic</td><td>$20 to $150</td></tr>
<tr><td>Electrician service call</td><td>$100 to $250</td></tr>
<tr><td>Switch or outlet repair, installed</td><td>$100 to $300</td></tr>
<tr><td>Recessed light replacement, installed</td><td>$150 to $600</td></tr>
<tr><td>Panel or breaker work</td><td>$500 to $2,000+</td></tr>
</table>

<h2>Knoxville notes</h2>
<p>Older Knoxville homes may have cloth-insulated wiring or fixtures with no ground. Humidity and summer storms can affect outdoor fixtures and the connections near a garage or patio. Many Tennessee localities require a permit and inspection for panel work or new circuits, so ask your electrician about the permit before the job. Test any outdoor fixture with a weather-rated cover and keep the connections above ground level.</p>
""",
    "faqs": [
        ("Why is my light flickering?",
         "Usually a loose bulb, a loose connection, a dimmer that does not match the bulb, or a failing fixture. Try a known-good bulb first, then check the connection with the power off."),
        ("Can I replace a light fixture myself?",
         "Yes, with the breaker off and the right tools, if the wiring is sound and the box is secure. If you are unsure or the wiring is old, call an electrician."),
        ("Why is one outlet or light out?",
         "Check the breaker and the switch first. A loose connection or a failed device may be the cause, and a tripped breaker that will not stay reset is an electrician job."),
        ("When should an electrician be called?",
         "For burning smells, sparks, heat, repeated breaker trips, panel work, aluminum wiring, or any job you cannot do safely with the power off."),
    ],
    "before": "Turn off the breaker before you touch a fixture, switch, or wire, and confirm the power is off with a tester. Never work on a live circuit, and keep water away from any electrical work.",
    "cta_title": "Get a lighting quote before you replace the fixture",
    "cta_text": "Ask what is included, whether the breaker and wiring were checked, and how long the job takes. A fixture swap is different from a wiring repair.",
    "related": [
        ("Lighting Repair: Start With Power, Then the Fixture", "page68_lighting-lighting-repairs.html"),
        ("How to Plan a Home Improvement Project: A Complete Guide", "page134_home-improvement-home-improvement.html"),
        ("What a Handyman Will and Won't Take On: A Complete Guide", "page133_handyman-handyman.html"),
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
        ("Home Maintenance: What to Check Each Month, Season, and Year", "page113_maintenance-maintenance.html"),
    ],
})

PAGES.append({
    "file": "page154_clothing-clothing-repair.html",
    "url": "page154_clothing-clothing-repair.html",
    "title": "How to Repair Clothing: Zippers, Seams, and Buttons",
    "desc": "A practical clothing repair guide: fix a broken zipper, reattach a button, restitch a seam, and stop a hem from pulling apart before the garment needs a tailor.",
    "h1": "How to Repair Clothing: Zippers, Seams, and Buttons",
    "crumb": "Clothing Repair",
    "img": "img-clothing.jpg",
    "alt": "A neatly folded shirt and a pair of trousers next to a sewing kit",
    "answer": "Most clothing issues are seams, zippers, buttons, and hems. Simple stitches and button fixes are do-it-yourself; zipper replacement and tailored work need a shop, especially on lined or structured garments.",
    "body": """
<h2>What counts as clothing repair</h2>
<p>Clothing repair covers seams, zippers, buttons, hems, and small tears. Most of it is basic hand or machine sewing. The limits are fabric, structure, and the value of the item. A cotton T-shirt and a wool suit are different jobs, and a dry-clean-only garment may not belong in your kitchen.</p>
<p>The first question is whether the repair is reversible. A button can come off and go back on. A zipper that has been cut out is a different job, and a seam that was opened to change a lining is not a quick stitch. Decide what you are fixing before you start cutting.</p>

<h2>What you need</h2>
<ul>
<li>A hand-sewing needle and a machine needle in the right size for the fabric.</li>
<li>Thread that matches the fabric, plus a spare color for dark and light pieces.</li>
<li>Fabric scissors, not household scissors, so you do not dull them.</li>
<li>A seam ripper, pins, a thimble, and a tape measure.</li>
<li>A zipper slider or a zipper of the same length, if the zipper is the problem.</li>
<li>Iron-on hem tape or a small button for quick fixes.</li>
</ul>

<h2>Start with the problem</h2>
<p>Use the table to sort the repair before you buy a zipper or a new button.</p>
<table>
<tr><th>Symptom</th><th>Likely cause</th><th>Safe first step</th></tr>
<tr><td>Zipper skips or jumps</td><td>Worn slider or bent teeth</td><td>Test the slider and check for fabric caught in the teeth</td></tr>
<tr><td>Zipper pulls apart on one side</td><td>Missing or bent teeth, or a loose slider</td><td>Inspect the teeth; replace the slider or the zipper</td></tr>
<tr><td>Button has fallen off</td><td>Worn thread or a loose shank</td><td>Sew it back on with matching thread and a backing button</td></tr>
<tr><td>Seam has opened</td><td>Missed stitch, strain, or weak thread</td><td>Restitch the seam and backstitch both ends</td></tr>
<tr><td>Hem is hanging or twisted</td><td>Lifted stitch line or a stretched hem</td><td>Re-stitch along the existing line</td></tr>
<tr><td>Tear in a knit sweater</td><td>Snag or a pulled thread</td><td>Weave the loose thread to the back before it runs</td></tr>
<tr><td>Tear in a woven shirt</td><td>Small rip or a seam failure</td><td>Patch from the inside or restitch along the edge</td></tr>
</table>

<h2>Fix a zipper</h2>
<p>A zipper that skips usually has a worn slider, bent teeth, or fabric caught in the teeth. Check the slider first: if it moves freely but the teeth do not close, the slider is worn. A replacement slider of the same size can fix it. If the teeth are missing or bent, the zipper has to be replaced.</p>
<p>Replacing a zipper is a real sewing job. The old zipper comes out and a new one is sewn in, and the fabric has to be stabilized so it does not shift. If the garment is lined, structured, or dry-clean only, take it to a repair shop.</p>

<h2>Reattach a button</h2>
<p>Find the buttonholes and the original thread marks. Sew through the holes in a cross or parallel pattern, depending on the button. For a thick fabric, add a shank: a small piece of thread or a toothpick under the button so the button sits above the fabric and the thread does not cut through.</p>
<p>Tie off securely on the inside and test the button with a little weight before you let it hang. If the thread is old and brittle, replace all of it rather than patching one hole.</p>

<h2>Restitch a seam or hem</h2>
<p>An opened seam usually starts with a missed stitch or a strain. Backstitch at both ends of the repair so the seam does not pull open again. Use a stitch length that matches the fabric, and do not sew across a seam allowance in a way that creates a bunch.</p>
<p>For a hem, re-stitch the existing stitch line or use a blind stitch that hides on the outside. Iron-on hem tape is a quick fix for a cotton or synthetic hem, but it can stiffen the fabric and may not survive hot washing.</p>

<h2>When to use a tailor or repair shop</h2>
<ul>
<li>The zipper is the whole zipper, not just the slider.</li>
<li>The garment is structured, lined, or dry-clean only.</li>
<li>The fabric is wool, silk, lace, or a technical outdoor fabric.</li>
<li>The repair is on a suit, coat, or something with a formal lining.</li>
<li>The tear is large, or the fabric is thin and will show the repair.</li>
</ul>

<h2>What it costs</h2>
<p>Costs depend on the fabric, the garment, and whether the shop does the work by hand or on a machine. The ranges below are typical for a standard repair in the Knoxville area.</p>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Button replacement</td><td>$5 to $25</td></tr>
<tr><td>Seam restitch</td><td>$15 to $60</td></tr>
<tr><td>Hem re-stitch</td><td>$15 to $75</td></tr>
<tr><td>Zipper slider replacement</td><td>$10 to $40</td></tr>
<tr><td>Zipper replacement, basic</td><td>$40 to $150</td></tr>
<tr><td>Buttonhole repair</td><td>$10 to $40</td></tr>
<tr><td>Small tear repair</td><td>$15 to $60</td></tr>
<tr><td>Pocket repair</td><td>$15 to $50</td></tr>
<tr><td>Suit or coat alterations</td><td>$75 to $300</td></tr>
<tr><td>Dress or formal alterations</td><td>$100 to $400</td></tr>
</table>

<h2>Knoxville notes</h2>
<p>Local repair shops and dry cleaners can often handle a button, a hem, or a simple seam the same week. Ask whether they will see the garment before quoting, especially for wool or lined pieces. For winter coats and formal wear, a tailor who works with structured garments is a better choice than a general repair counter. Keep the garment clean before you drop it off, and ask how the repair will be finished on the inside.</p>
""",
    "faqs": [
        ("Can I fix a broken zipper myself?",
         "Sometimes. A worn slider can be replaced, but a zipper with missing or bent teeth has to be replaced. If the garment is lined or dry-clean only, use a shop."),
        ("How do I reattach a button?",
         "Sew through the buttonholes with matching thread, add a shank under a thick button, and tie off on the inside. Replace brittle thread rather than patching one hole."),
        ("Why did my seam tear?",
         "Usually strain, a missed stitch, or weak thread. Restitch the seam, backstitch both ends, and use a thread and stitch length that match the fabric."),
        ("When should a tailor repair it?",
         "For zipper replacement, structured or lined garments, delicate fabrics, large tears, and formal wear that must look right on the inside as well as the outside."),
    ],
    "before": "Check the care label before you sew or wash a garment. Do not use a household scissor on fabric, and do not force a zipper that is catching. If the garment is dry-clean only, take it to a shop instead.",
    "cta_title": "Get the garment repaired before it wears out further",
    "cta_text": "Bring the item in with the problem piece or a photo. Ask for a written quote and how the repair will be finished on the inside.",
    "related": [
        ("Clothing Repair: Fix the Button, the Seam, and the Hem", "page160_clothing-clothing-repairs.html"),
        ("Clothing Repair Guide: Fix Buttons, Seams, and Hems at Home", "page76_clothing-clothing-repair-guide.html"),
        ("Prepare Clothes for Dry Cleaning and Get Better Results", "page104_dry-cleaning-dry-cleaning.html"),
        ("Repair Fabric Before a Tear Turns Into a Hole in Knoxville", "page174_fabric-fabric-repair.html"),
        ("How to Hire a Repair Service: Scope, Quotes, and Red Flags", "page109_repair-service-repair-service-providers.html"),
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
    for field in ("body", "desc", "title", "answer", "before", "cta_text"):
        assert "\u2014" not in p[field], p["file"] + " has em dash in " + field
    t, d = p["title"], p["desc"]
    print(f"{p['file']}: title={len(t)} desc={len(d)} faqs={len(p['faqs'])} related={len(p['related'])}")
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert len(p["faqs"]) == 4, p["file"] + " faq count"
    assert len(p["related"]) == 5 and len({u for _, u in p["related"]}) == 5, p["file"] + " related count"
    for _, u in p["related"]:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    assert p["file"] not in {u for _, u in p["related"]}, p["file"] + " self-linked"
    rows = p["body"].count("<tr>")
    assert 13 <= rows <= 20, p["file"] + " rows " + str(rows)
    print(f"  ok rows={rows}")

for p in PAGES:
    h = render(p)
    with open(os.path.join(CONTENT, p["file"]), "w", encoding="utf-8") as f:
        f.write(h)
    print(f"wrote {p['file']}: {len(h)} bytes")

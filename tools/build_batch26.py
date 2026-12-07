"""Batch 26: upholstery repair, electronics repair, winterizing."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page114_upholstery-upholstery-repair.html",
    "url": "page114_upholstery-upholstery-repair.html",
    "title": "Upholstery Repair: Fix Seams, Cushions, and Worn Fabric",
    "desc": "A guide to upholstery repair: find whether the frame, foam, or fabric is the problem, sew a torn seam, fix a sagging seat, and decide when to reupholster.",
    "h1": "Repair Upholstery Before You Replace the Chair",
    "crumb": "Furniture",
    "img": "img-sofa.jpg",
    "alt": "A stained or torn upholstered sofa",
    "answer": "Upholstery repair starts with a diagnosis, because the fix depends on what has failed. A loose seam is a sewing job. A compressed seat cushion is a foam or webbing job. A frame that has pulled apart needs a structural repair, and a chair with a broken frame is often cheaper to replace than to save. Check the inside of the piece before you buy fabric or plan a full reupholstery.",
    "body": """
<h2>Start by opening the piece</h2>
<p>Most furniture has a removable dust cover on the bottom, held with staples or a zipper. Turn it over, remove the fasteners, and look at the frame, the spring or webbing, the foam, and the fabric. Photograph each layer as you uncover it. If the fabric is fused to the foam, or the foam is crumbling, write that down before you decide how far to take the repair.</p>
<p>Note the fabric. Check the care tag, or do a small test on a hidden spot: dampen a white cloth with the mildest cleaner you plan to use and rub. Color that transfers to the cloth means the dye can run, and the cleaning method matters more than the stain. Wools and silks often need a dry-clean approach, while washable drapery fabric can usually be spot-cleaned.</p>
<p>While the piece is open, check the frame for cracks, loose joints, and water damage. A wobble in the frame means the fabric is not the only problem. Repair the frame first; a tight cover over a warped frame will loosen again.</p>

<h2>Clean the fabric before you repair it</h2>
<p>Vacuum both sides with a brush attachment, including the seams and the underside of the seat. Dirt held in the pile turns a repair into a visible patch later. Spot-clean only after the fabric is identified, and work from the outside of the stain inward. Use a small amount of water, blot rather than rub, and dry with air movement. Do not soak the padding; moisture trapped between fabric and foam causes mildew and a smell that is hard to remove.</p>
<p>If the piece has a strong odor, try ventilation and a cleaner made for upholstery before you consider reupholstery. Smoke, mold, and pet odors can be treated, but they may not come out completely. Test the repair area after cleaning and let it dry fully before you judge the color match.</p>

<h2>Sew a torn seam</h2>
<p>A seam that has come apart is usually the easiest repair. Close the gap by hand or with a machine, using thread that matches the fabric in weight and color. Backstitch at both ends, and take a few stitches through the underlying welt or piping if the seam sits over one. A straight seam on a flat panel can be sewn with a standard machine; a curved seam on a cushion needs more care and may be better handled by someone who repairs cushions regularly.</p>
<p>If the tear is in a seam that bears weight, such as the seat front or the arm opening, add a small fabric patch on the inside before you close it. The patch spreads the load and keeps the seam from opening again. Use a needle and thread strong enough for the job, and do not pull the fabric tight while stitching; tension that is too high will pucker the panel.</p>

<h2>Fix a loose cover or a worn patch</h2>
<p>Loose seams can often be re-stapled or re-sewn. If the cover is held with a zipper, replace a broken zipper before you try to force the cover back into place. If the fabric is worn thin but the shape is sound, a patch placed on the inside can extend its life. Cut the patch slightly larger than the worn area, round the corners, and stitch or adhesive it according to the product directions.</p>
<p>For a hole or a large tear, a patch on the outside can work on a low-visible area, but it will show. A better result comes from opening the piece, lining it with a similar fabric, and closing the original seam. That is a small upholstery job, and many repairers will do it for a flat fee.</p>

<h2>Replace a sagging seat cushion</h2>
<p>Sagging is usually foam that has compressed, not a failed frame. Remove the cover if it is removable and check the foam. If it is thin or spongy, add a layer of high-density foam or a firm cushion insert, then close the cover. If the foam is damp, smelly, or crumbling, replace it rather than trying to clean it back to life.</p>
<p>Check the webbing or springs underneath. Broken webbing lets the foam sit in a hollow, and new foam will just sag again. Re-thread the webbing or replace the springs before you add cushioning. On a sofa with a coil spring, look for broken wires and loose ties; a repair shop can replace the spring unit, but that is a larger job.</p>

<h2>Reupholster or replace?</h2>
<p>Reupholstering makes sense when the frame is sound, the foam can be replaced, and the piece you want is the one you own. It is often the wrong choice for a chair with a broken frame, a piece with heirloom value you cannot match, or a cost that approaches a new equivalent. Get a quote that includes fabric, foam, labor, and delivery, and ask how much fabric they expect to use.</p>
<p>Prices vary with the size of the piece, the fabric, and the region. A simple chair reupholstery can start in the low hundreds and move into the thousands for a large sofa with a new fabric and padding. In Knoxville, get two or three local quotes and compare the scope, not just the number. Ask what happens if the fabric is not available or the frame needs hidden repairs.</p>
""",
    "before": "Work in a ventilated area, and follow the care label and the cleaner's directions. Do not soak padding, use flame-resistant finishes as a substitute for proper treatment, or open electrical parts. If the frame is cracked or the piece has been wet, have it checked before you spend money on fabric.",
    "faqs": [
        ("Can I repair upholstery myself?", "Often, for seams, loose covers, and small tears. Reupholstery with new fabric, foam, and springs is more involved, and a broken frame usually needs a professional."),
        ("How do I know if the foam needs replacing?", "If it is thin, crumbly, damp, or no longer springs back when pressed, replace it. New foam over old compressed foam will sag again."),
        ("What thread should I use?", "Thread that matches the fabric in weight and fiber content. For upholstery, a strong polyester or poly-cotton thread is common; check the fabric care label and test a seam on a hidden area."),
        ("How much does it cost to reupholster a chair?", "It depends on the size, the fabric, and the work involved. Get local quotes that itemize fabric, foam, labor, and delivery, and compare the scope."),
    ],
    "cta_title": "Compare upholstery repair options",
    "cta_text": "Browse more furniture and home care guides, or use these checks when you call for a reupholstery quote.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Clothing", "page154_clothing-clothing-repair.html"),
        ("How to Repair Shoes and Boots", "page144_footwear-footwear-repair.html"),
        ("Home Maintenance Checklist", "page15-checklist.html"),
    ],
})

PAGES.append({
    "file": "page224_electronics-electronics-repair.html",
    "url": "page224_electronics-electronics-repair.html",
    "title": "How to Repair Electronics at Home: Safe Checks and Fixes",
    "desc": "Repair common electronics at home: clear a TV's picture and sound problems, test a charger or battery, and know what to unplug before you open anything.",
    "h1": "Fix Common Electronics Problems Without Replacing the Whole Thing",
    "crumb": "Electronics",
    "img": "img-television.jpg",
    "alt": "A television on a stand in a living room",
    "answer": "Most electronics problems are connections, settings, or power, not broken parts. Start with the source, the cables, and the power cycle, because those fix a surprising share of TV, sound, and charging issues. Only open a device when the manual allows it, and never open a power supply or TV case: capacitors can hold a charge after the plug is removed.",
    "body": """
<h2>Start with power, source, and cables</h2>
<p>Confirm the device is getting power. Check the outlet with another device, inspect the cord for damage, and make sure the plug is fully seated. For a TV or monitor, cycle the power: unplug it for a minute, then plug it back in and turn it on. This clears many standby and handshake problems that a remote cannot fix.</p>
<p>Check the input source and the cable. A TV that shows no signal is often set to the wrong input, or the cable is in the wrong port. Try a different input and, if possible, a different cable or a different device on the same cable. Sound and picture can fail separately, so note which one is missing before you start changing settings.</p>

<h2>TV with no picture, no sound, or a flash</h2>
<p>If the screen is black but the TV makes sound, the backlight or the panel may be the issue. Shine a flashlight at the screen in a dark room. If you can faintly see the image, the backlight has failed and the TV may still be repairable. If the screen is completely dark and the set does not respond, check the power and the model's known failure points before opening anything.</p>
<p>A picture that is dim, discolored, or has a vertical line can be a panel or driver problem. Those are usually board-level repairs, and the cost can approach the value of the TV. Get a diagnosis before you authorize work, and ask whether a repair costs less than a replacement plus delivery.</p>

<h2>Sound problems and speakers</h2>
<p>For a soundbar or receiver, confirm the input and the volume settings, and try a different audio source. If one speaker is silent, test it with a known-good source and check the cable at both ends. A speaker that buzzes or hums may have a cable running near power lines, or a fault in the amp.</p>
<p>Do not open a speaker or amplifier to look at the boards unless you know what you are doing. Capacitors in audio gear can hold a charge, and the cost of a part often exceeds the value of a small speaker.</p>

<h2>Chargers, batteries, and swelling</h2>
<p>A phone or laptop that will not charge is often a cable, adapter, or port problem. Try another cable and adapter from a known brand, and inspect the port for lint or debris. Clean a charging port with a wooden toothpick or a plastic tool, never a metal pin, and do not use compressed air in a way that pushes debris deeper.</p>
<p>If a battery is swollen, the device may look puffed, the case may separate, or the screen may lift. Stop using it and do not charge it. Swollen lithium batteries can catch fire. Move the device to a non-flammable surface away from anything that can burn, and follow the manufacturer's or a battery recycler's instructions for disposal.</p>

<h2>Laptops, consoles, and overheating</h2>
<p>Overheating is usually dust, blocked vents, or a failing fan. Power down, unplug, and use short bursts of compressed air to clear dust from vents, holding the fan still so it does not spin. If a laptop runs hot with a clean vent, the thermal paste or fan may need service. That is a repair-shop job unless you are comfortable with the disassembly.</p>
<p>Game consoles and streaming boxes need the same treatment: clear the vents, keep them out of cabinets, and check that the power supply is a compatible model. A cheap power supply that delivers the wrong voltage can damage the device.</p>

<h2>When to stop and pay a pro</h2>
<p>Stop if you see burn marks, a smell like hot plastic, or a device that has been dropped and now behaves oddly. Do not open a TV or a power supply unless the manual or a repair guide gives you the exact model and you can test safely. Motherboard and panel repairs need tools and testing equipment, and a failed repair can make the device unrecoverable.</p>
<p>Costs vary widely. A new cable or adapter is cheap, a diagnostic fee may be separate, and a panel or board repair can cost more than the device is worth. Ask for a diagnosis and a price before work begins, and get a second opinion when the quote is close to replacement cost.</p>
""",
    "before": "Unplug the device before you work on it, and never open a power supply or TV case. Capacitors can hold a charge after unplugging. Stop if you see burn marks, smell hot plastic, or find a swollen battery, and do not charge a swollen battery.",
    "faqs": [
        ("Can I fix a TV myself?", "Sometimes, for cables, inputs, and a power cycle. Panel or backlight repairs usually need a shop, and opening a TV is not a beginner job."),
        ("Why does my phone charge slowly or not at all?", "Often the cable, adapter, or port. Try another known-good cable and adapter, clean the port carefully, and test with a different outlet."),
        ("Is a swollen battery dangerous?", "Yes. Stop charging and using the device, keep it away from flammable items, and follow the manufacturer's disposal instructions."),
        ("How much does electronics repair cost?", "It ranges from a few dollars for a cable to hundreds for a board or panel repair. Compare the quote with the cost of a replacement before you authorize work."),
    ],
    "cta_title": "Compare electronics repair options",
    "cta_text": "Browse more tech and home repair guides, or use these checks when you decide whether to repair or replace.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Computer", "page244_computer-computer-repair.html"),
        ("How to Repair a Phone", "page284_phone-phone-repair.html"),
        ("Home Maintenance Checklist", "page15-checklist.html"),
    ],
})

PAGES.append({
    "file": "page18-winterize.html",
    "url": "page18-winterize.html",
    "title": "Winterize Your Home: Pipes, Faucets, and Outdoor Systems",
    "desc": "Winterize before the first freeze: shut off and drain outdoor lines, protect faucets, seal ducts and vents, and know what to do if a pipe bursts in your home.",
    "h1": "Prepare Your Home for Freezing Weather",
    "crumb": "Winter prep",
    "img": "img-home-maintenance.jpg",
    "alt": "Hand tools and a hose shutoff valve for winterizing",
    "answer": "Winterizing is mostly about water that can freeze and expand. Outdoor lines, hose bibs, and irrigation systems are the usual starting points, but pipes in crawlspaces, attics, and exterior walls can freeze too. Find your main shutoff before the cold arrives, and know the difference between a line that needs draining and a pipe that is already frozen.",
    "body": """
<h2>Know where the water shuts off</h2>
<p>Find the main shutoff for the house and the shutoffs for outdoor areas before a freeze. The main is often near the water meter, in a basement, crawlspace, or utility room. Turn it off and on once to confirm it works, and write down where it is. If you have a gate valve that has not been turned in years, exercise it carefully; a valve that breaks while you are trying to shut off water is a much bigger problem than a small leak.</p>
<p>Label the valves for anyone who might need them in an emergency. If you rent, tell your landlord now where the main is and how it works, and ask who is responsible for outdoor lines.</p>

<h2>Drain outdoor lines and hose bibs</h2>
<p>Disconnect hoses before the first hard freeze. A left-in hose can hold water and split the bib or the connection. Shut off the interior valve if one feeds the outdoor faucet, then open the faucet and let the line drain. Leave the faucet open so water can expand without pushing on the pipe.</p>
<p>If your hose bib has no interior shutoff, either install one or plan to drain the line before winter. For irrigation systems, shut the supply, open the valves, and use the manufacturer's blow-out procedure with compressed air. Do not use a heat gun or a torch on a line. If you are not sure how the system is plumbed, call a local irrigator or plumber.</p>

<h2>Protect pipes in crawlspaces and exterior walls</h2>
<p>Look at pipes in crawlspaces, attics, and walls that share an outside wall. Insulate exposed pipe with foam or pipe wrap, and keep the space ventilated if the code and the manufacturer allow it. In a cold snap, open cabinet doors under sinks on exterior walls so room air can reach the pipes.</p>
<p>Heat tape can help on vulnerable runs, but it must be the type rated for the pipe and installed according to the label. Do not wrap heat tape around itself or overlap it, and do not use it on a pipe that is already wet or in contact with insulation unless the product is designed for that. If you are not comfortable with electrical work, use insulation and a professional instead.</p>

<h2>HVAC, ducts, and vents</h2>
<p>Change the filter before the heating season and keep vents clear of furniture and rugs. A blocked return can make the system work harder and can lead to uneven heating. If you have a heat pump, follow the manufacturer's instructions for defrost cycles and do not cover the outdoor unit in a way that blocks airflow.</p>
<p>Seal obvious drafts around doors, windows, and exterior penetrations with caulk or weatherstripping that is appropriate for the material. Do not seal a vent, return, or combustion air supply. If you have a fireplace or wood stove, keep the damper working and make sure the flue is clear before you light a fire.</p>

<h2>What to do if a pipe freezes or bursts</h2>
<p>If a pipe freezes, shut off the main if you can, then open the closest faucet to give the water somewhere to go. Warm the pipe with a hair dryer or towels, and work from the faucet toward the frozen section. Do not use an open flame, and do not pour hot water on a frozen pipe.</p>
<p>If a pipe has burst, shut off the main immediately, then turn off power to any outlet or fixture that is in contact with water if you can do so safely. Call a plumber and your insurer. Document the damage with photos before cleanup, and keep receipts for any temporary repairs.</p>

<h2>Cost and timing</h2>
<p>Winterizing is mostly a few hours of work and the cost of insulation, hoses, and a shutoff valve if you need one. A plumber or irrigator may charge for a blow-out, a new exterior valve, or repairs after a freeze. Doing the simple tasks before the first freeze is cheaper than repairing a burst line, and it is easier when the weather is still mild.</p>
""",
    "before": "Shut off power before working near outlets or wiring, and do not use open flames or heat guns on pipes. If a pipe has burst, shut off the main first. Know your main shutoff and your utility's emergency number before you need them.",
    "faqs": [
        ("When should I winterize my home?", "Before the first hard freeze, and before a long cold spell. Outdoor lines are the priority, and it is easier to drain them when the weather is still mild."),
        ("Do I need to drain my entire house?", "Not usually. Drain outdoor lines and irrigation, and protect vulnerable pipes. If you will be away for a long time in freezing weather, shut off the main and drain the system according to the owner's manual."),
        ("What do I do if a pipe bursts?", "Shut off the main, turn off power to affected areas if you can do it safely, and call a plumber. Photograph the damage before cleanup."),
        ("Can I use heat tape on any pipe?", "Only tape rated for the pipe and installation, and only according to the label. Do not overlap the tape or use it on wet pipe or in areas it is not rated for."),
    ],
    "cta_title": "Compare winter prep services",
    "cta_text": "Browse more seasonal and home maintenance guides, or use these checks before the first freeze.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Furnace", "page36_hvac-furnace-repair.html"),
        ("How to Repair a Roof Leak and Clean the Gutters", "page10-roof-gut.html"),
        ("Home Maintenance Checklist", "page15-checklist.html"),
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
        print("wrote", p["file"], len(html), "bytes, title", len(t), "desc", len(d))
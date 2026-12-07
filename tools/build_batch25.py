"""Batch 25: railing repair, carpet repair, HVAC insulation repair."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page114_railing-railing-repair.html",
    "url": "page114_railing-railing-repair.html",
    "title": "Railing Repair: Fix Loose Posts, Brackets, and Boards",
    "desc": "A practical railing repair guide: find the loose connection, fix brackets, replace a rotted post, and check guarding and baluster spacing before you use it.",
    "h1": "Repair a Wobbly Railing: Posts, Brackets, and Boards",
    "crumb": "Exterior",
    "img": "img-railing.jpg",
    "alt": "A wooden handrail attached to a wall",
    "answer": "A railing that moves is a safety problem, not a cosmetic one. Most wobble comes from the post-to-floor or post-to-framing connection, not the rail itself. Find the movement, fix the connection, and replace only the parts that are actually rotted, bent, or pulled out of the anchor.",
    "body": """
<h2>Start with a push test, not a screwdriver</h2>
<p>Put a hand on the top rail and push and pull in every direction. Note where the movement is: the rail, the post, the bracket, or the floor. A railing that flexes a little is normal; one that shifts the post or pulls out of the wall is not. Test from both sides and with a firm load, and do not test by leaning your full weight on a rail you suspect is loose.</p>
<ul>
<li><strong>Rail moves but the post does not:</strong> loose fasteners, a worn bracket, or a board that has pulled free of its brackets.</li>
<li><strong>Post moves at the base:</strong> loose anchor, rotted post base, or a post that was never properly embedded or bolted.</li>
<li><strong>Whole railing sways:</strong> the posts are not tied into the structure, or the guard is leaning on a surface that is not a real support.</li>
<li><strong>Cracks, soft wood, or a hollow sound:</strong> water damage. Drill a small test hole if the surface is deceiving you, and stop if the wood is soft through.</li>
</ul>

<h2>Tighten the connections that are still sound</h2>
<p>Tightening is the first fix and often enough for a bracket that has simply worked loose. Use the fastener size the manufacturer specified, not a longer screw that will split the post or bottom out in the bracket. Remove the fasteners, clean out rust and grit, and check the threads. If a hole is stripped, move to a larger fastener with a backing plate or plug the hole and re-drill; do not fill a stripped hole with glue and hope.</p>
<p>Replace missing washers and cotter pins. A bolt that is tight but has no washer can crush the bracket and leave the joint loose again. If the railing is bolted through a band or strap, make sure the strap is not worn thin at the bend.</p>

<h2>Repair or replace a loose post</h2>
<p>The post is the part that carries the load. If the post is solid and only the anchor is failing, replace the anchor or add a structural connection. If the post base is rotted, the post has to come out far enough to expose the damage, and the new post needs the same or better anchoring.</p>
<ol class="steps">
<li>Support the rail and post so they cannot fall while you work.</li>
<li>Remove the rail and any boards that are in the way.</li>
<li>Inspect the post base, the concrete or framing, and the anchor. Look for rot, rust, and cracks.</li>
<li>Cut the post back to sound wood or replace it, and treat the cut end.</li>
<li>Install the new post or bracket with the manufacturer's anchor, and verify the post is plumb in both directions.</li>
<li>Reattach the rail, check the height, and test the connection before you load it.</li>
</ol>
<p>If the post was set in concrete and the concrete is cracked around the base, the footing is part of the repair. A new bolt in a cracked footing will move again. That is a contractor job, especially on a porch or deck where the railing also resists pushback from people leaning on it.</p>

<h2>Replace a damaged board or top rail</h2>
<p>Measure the old piece, including the shape of the ends and the spacing of the fasteners. Cut the replacement to match, and sand the ends square. For wood, seal or paint the end grain before installation; end grain drinks water and is where rot starts.</p>
<p>Use fasteners that are appropriate for the wood and the exposure. Stainless or hot-dip galvanized fasteners are the right choice where moisture is present. Pre-drill near the ends of a board, and do not put a fastener within a few inches of an end without checking the wood's condition. If the new rail is slightly different in shade, dry-run the installation before fastening anything permanently.</p>

<h2>Handle metal, glass, and composite railings differently</h2>
<p>Metal railings fail at welds, brackets, and fasteners. Wire-brush surface rust, treat it with a rust converter or primer made for metal, and repaint with a suitable topcoat. Replace a bracket or a section that is perforated, cracked, or has failed at a weld; coating rust that has eaten through the metal only hides the problem.</p>
<p>Glass railings depend on clamps, gaskets, and the glass itself. Do not drill, sand, or cut tempered glass, and do not tighten a clamp beyond the manufacturer's torque. A cracked or chipped panel should be replaced by someone who can handle safety glass. If the glass is loose in its channel or the gasket is missing, fix that before the panel is loaded.</p>

<h2>Check the guard, not just the railing</h2>
<p>A railing can look solid and still fail as a guard. Typical residential guard height is about 36 inches, and balusters or infill should be spaced so a 4-inch sphere cannot pass through. Local codes and the type of occupancy can change those numbers, so confirm the requirements for your project before you build or replace a section.</p>
<p>Check the opening at the bottom as well as the top. A gap that is small at the rail can be larger at the floor, and a child can slip through the bottom space. If the railing is the only thing protecting an open side, repair or replace it before someone uses the yard or stair.</p>

<h2>Test it, then keep it that way</h2>
<p>Re-run the push test after the repair, and check the fasteners again after a few weeks of use. Wood moves with moisture, so a joint that was tight in dry weather can loosen as the wood swells and shrinks. Touch up finish scratches, reseal bare wood on the manufacturer's schedule, and re-check the railing after a storm or any time a deck or porch is renovated.</p>
<p>Keep the repair simple and honest. If the post is pulled out of the structure, the footing is cracked, or the guard is part of a code-required barrier at a height, stop and get it evaluated. A railing that fails is a fall, and the repair is cheaper than the injury.</p>
""",
    "before": "If the post is pulling out of the footing or framing, the concrete is cracked, or the railing is a code-required guard at height, stop and use another barrier until it is assessed. A loose post can fail without warning.",
    "faqs": [
        ("How tight should a railing be?", "Firm, with no meaningful movement at the post or bracket. Push and pull it before you trust it; a railing that shifts under a light load is not safe."),
        ("Can I fix a loose post myself?", "Sometimes, if the post is solid and only the anchor or bracket has failed. If the post is pulled out of the footing or framing, or the base is rotted through, the repair needs structural anchoring and probably a contractor."),
        ("How do I fix a rusted metal railing?", "Remove surface rust, treat it with a rust converter or metal primer, and repaint. Replace brackets or sections that are perforated or cracked at a weld; coating through rust that has eaten the metal does not restore strength."),
        ("What height and spacing do I need?", "Many residential guards are about 36 inches high with baluster spacing that keeps a 4-inch sphere from passing, but local code and occupancy rules can differ. Check the requirements for your project before building."),
    ],
    "cta_title": "Compare railing repair options",
    "cta_text": "Browse more exterior and safety guides, or use these checks when you call for a railing repair.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("Home Safety Checklist", "page13-safety.html"),
        ("How to Repair a Deck", "page122_deck-deck-repair.html"),
    ],
})

PAGES.append({
    "file": "page262_carpet-carpet-repair.html",
    "url": "page262_carpet-carpet-repair.html",
    "title": "Carpet Repair: Stains, Wrinkles, Tears, and Patches",
    "desc": "A practical carpet repair guide: identify the fiber and backing, treat stains without over-wetting, fix small tears, and decide when to patch or replace.",
    "h1": "Repair Carpet Stains, Wrinkles, and Small Tears",
    "crumb": "Flooring",
    "img": "img-carpet.jpg",
    "alt": "A carpeted room with a worn section visible",
    "answer": "Carpet is a surface layer over padding and a subfloor, so the repair depends on what is damaged and what is underneath. A fresh stain, a small tear, or a loose edge is often a manageable job. Worn-through pile, delamination, or a seam that has opened is a sign to look at the whole installation.",
    "body": """
<h2>Identify the carpet and how it is attached</h2>
<p>Check the label or ask the installer for the fiber and the construction. Wool, nylon, polyester, and olefin each take cleaning differently, and a wool rug or a vintage carpet needs a different approach than a synthetic family-room carpet. Look at the pile: loop pile is durable but snags, while cut pile is softer and can mat.</p>
<p>Find out whether the carpet is glued down, stretch-in, or loose-laid. Glue-down carpet is harder to repair without damaging the adhesive. Stretch-in carpet can often be re-stretched by a professional. A loose-laid carpet on thick padding is the easiest to lift and patch, but it also moves more.</p>

<h2>Treat stains by type, not by habit</h2>
<p>Blot fresh spills with a clean cloth and work from the outside of the stain inward. Do not rub; rubbing pushes the stain into the pile and fuzzes the fibers. Use the least amount of water that will do the job, and test any cleaner in a hidden spot first.</p>
<ul>
<li><strong>Water-based spills:</strong> blot, then a mild dish-soap solution, then blot with clean water and dry.</li>
<li><strong>Oil and grease:</strong> a small amount of dish soap or a solvent designed for the fiber, used sparingly and dried promptly.</li>
<li><strong>Pet urine:</strong> an enzymatic cleaner designed for the surface, used per the label. Avoid ammonia-based products on urine, and do not over-wet the backing.</li>
<li><strong>Unknown or old stains:</strong> get the fiber identified before you use bleach, peroxide, or a strong solvent. Some cleaners damage wool or dyes permanently.</li>
</ul>
<p>Excess moisture is its own problem. If the backing stays wet, you can grow mildew and lose adhesion. Dry the area with air movement, and if the pad is soaked, replace it rather than trying to dry it in place.</p>

<h2>Fix wrinkles and ripples</h2>
<p>A ripple usually means the carpet has come loose from the pad or the stretcher. Small ripples can sometimes be smoothed by foot or by a carpet specialist with a power stretcher. Do not yank on a loose edge or kneel on it and hope it lies flat; that can pull the seam or tear the pile.</p>
<p>If the wrinkle is at a seam, check whether the seam tape has failed. If it has, the repair is a seam reseal, not a smoothing job. Wrinkles that return after cleaning usually need re-stretching, and that is worth paying for rather than living with a trip hazard.</p>

<h2>Patch a tear or small hole</h2>
<p>A tear can be patched from underneath if the carpet is loose-laid, or cut out and replaced if the damage is small and you have a spare piece or a similar remnant. Cut the patch slightly larger than the damage, shape it to the pile direction, and use a carpet adhesive and sealer made for the job. Press the patch into place and weight it while it cures.</p>
<p>For a tear along a seam, open the seam carefully, clean the edges, and reseal with carpet seam tape or a seam adhesive. A needle and thread can hold a small tear temporarily, but it is not a lasting repair on a high-traffic area. If the damage is larger than a dinner plate, or the backing is torn, replacement is usually the better route.</p>

<h2>Repair a loose edge or a worn area</h2>
<p>A loose edge can often be re-stretched or re-glued, but the fix depends on the installation. If the edge is lifting at a doorway, check the transition strip and the tack strip before you add adhesive. A worn area that has matted flat may improve with professional cleaning, but it will not come back to a new pile.</p>
<p>Replace padding when it is compressed, torn, or smelly. New padding can make an older carpet feel and perform better, and it is often cheaper than replacing the carpet. If the wear goes through the backing, the carpet is done, no matter how good the top looks in one spot.</p>

<h2>When to repair and when to replace</h2>
<p>Repair is a good fit for a small stain, a localized tear, a loose edge, or a section damaged by furniture. Replacement makes sense when the carpet is worn through, the backing is failing, the damage is widespread, or the repair cost approaches the cost of new carpet plus installation. Consider the age of the carpet and the padding as well: a ten-year-old carpet with worn padding is often a candidate for replacement even if one area looks fine.</p>
<p>Older carpet and adhesive can contain asbestos. If the carpet is very old, the backing is crumbling, or you are removing a large area, test before you disturb it. That is not a problem you want to solve with a shop vac.</p>
""",
    "before": "Do not over-wet the carpet or backing, and test every cleaner in a hidden spot first. If the damage is at a seam, the backing is torn, or the carpet is old enough to need asbestos testing, get professional help before you cut or pull.",
    "faqs": [
        ("Can I fix a carpet stain myself?", "Many fresh, water-based stains can be handled with blotting and a mild cleaner. Old, unknown, or oil-based stains may need the right solvent or a professional, and some fibers are easily damaged by the wrong product."),
        ("How do I fix a carpet wrinkle without a pro?", "Small ripples sometimes smooth out, but a real wrinkle usually means the carpet is loose from the pad. Re-stretching needs a power stretcher and experience, so treat a persistent wrinkle as a professional repair."),
        ("What should I use on a pet stain?", "Use an enzymatic cleaner made for pet stains, follow the label, and blot rather than scrub. Test a hidden area first, and do not soak the backing; replace a soaked pad if odor or moisture persists."),
        ("When should I replace carpet instead of repairing it?", "Replace it when wear reaches the backing, the backing is delaminated, the damage is widespread, or the repair cost is close to new carpet plus installation. A small patch on a healthy carpet is usually worth repairing."),
    ],
    "cta_title": "Compare carpet repair options",
    "cta_text": "Browse more flooring guides, or use these steps when you decide whether to patch, clean, or replace.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Flooring", "page282_flooring-flooring-repair.html"),
        ("Home Maintenance Checklist", "page15-checklist.html"),
    ],
})

PAGES.append({
    "file": "page64_hvac-insulation-repair.html",
    "url": "page64_hvac-insulation-repair.html",
    "title": "HVAC Insulation Repair: Ducts, Attic, and Air Sealing",
    "desc": "Repair HVAC insulation by finding the leak or tear first: duct joints, wrapped runs, and attic insulation. Work safely and add material only to dry surfaces.",
    "h1": "Repair HVAC Insulation and Duct Sealing",
    "crumb": "HVAC",
    "img": "img-insulation.jpg",
    "alt": "Insulation being installed in an attic",
    "answer": "Insulation only works when the air leaks are sealed and the material is dry and in place. In a typical house, the two jobs are different: attic insulation keeps the living space warm, while duct insulation and sealing keep conditioned air inside the ducts. Inspect which one is failing before you buy a bag of material.",
    "body": """
<h2>Know which insulation is which</h2>
<p>Attic insulation is loose-fill fiberglass, cellulose, or batts between the rafters. It is measured by depth and R-value, and it is usually the easiest to add if the space is accessible. Duct insulation is the wrap or board around supply and return runs, often a foil-faced foam or fiberglass wrap. It keeps hot or cold air from moving through the duct and helps prevent condensation.</p>
<p>Do not treat them as the same job. Sealing a duct joint will not fix thin attic insulation, and topping up the attic will not fix a duct that is leaking into an attic. Walk the house and map where the comfort loss happens before you buy anything.</p>

<h2>Inspect safely, and stop when the hazard is real</h2>
<p>Attics get hot, and the wiring and fixtures are often old. Wear eye protection, a mask, gloves, and long sleeves, and bring a light. Do not touch wiring, and do not pull insulation away from a recessed light unless the light is rated for insulation contact. If you see vermiculite, a crumbly gray-gold fill, stop and get it tested; older homes can contain asbestos in some insulation and duct wrap.</p>
<p>Turn off power to the HVAC equipment before you work near the unit or its wiring. If you are not comfortable in an attic or around electrical components, that is a reason to hire someone, not a reason to skip the safety steps.</p>

<h2>Seal air leaks before you add insulation</h2>
<p>Air leaks do more damage than thin insulation in many homes. Seal gaps at penetrations, around wiring and plumbing, at the top of plates, and along the rim joist. Use caulk or foam appropriate for the gap and the material, and follow the product's instructions. Do not foam over a flue or a vent that needs clearance.</p>
<p>For ducts, seal the joints and the connections to the boots and plenum with duct mastic or a suitable tape. Mastic is generally more durable than standard foil tape on rough ducts. Pay attention to the run in the attic, where leaks are common and the conditioned air is being lost into the hottest or coldest part of the house.</p>

<h2>Repair torn or compressed duct wrap</h2>
<p>If the wrap is torn, compressed, or pulling away from the duct, patch it or replace the section. Cut a piece of the same insulation, seal the edges with the appropriate tape or mastic, and make sure the vapor barrier, if there is one, is continuous on the correct side. Do not cover supply registers, vents, or refrigerant lines with insulation.</p>
<p>Check for moisture inside the duct insulation. A wet or moldy wrap should be removed and the duct dried or replaced; adding new insulation over moisture traps the problem. If the duct is crushed or deformed, the airflow may be affected, and that is a system issue rather than an insulation issue.</p>

<h2>Top up or replace settled attic insulation</h2>
<p>Loose-fill insulation settles over time, and the depth shrinks. Measure the existing depth, check for gaps and areas where the insulation has been compressed, and add material to reach the target depth for your climate and the local energy code. Do not bury recessed lights, exhaust fans, or soffit vents; keep the clearances the manufacturer specifies.</p>
<p>Maintain the air barrier as you add insulation. Insulation should not block soffit vents, and it should not cover the tops of the exterior walls in a way that traps moisture. If the house has a vapor barrier, keep it continuous and on the warm side in a cold climate. When in doubt, follow the local code and the product instructions.</p>

<h2>Deal with moisture before you insulate</h2>
<p>Insulation over a leak, a roof problem, or a plumbing failure just holds the moisture in. Fix the source, dry the material, and replace anything that is wet, moldy, or crumbling. If the insulation is wet only in one small spot, dry it and check whether the source can be controlled before you decide to replace it.</p>
<p>Wear protection, and do not disturb insulation that may contain asbestos. If you find a problem you cannot identify, stop and get a professional assessment. A small repair that goes wrong can turn a cheap job into a bigger one.</p>

<h2>What it costs and what to expect</h2>
<p>Small air-sealing and duct-joint repairs often run a few hundred dollars. Attic insulation top-up or replacement depends on the square footage, the existing material, and access; a typical project can start around $1,000 and run into the thousands for a larger home. Duct sealing is often priced by the linear foot or by the leak, and a whole-air-sealing project is a separate scope.</p>
<p>Insulation is not a cure for an undersized furnace, a leaking roof, or a duct system that was never designed for the house. Use the repair to fix the specific failure, and do not expect the energy bill to drop to zero.</p>
""",
    "before": "Turn off power before working near HVAC wiring, and do not disturb insulation that may contain asbestos. Fix moisture and air leaks first; add insulation only to a dry, sound surface, and get a professional for wall cavities, structural ductwork, or asbestos.",
    "faqs": [
        ("Should I insulate my ducts or seal them first?", "Seal air leaks first. Insulation reduces heat loss through the duct, but it does not stop conditioned air from escaping at a joint or boot."),
        ("Can I add attic insulation myself?", "Often, yes, if the attic is accessible and you can work safely. Measure the existing depth, keep vents and fixtures clear, wear protection, and follow the local code and product instructions."),
        ("What R-value should I aim for?", "It depends on your climate, the local energy code, and the part of the house. Many attics are targeted at R-49 or higher, but check the code and the manufacturer's guidance before you buy."),
        ("Why is my energy bill still high after adding insulation?", "Because leaks, duct loss, an undersized system, or a roof problem can still be there. Insulation works best when the air barrier is sealed and the equipment is properly sized and maintained."),
    ],
    "cta_title": "Compare insulation repair options",
    "cta_text": "Browse more HVAC guides, or use these checks when you decide whether to seal, top up, or call a pro.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Reduce HVAC Energy Use", "page62_hvac-energy-repair.html"),
        ("How Your HVAC System Works", "page09-hvac-system.html"),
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
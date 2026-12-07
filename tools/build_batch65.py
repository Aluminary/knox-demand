"""Batch 65: finish the siding repair page with the full article template."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = [{
    "file": "page102_siding-siding-repair.html",
    "url": "page102_siding-siding-repair.html",
    "title": "How to Repair Siding: Panels, Seams, and Rotted Wood",
    "desc": "Repair vinyl, fiber cement, and wood siding: find rot behind the panel, replace a damaged piece, seal seams, and match the finish before water gets in.",
    "h1": "How to Repair Siding",
    "crumb": "Siding Repair",
    "img": "img-siding.jpg",
    "alt": "A homeowner repairing a section of vinyl siding on the side of a house",
    "answer": "Most siding repairs are a panel, a seam, or a rot repair behind the wall. Find the damage, remove only what has to come out, and seal the edges so water stays out. Matching the finish matters as much as the repair.",
    "body": """
<h2>Start with the panel type and the symptom</h2>
<p>The repair depends on what the siding is made of. Vinyl is lightweight, cracks instead of denting, and is the easiest to replace. Fiber cement is heavier, needs cutting and dust control, and is painted. Wood siding can be sanded, glued, and painted, but rot often runs further than the visible damage. Metal siding dents and usually needs a matching panel or a section of the same gauge. Composite products vary, so follow the maker's instructions.</p>
<p>Write down what you see before you touch anything. A crack, a hole, a bulge, a soft spot, peeling paint, a water stain, or a panel that moves when pushed each point somewhere different. A bulge behind vinyl can be insulation settling or a panel that is nailed too tight. A soft spot in wood is rot until a probe proves otherwise.</p>

<h2>Get behind the siding before you cover it</h2>
<p>You cannot judge the wall from the surface. Pull back a panel or two, or lift a corner where the damage is near an end. Look at the sheathing, the insulation, and the fasteners. Water stains, dark wood, soft sheathing, or insect frass mean the problem is deeper than the panel.</p>
<p>Find the source before you build a new panel over it. Water often enters at a roof edge, a window head, a door frame, a grading low point, or a downspout that dumps next to the wall. If the source is still active, the new repair will fail. Check the grading, the gutters, and the flashing above the wall. A dry repair over a wet wall is a temporary fix.</p>

<h2>Replace a vinyl or fiber cement panel</h2>
<p>Work on a dry day and support the panel you are removing so it does not drop. Start at a corner or an end where the panel can be pried free. Remove the fasteners and the trim or nailing fins that hold the course. Cut the old panel at a nail line if it is fused with the course below.</p>
<ol class="steps">
<li>Remove the trim, corner post, or nailing fin around the damaged section.</li>
<li>Pry the panel away from the wall with a flat bar, working slowly around the edges.</li>
<li>Cut the old panel at a straight line if it is bonded to the course below.</li>
<li>Check the sheathing and the flashing behind the opening. Replace rotted sheathing before you install the new panel.</li>
<li>Cut the new panel to fit, leaving a small gap for expansion at the edges.</li>
<li>Fasten it with the correct fastener, snug but not so tight that the panel cannot move.</li>
<li>Reinstall the trim or nailing fin and seal the joint with paintable sealant.</li>
</ol>
<p>Fiber cement needs a blade made for it, eye protection, and a dust mask. Cut outside if you can, and keep the dust out of the house. Seal the cut edges with primer and paint before you install the panel. Exposed fiber cement absorbs water and can swell or fade faster than a painted face.</p>

<h2>Repair wood siding and rotted sheathing</h2>
<p>Wood siding is repairable when the rot is limited. Cut out the damaged section with a circular saw or a sharp knife, following the panel lines, and square the ends. Do not leave a shelf of rotted wood behind the new piece; it will hold moisture and fail again.</p>
<p>Replace rotted sheathing with plywood or another approved panel, and check the framing behind it. If the rot has reached the rim board or a stud, stop and get a contractor. A new panel over soft wood will warp, and the water path will not be fixed.</p>
<p>Seal the end grain of the new wood and the cut edges of the sheathing. Paint or stain the whole repair so the new board can be maintained with the surrounding wall. If the surrounding siding is unpainted, spot priming alone will not match after a few seasons.</p>

<h2>Seal seams, corners, and penetrations</h2>
<p>Most leaks start at a joint, not a hole. Clean the joint, back it if it is deep, and apply a paintable sealant that moves with the wall. Use a backer rod in deep corners so the sealant does not sag. Do not use expanding foam where a panel needs to move, and do not caulk the bottom of a wall where water needs to drain.</p>
<p>Check corners, J-channel, window and door trim, and the penetrations for vents and lines. Re-caulk after cleaning, and smooth the bead before it skins. A thick, ugly bead that is poorly adhered is worse than a thin, correct one.</p>
<p>Flashing is the part that keeps water out of the wall. If the flashing above a window or door is missing or torn, caulk is not a repair. Replace the flashing or have a contractor do it.</p>

<h2>Match the finish and the next repair</h2>
<p>Siding color is not one shade. A new panel next to faded old siding can look like a patch. Order enough material to keep a spare, and take a sample of the old panel or a piece of paint to the supplier for a match. For painted fiber cement, keep the paint and touch up the whole repair, not just the cut edges.</p>
<p>Check the warranty on the new panel before you buy. Some products require specific fasteners, sealants, or ventilation, and a mismatched repair can void coverage. If the wall is on a visible elevation, repair the whole course or section so the next repair is not a smaller patch in two years.</p>

<h2>What it costs to repair siding</h2>
<p>Ranges are for a typical Knoxville repair. The size of the opening and the access to the wall matter more than the panel on small jobs.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Inspect and document rot</td><td>$100 to $300</td><td>Access and how much is hidden</td></tr>
<tr><td>Replace a vinyl siding panel</td><td>$100 to $350</td><td>Panel length, height, and number of nails</td></tr>
<tr><td>Replace a fiber cement panel</td><td>$150 to $450</td><td>Cutting, fasteners, and edge distance</td></tr>
<tr><td>Replace wood siding and repair sheathing</td><td>$300 to $1,200</td><td>How far the rot runs</td></tr>
<tr><td>Repair a window or door trim</td><td>$150 to $500</td><td>Whether trim is nested and painted</td></tr>
<tr><td>Re-seal corners, joints, and penetrations</td><td>$150 to $600</td><td>Number of spots and sealant type</td></tr>
<tr><td>Replace a damaged soffit or fascia section</td><td>$200 to $800</td><td>Height and whether it is replaced</td></tr>
<tr><td>Re-caulk and repaint a single window</td><td>$150 to $500</td><td>Paint match and prep</td></tr>
<tr><td>Replace a corner or J-channel</td><td>$100 to $350</td><td>Number of corners and color match</td></tr>
<tr><td>Repair hail-damaged panel</td><td>$200 to $700</td><td>Whether the panel is replaceable or the whole course</td></tr>
<tr><td>Repair siding after a storm or impact</td><td>$300 to $1,000</td><td>Extent and whether a permit is required</td></tr>
<tr><td>Replace a section of fiber cement lap</td><td>$400 to $1,200</td><td>Panel length and scaffolding</td></tr>
<tr><td>Repair wood rot in the rim or sheathing</td><td>$500 to $2,000</td><td>How deep and whether framing is involved</td></tr>
<tr><td>Full siding repair and repaint of one elevation</td><td>$1,500 to $4,500</td><td>Length of wall, story count, and paint scope</td></tr>
</table>

<h2>When to call a siding contractor</h2>
<ul>
<li>The rot has reached the rim, the studs, or the roof edge.</li>
<li>The damage covers more than a small panel or a single course.</li>
<li>The wall is stucco, EIFS, or a panel system that is not plain lap siding.</li>
<li>The home is old enough to have lead paint, or you are sanding or cutting.</li>
<li>The repair is on a second story or behind landscaping you cannot move.</li>
</ul>
<p>A contractor can replace flashing, correct the drainage, and match the profile and color. That is worth the cost when the wall is holding water or the repair is visible from the street.</p>
""",
    "faqs": [
        ("Can I repair vinyl siding myself?",
         "Small panel and corner repairs are a reasonable DIY job. Remove the damaged section, replace the panel, and seal the joint. A whole course or a repair near a window or door is more involved, and a mistake can let water into the wall."),
        ("How do I know if the damage is rot or just water stains?",
         "Probe the suspect area with a screwdriver or an awl. Soft, crumbly wood or a hollow sound suggests rot. A stain alone may be a past leak. If the surface is hard but the material behind it is soft, you have to pull the siding back to know."),
        ("Should I caulk the bottom of the siding?",
         "No. Leave the bottom course able to drain and expand. Sealing the bottom traps water in the wall. Seal joints and penetrations where water would run in, and keep weep holes and drainage paths open."),
        ("How long does siding repair take?",
         "A single panel is usually a half day to a day, including paint. A section with rot, flashing, or multiple panels can take two to three days. Access, weather, and the number of trim pieces matter more than the panel count."),
    ],
    "before": "Shut off power to any exterior outlet or light near the work, and wear eye protection and a dust mask when cutting fiber cement. Homes built before 1978 may have lead paint, so do not sand or dry-scrape it without testing or a professional. Keep the wall dry and do not seal the bottom of the siding.",
    "cta_title": "Get a siding repair quote before you open the wall",
    "cta_text": "Describe the panel type, the size of the damaged area, and where the water is coming from. A quote that names the sheathing, flashing, and paint work is easier to compare with a new panel alone.",
    "related": [
        ("Siding Repairs: Replace Panels, Seams, and Rot Before Moisture Gets In", "page108_siding-siding-repairs.html"),
        ("Local Siding Repair Services: How to Choose", "page104_siding-siding-repair-near-me.html"),
        ("Siding Tips: 10 Things Homeowners Get Wrong", "page106_siding-siding-repair-tips.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Handyman Services: What to Expect and How to Choose", "page133_handyman-handyman.html"),
    ],
}]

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
"""Batch 33: dry cleaning, pest control, and DIY planning guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page104_dry-cleaning-dry-cleaning.html",
    "url": "page104_dry-cleaning-dry-cleaning.html",
    "title": "Dry Cleaning: How to Prepare Garments and Choose a Cleaner",
    "desc": "Dry cleaning handles fabrics that water can shrink or damage. Learn how the process works, what to tell the cleaner, and what to check when you collect them.",
    "h1": "Prepare Clothes for Dry Cleaning and Get Better Results",
    "crumb": "Dry Cleaning",
    "img": "img-dry-cleaning.jpg",
    "alt": "A folded shirt and a pair of trousers waiting for dry cleaning beside a care label",
    "answer": "Dry cleaning uses a solvent instead of water to clean fabrics that water can shrink, dye, or distort. The result depends on the garment, the stain, and how well the item is prepared before it reaches the cleaner. Tell the cleaner what you tried, point out every stain, and check the finished item before you leave the counter.",
    "body": """
<h2>Know when dry cleaning is the right call</h2>
<p>Care labels use a few simple symbols, but the words matter as much as the picture. "Dry clean only" means the maker does not recommend washing the garment with water. That is not a comment on how dirty it is. It is a warning that water may shrink the fiber, loosen a dye, or distort a construction such as a shoulder pad, a boned bodice, or a lined jacket.</p>
<p>Silk, wool, and some rayons can often be hand washed or spot cleaned when the maker allows it, but structured garments are different. A suit jacket with canvas interfacing and a lined body can pucker, shrink, or lose its shape after a bath. A dress with a corset back or a coat with shoulder pads usually belongs at the cleaner. When the label says dry clean and the item has a firm shape, follow the label.</p>
<p>Some stains are not solved by cleaning at all. Oil and grease can often be treated at home with a small amount of the right solvent, but water can set some protein stains and push others deeper. Ink, wax, and rust need a professional who knows the fabric and the chemistry. If you are not sure, blot the stain, do not rub it, and let the cleaner know what you tried.</p>

<h2>What happens in the shop</h2>
<p>Dry cleaning does not mean the garment never touches liquid. The cleaner uses a solvent, often perchloroethylene, a hydrocarbon solvent, or a silicone-based fluid, depending on the shop and the garment. The solvent dissolves oils and dirt without soaking the fiber the way water does. The garment is agitated gently, drained, and dried, then finished with pressing or steam to restore the drape.</p>
<p>The process is not magic. A solvent lifts oils and many soils, but it does not remove everything. Water-based stains, certain dyes, and finishes may need a different treatment, and some stains have already bonded to the fiber. A good cleaner will tell you what they can and cannot do before they start, not after you open the bag.</p>
<p>Ask whether the shop uses a solvent that is safe for the item. Some garments are fine with a gentle solvent and are not fine with a stiffer one, especially older dyed fabrics and anything with a plastic or synthetic trim. If the shop cannot tell you the solvent, that is a reason to choose another cleaner.</p>

<h2>Prepare the item before you drop it off</h2>
<p>Empty every pocket. Pens, lip balm, gum, and receipts turn into stains or paper scraps that ride through the cycle. Check the seams and the lining, not just the outer pockets. Remove loose buttons if the maker says they are replaceable, and close zippers and hooks so they do not snag the garment.</p>
<p>Point out every stain and where it came from if you know. A cleaner can choose the right agent and avoid spreading it. Bring the item in soon after the spill when possible; a stain that has had a week to set is harder to remove. Do not apply a home remover before the shop sees it unless the cleaner tells you to. Some products change the fiber or the dye and make the job harder.</p>
<p>Brush off dirt and lint, and shake out the item. Tell the cleaner about any existing damage: a loose seam, a missing button, a tear, a weak zip, or a stain that is already old. They can note it on the ticket. That protects you if the problem is visible after the cleaning and helps them decide whether to fix it before they finish.</p>
<p>Use a garment bag for anything with beads, sequins, or delicate trim if the shop does not provide one. A plain cotton bag is better than a plastic bag for long storage, because plastic can trap moisture. If the cleaner offers a mesh bag, ask what it is for. Not every item needs one.</p>

<h2>Choose a cleaner with a few questions</h2>
<p>Price is only part of the decision. Ask whether the shop is independent or part of a chain, how long the turnaround usually is, and whether they press the garment themselves or send it out. A shop that handles the finishing in-house can fix a folded crease or a soft collar before you take the item home.</p>
<p>Ask about stain charges. Some cleaners include common stains in the price; others charge extra for oil-based or unknown stains. Ask what happens if a stain does not come out. A good answer describes a realistic process and a limit. A promise that every stain will come out is not a useful answer.</p>
<p>Check the area for smells and pests. A shop that stores clean clothes in damp bins or in the open can pass a musty odor to your garments. Look at the counters and the sorting area. If the shop is tidy and the staff can explain the process, that says more than a discount on one item.</p>

<h2>What to check before you leave</h2>
<p>Inspect the item while you are still at the counter. Look at the seams, the underarms, the hem, the buttons, the zipper, and the lining. Check for new shine, color change, or a stain that moved. Ask for a copy of the ticket or keep the receipt. If something is wrong, speak up before you leave the shop. Many shops have a short window for reviews, and it is easier to fix a problem in the store than after the garment is in your closet.</p>
<p>Let the item breathe before you hang it. A freshly cleaned garment may still have a little solvent odor or a crease from the bag. Hang it on a padded hanger in a well-ventilated room for a few hours. Do not put it straight into a sealed plastic bag. For structured pieces, use a hanger that supports the shoulders, and avoid hanging a heavy coat by the seams.</p>
<p>Clean garments should be stored clean. Dirt and body oils attract pests and can yellow fabric over time. Use breathable cotton or canvas covers, and add cedar or lavender if moths are a problem in your area. Do not store dry-cleaned items in damp basements or garages. A clean garment stored badly can develop a smell that the next cleaning may not remove.</p>

<h2>What cleaning can and cannot fix</h2>
<p>Dry cleaning removes oils, dirt, and many common soils. It does not erase every stain. Some pigments set quickly, and some fibers shed dye when they meet a solvent. A stain that is old, oxidized, or chemically bonded may remain even after professional treatment. That is not a failure of the whole job, and it does not mean the garment is ruined.</p>
<p>Home remedies can help before the shop, but they can also cause damage. Blot a fresh spill with a clean cloth and work from the outside of the stain inward. Do not rub, and do not use hot water on an unknown protein stain. Never mix cleaning products, and never put bleach on a garment that says do not bleach. If the label is missing, test any product on a hidden seam first.</p>
<p>Some items are better replaced than cleaned. A garment with a failing seam, a rotted zip, or a hole that has spread may not be worth the cost. A good cleaner can tell you what is realistic, but the decision is yours. Compare the cleaning price with the value of the item and the cost of a new one.</p>

<h2>Cost and the home alternative</h2>
<p>Dry cleaning prices vary by item, size, fabric, and region. Shirts and simple trousers are usually the least expensive, while suits, coats, and structured dresses cost more. Delicates and heavily embellished pieces may carry a separate charge. Ask for a written price before the shop starts, especially if the item has a stain that may need extra work.</p>
<p>Not every garment needs a trip to the cleaner. A quick hand wash, a spot clean, or a professional press can extend the life of an item. Check the care label, and when it is unclear, test a small hidden area. If the fabric is colorfast and the construction is simple, gentle home care may be enough. If the item has a lining, boning, or a stiff shoulder, leave the structural work to the cleaner.</p>
<p>Call a professional when the item is valuable, when the stain is unknown or old, when the garment has a complicated construction, or when the label says dry clean and you are not confident in your process. A cleaner who can explain what they will do is a better choice than the cheapest price. And if the item comes back damaged, keep the ticket and contact the shop right away.</p>
""",
    "before": "Empty every pocket and point out every stain before the cleaner starts. Tell them about existing damage and what you have already tried. Inspect the finished item before you leave the shop, and keep the receipt.",
    "faqs": [
        ("What does dry clean only actually mean?", "It means the maker recommends against washing the garment with water. Water may shrink the fiber, loosen a dye, or distort a structured construction. A simple cotton shirt may tolerate careful washing, but a lined jacket or a garment with boning should follow the label."),
        ("Can I dry clean a garment that has already been washed once?", "Sometimes, but tell the cleaner first. A garment that has been washed when it should not have been may already have lost shape or color. The cleaner can assess the damage and decide whether another cleaning will help or whether the item is better retired."),
        ("How long does dry cleaning take?", "Simple items are often ready in a day or two. Suits, coats, and items with heavy stains or extra finishing can take longer. Ask for the turnaround when you drop the item off, and do not schedule an important event for the same day unless the shop confirms the date."),
        ("What should I do if a stain does not come out?", "Tell the cleaner before you leave and ask what they tried and what they recommend. Some stains need a different agent or a second visit. Keep the ticket and the receipt, and ask about the shop's policy if the item was not cleaned as promised."),
    ],
    "cta_title": "Compare dry cleaning options",
    "cta_text": "Browse more guides, or use these checks when you decide between a professional clean and careful home care.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair Clothing", "page154_clothing-clothing-repair.html"),
        ("Repair Fabric Before a Tear Turns Into a Hole", "page174_fabric-fabric-repair.html"),
        ("Repair Upholstery Before You Replace the Chair", "page114_upholstery-upholstery-repair.html"),
        ("How to Repair Shoes and Boots", "page144_footwear-footwear-repair.html"),
    ],
})

PAGES.append({
    "file": "page142_pest_control-pest_control-repair.html",
    "url": "page142_pest_control-pest_control-repair.html",
    "title": "Pest Control at Home: Inspect, Exclude, and Treat Safely",
    "desc": "Pests enter for food, water, and shelter. Learn how to inspect a home, seal entry points, remove attractants, and use the right treatment inside your home.",
    "h1": "Keep Pests Out with an Inspection, Exclusion, and Treatment Plan",
    "crumb": "Pest Control",
    "img": "img-pest.jpg",
    "alt": "A close-up of a pest inspection around a door frame and a window sill",
    "answer": "A pest control plan starts with identification and an inspection, not a spray. Most household problems begin with a gap, a food source, or a wet spot. Seal what you can, remove what attracts pests, and use only the method that fits the animal. Call a professional for termites, bed bugs, rodents inside walls, or an infestation that returns after basic work.",
    "body": """
<h2>Start by finding the pest and the entry point</h2>
<p>A control plan starts with an identification, not a spray. Different pests need different tools. Ants follow trails and can often be managed with bait and a clean kitchen. Cockroaches need moisture and food control, and a large infestation may need professional treatment. Rodents need exclusion and safe removal. Termites need a professional assessment because the damage is hidden.</p>
<p>Walk the exterior first. Look at the foundation for gaps, cracks, and openings at the sill plate. Check where utility lines enter the house. Look at door bottoms, window frames, garage corners, and the roofline for signs of gnawing, droppings, or tunneling. Inside, check the basement, attic, crawlspace, and behind appliances. A flashlight and a phone camera help you document what you find.</p>
<table>
<tr><th>Pest</th><th>Common sign</th><th>First response</th></tr>
<tr><td>Ants</td><td>Trails along counters, sills, or soil</td><td>Find the trail, use bait, clean the path</td></tr>
<tr><td>Cockroaches</td><td>Night activity, droppings, musty smell</td><td>Remove moisture and food, use bait, call a pro if large</td></tr>
<tr><td>Rodents</td><td>Droppings, gnaw marks, greasy rub paths</td><td>Exclude, trap safely, call a pro if inside walls</td></tr>
<tr><td>Termites</td><td>Mud tubes, soft wood, hollow-sounding beams</td><td>Stop, do not treat blindly, call a pro</td></tr>
<tr><td>Bed bugs</td><td>Bites in lines, dark specks, shed skins</td><td>Do not use a fogger; call a pro for assessment</td></tr>
<tr><td>Wasps</td><td>Nest near eaves, doors, or play areas</td><td>Keep distance, call a pro for a nest in structure</td></tr>
</table>

<h2>Remove what attracts them</h2>
<p>Most indoor pests are looking for food, water, or shelter. Fix leaks, dry wet areas, and empty the trash on a regular schedule. Store dry goods in sealed containers, and keep pet food up when it is not being fed. Clear clutter near walls and under sinks, because it gives pests places to hide and makes inspection harder.</p>
<p>Outdoor maintenance matters too. Trim shrubs away from the siding, keep mulch away from the foundation, and remove fallen fruit or open compost. Check gutters and downspouts so water moves away from the house. A yard that holds moisture and debris supports insects and the animals that follow them.</p>

<h2>Seal the gaps that let them in</h2>
<p>Exclusion is the part homeowners can do well. Caulk cracks around windows, doors, and utility penetrations. Install door sweeps and weatherstripping. Repair torn screens and add mesh over vents. For rodents, use copper or stainless steel wool packed into gaps, because many rodents can chew through foam or plastic. Seal the gap, then keep it sealed.</p>
<p>Do not block vents or weep holes that the house needs. Work from the bottom up, and check your local rules before you seal anything near a chimney or a gas line. If a gap is large or you cannot reach it, a technician or a carpenter can handle the structural part.</p>

<h2>Use the right method for the pest</h2>
<p>Bait is often better for ants and cockroaches because it carries the product back to the nest. Place bait where the pest travels, not where you spray for the appearance of control. Traps work for rodents, but place them where children and pets cannot reach, and check them often. Follow the label for every product, even one you have used before.</p>
<p>Insect sprays are not a cure-all. A broadcast spray can kill the pests you see and leave the ones inside untouched, and it can expose people and pets to chemicals. If the problem is bed bugs, do not rely on a fogger. Bed bugs usually need a professional heat or chemical treatment, and repeated sprays can make them harder to find. Termites are another case for a licensed professional.</p>

<h2>Keep treatment safe and documented</h2>
<p>Keep children and pets away from the treated area until the label says it is safe to return. Store products in their original containers, out of reach, and never put them in food or drink bottles. Wear the protection the label asks for, and ventilate the room after application. If you rent, tell the landlord before you treat a shared unit.</p>
<p>Write down what you used, where you applied it, and the date. If the problem returns, that record helps you and any professional understand what has already been tried. It also helps you avoid mixing products or using the same treatment in the same spot twice.</p>

<h2>When to call a professional</h2>
<p>Call a pro for termites, bed bugs, a wasp nest inside a wall, rodents in the attic or walls, or an infestation that keeps coming back after exclusion and treatment. Get more than one quote if the job is large, and ask what the treatment includes and how long the warranty lasts. A professional should inspect before they quote, not sell a package from the driveway.</p>
<p>Costs vary widely. Exclusion supplies often run $20 to $100, a pest control visit may run $100 to $300, and a termite treatment can run several hundred to more than a thousand dollars depending on the extent. Ask for a written plan and a price before work starts.</p>
""",
    "before": "Identify the pest and document the entry point before you treat anything. Follow the product label exactly, keep children and pets away, and do not mix products. Call a professional for termites, bed bugs, or rodents inside walls.",
    "faqs": [
        ("What is the first step in pest control?", "Identify the pest and find where it is getting in. A quick inspection of the exterior, kitchen, basement, and attic tells you whether the problem is a trail, a nest, or a gap. The right treatment depends on the animal, so start with the species."),
        ("Can I get rid of ants or roaches myself?", "Often, for a small problem. Bait, cleaning, and sealing entry points can control a few trails. A large or repeated infestation, especially cockroaches in a building, may need professional treatment. Do not spray around the bait; it can scatter the colony."),
        ("Is it safe to use pesticides around pets and children?", "Only when you follow the label exactly. Use the least product that will work, place traps and bait where children and pets cannot reach, and keep the area ventilated. Store products in original containers out of reach, and call poison control if anyone is exposed."),
        ("When should I call a pest control professional?", "For termites, bed bugs, wasps in a wall, rodents in the attic or walls, or a problem that returns after exclusion and treatment. Ask for an inspection and a written plan, and get more than one quote for large work."),
    ],
    "cta_title": "Compare pest control options",
    "cta_text": "Browse more home guides, or use these checks when you decide between DIY exclusion and a professional treatment.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Handle 12 Common Home Pests", "page12-pests.html"),
        ("How to Get Rid of Bed Bugs", "page19-bed-bug-bites.html"),
        ("How to Fix Common Lawn Problems", "page11-lawn.html"),
        ("Home Safety Checklist", "page13-safety.html"),
    ],
})

PAGES.append({
    "file": "page153_DIY-diy.html",
    "url": "page153_DIY-diy.html",
    "title": "DIY Home Projects: Plan the Job and Know When to Stop",
    "desc": "Plan a DIY project before you buy tools. Choose work that matches your skill, shut off utilities safely, budget the job, and know when to call a professional.",
    "h1": "Plan a DIY Project Before You Buy a Single Tool",
    "crumb": "DIY Projects",
    "img": "img-diy.png",
    "alt": "A basic home DIY toolbox with a tape measure, level, drill, and safety glasses on a workbench",
    "answer": "A DIY project works when the finish line is clear and the work stays inside your skill level. Measure carefully, shut off the utilities that could hurt you, and budget for the tools and materials you have not thought of yet. Gas work, major electrical, structural openings, and high roof work belong with a professional.",
    "body": """
<h2>Choose a project with a clear finish line</h2>
<p>A good DIY job has a start, an end, and a result you can inspect. Painting a room, replacing a faucet, patching drywall, and assembling furniture fit that pattern. A project that depends on a permit, a utility connection, or a structural judgment is a different kind of job. Decide what "done" looks like before you buy materials.</p>
<p>Check the rules first. Some work needs a permit, an inspection, or an HOA approval. Call the local building department if you are unsure. Ask your insurer if the project involves anything that could affect coverage. A permit is not a red flag; it is a requirement that keeps the work safe and legal.</p>
<table>
<tr><th>Project</th><th>Skill level</th><th>Typical time</th><th>Main cost</th></tr>
<tr><td>Paint a room</td><td>Beginner</td><td>A weekend</td><td>Paint, primer, tape, rollers</td></tr>
<tr><td>Replace a faucet</td><td>Beginner to intermediate</td><td>A few hours</td><td>Faucet, supply lines, putty</td></tr>
<tr><td>Patch drywall</td><td>Beginner</td><td>An afternoon plus cure time</td><td>Panel, mud, tape, sanding supplies</td></tr>
<tr><td>Assemble furniture</td><td>Beginner</td><td>One to several hours</td><td>Usually the furniture only</td></tr>
<tr><td>Repair a deck board</td><td>Intermediate</td><td>A day or two</td><td>Board, fasteners, flashing</td></tr>
</table>

<h2>Match the project to your tools and skill</h2>
<p>Most basic projects need a tape measure, a level, a utility knife, a drill, screwdrivers, pliers, a hammer, and safety glasses. A project that involves concrete, roofing, or gas needs tools and training you may not have. Borrow before you buy for a one-time task, and buy used only when the tool is simple and the condition is clear.</p>
<p>Measure twice. Check the opening, the thickness of the material, and the clearance for edges, outlets, and shutoff valves. Cut a test piece when you can. A small error in a custom piece is expensive; the same error in a board you will trim is a learning cost.</p>

<h2>Shut off what you are working near</h2>
<p>Turn off the breaker for any circuit that runs near the work. Test the wires with a non-contact tester before you touch them, and treat every wire as live until you prove otherwise. For plumbing, close the supply valve and open a faucet to release pressure. For gas, do not experiment; shut off the valve only if you know how and call a professional if anything smells wrong.</p>
<p>Use the right ladder, and keep it on level ground. Keep a fire extinguisher nearby when you cut or solder. Wear eye protection, hearing protection when the tool is loud, and gloves when the material is sharp. Do not work alone on a project that could leave you trapped or injured.</p>

<h2>Work in the right order</h2>
<p>Prepare the surface, measure, cut, dry-fit, fasten, and check the result before you finish. Sand before paint. Patch and cure drywall before you tape it. Dry-fit cabinets and fixtures before you drill. If a step is hidden, make it the easiest to inspect.</p>
<p>Keep waste in one place and clean as you go. A cut hand from a sliver of drywall or a scraped hand from a screw is more common than a major accident on a small project. Dispose of old materials according to local rules, and do not burn treated wood or painted scraps.</p>

<h2>Stop when the job crosses a line</h2>
<p>Some work is not a good DIY job. Gas lines and appliances, major electrical panels, structural openings, roof work above easy reach, and anything that may contain asbestos or lead are professional jobs. So is work where a mistake can flood a house, start a fire, or change the way a load bears.</p>
<p>Ask yourself three questions. Can I finish this without a permit? Can I do the hidden work correctly? If it fails, can I fix it before it hurts someone? If the answer to any is no, hire someone. The cost of a mistake is often higher than the cost of the labor you were trying to save.</p>

<h2>Budget the whole project</h2>
<p>Add materials, tools you must buy, delivery, and a contingency of ten to twenty percent. A project that looks cheap on a shopping list can grow with fasteners, adhesive, trim, and a second trip to the store. Borrow tools when you can, and rent specialty equipment for one day.</p>
<p>Compare the total with a contractor quote. A quote is not automatically better, but it gives you a benchmark. If your material cost plus your time is close to the quoted labor, the DIY job may not be saving much. Consider the value of your weekends and the cost of undoing a bad repair.</p>
""",
    "before": "Check whether the work needs a permit, shut off the right utilities, and test wires before you touch them. Keep a fire extinguisher nearby, work with a helper on anything high, and stop if the job needs gas, major electrical, or structural work.",
    "faqs": [
        ("What should I do before starting a DIY project?", "Define the finished result, measure the space, check for permits or HOA rules, and make a materials list. Shut off utilities that could be affected, and gather the tools and safety gear before you begin."),
        ("What tools do I need for basic home projects?", "A tape measure, level, utility knife, drill, screwdrivers, pliers, hammer, and safety glasses cover many small jobs. Add a stud finder, caulk gun, or specialty tool only when the project calls for it. Borrow what you will use once."),
        ("When should I hire a professional instead?", "For gas lines and appliances, major electrical work, structural openings, high roof work, and anything that may contain asbestos or lead. Also hire out when a mistake could flood the house, start a fire, or affect how a load bears."),
        ("How much should I budget for a DIY project?", "Add materials, tools you must buy, delivery, and a ten to twenty percent contingency. Compare the total with a contractor quote, and count your time. A quote is a useful benchmark, not an automatic better choice."),
    ],
    "cta_title": "Plan your next project",
    "cta_text": "Browse more home guides, or use these checks when you decide whether to tackle the work yourself or call a pro.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Repair a Wobbly Railing: Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
        ("How to Repair Siding", "page102_siding-siding-repair.html"),
        ("How to Paint a Room", "page14-paint.html"),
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
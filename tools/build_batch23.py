"""Batch 23: deck repair guide and services; toilet repair guide and services."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page134_deck-deck-repair-guide.html",
    "url": "page134_deck-deck-repair-guide.html",
    "title": "Deck Repair Guide: Inspect, Plan, Fix It | Knox Demand",
    "desc": "A deck repair guide for homeowners: how to scope the job, inspect boards, framing, flashing, railings and footings, choose materials, and plan DIY vs. pro work.",
    "h1": "Deck Repair Guide: How to Plan and Fix a Deck",
    "crumb": "Exterior",
    "img": "img-wooden-deck.jpg",
    "alt": "A wooden deck with railings and steps",
    "answer": "A deck repair plan should start with the scope. Surface work, local rot, and structural problems each have a different fix, and mixing them up is how a small board replacement turns into an open-frame rebuild. Inspect by zone, read the damage, then choose the route that matches the load path.",
    "body": """
<h2>Start with scope: cosmetic, local, or structural</h2>
<p>Most deck repairs fall into three buckets, and the plan should follow the bucket. Cosmetic work is surface-level: sanding, staining, replacing a loose board, tightening hardware. Local work is one damaged member or connection: a rotted stair stringer, a failed ledger fastener, a cracked post base. Structural work touches load paths: joists, beams, posts, footings, or the ledger that ties the deck to the house. Cosmetic and local repairs are often DIY-appropriate; structural work usually needs an engineer or an experienced contractor, and some jurisdictions require a permit.</p>

<h2>Inspect by zone, not by room</h2>
<p>Work top down and outside in, and check the same five zones every time so nothing gets missed.</p>
<ul class="plain">
<li><strong>Surface:</strong> boards for soft spots, splits, raised fasteners, and wear. Press with a screwdriver handle; soft or crumbly wood is rot until proven otherwise.</li>
<li><strong>Framing:</strong> joists, beams, and blocking for cracks, sag, or separated joints. Look for stains that track upward from a post or beam.</li>
<li><strong>Ledger and flashing:</strong> the board that attaches the deck to the house, and the metal that keeps water out. Open or missing flashing is a common source of rot behind the rim joist.</li>
<li><strong>Railings and stairs:</strong> posts, brackets, balusters, stringers, and tread nosing. Push-test each post and stair independently; movement at one connection is enough to fail the whole assembly.</li>
<li><strong>Footings and grade:</strong> concrete footings for settlement or cracks, soil grading away from the structure, and drainage that does not pool against the deck.</li>
</ul>

<h2>Read the damage before you replace it</h2>
<p>Replace a member when it is structurally compromised or the repair cannot restore the load path. Repair or reinforce when the damage is surface-level or confined to hardware. A few practical rules:</p>
<ul class="plain">
<li>Rot that is soft through the thickness, or that returns within a season, usually means the moisture source is not fixed.</li>
<li>A loose board or fastener is often a re-drive or a new fastener, not a new board.</li>
<li>Cracks in a joist or beam are not automatically a replacement; hairline cracks with no deflection may need assessment.</li>
<li>Matching wood species and grade matters; a visually close board can be a different strength or rot resistance.</li>
</ul>

<h2>Choose materials that suit the climate</h2>
<p>Pressure-treated lumber is the budget workhorse and is adequate for most structure when the details are right. Composite boards resist rot and splinters but run hotter and cost more; cedar and other naturally rot-resistant woods are pleasant but need maintenance. In Knoxville's humid, storm-prone climate, details matter more than the brand: sloped framing for drainage, flashings that shed water away from the house, and fasteners that resist corrosion. Use hot-dip galvanized or stainless fasteners where corrosion is a risk, and check that any new wood is rated for ground contact where it will touch soil.</p>

<h2>Permits, codes, and the questions to ask</h2>
<p>Repair scope affects permitting. Replacing a board or a railing section is often exempt; changing the deck's size, height, or footing layout usually is not. Common residential requirements include guard rail height, stair handrail and baluster spacing, and attachment details at the ledger. Exact numbers vary by jurisdiction and by edition of the code, so confirm with the local building department before you dig or build. If a permit is required, the permit typically pulls in an inspection, and unapproved work can become a problem at sale.</p>

<h2>DIY or hire it out</h2>
<p>DIY makes sense for board replacement, hardware, staining, and small railing repairs where you can safely reach the work and the structure is sound. Hire out for anything involving the ledger, footings, new posts, beams, or a deck that will carry a hot tub or heavy loads. Two practical tests: can you safely work at height, and can you describe the load path well enough to know what "fixed" means? If either answer is no, the job is a contractor job.</p>

<h2>Keep it from coming back</h2>
<ol class="steps">
<li>Clean the surface and treat it according to the finish; reseal or restain on the manufacturer's schedule, typically every one to three years for stain.</li>
<li>Check fasteners and brackets annually; tighten or replace before a screw strips.</li>
<li>Clear debris from the ledger line and under the deck so water does not sit.</li>
<li>Re-grade or extend splash blocks so water moves away from the house.</li>
<li>After storms, do a quick push-test of railings and stairs.</li>
</ol>
""",
    "before": "If the deck rocks, a railing moves under load, or you see rot at the ledger or a footing, stop using it until it is stable. Fall risk is the real issue, not appearance.",
    "faqs": [
        ("What is the difference between a deck repair and a deck remodel?", "Repair restores a damaged or worn deck in place; remodel changes the layout, size, or framing, which usually means more permits, more material, and more cost."),
        ("How do I know if my deck is structurally sound?", "It should not move under a hard push, boards should not feel spongy, and there should be no soft members at connections, ledgers, or posts. Any doubt is a reason for an inspection."),
        ("Do I need a permit to repair a deck?", "Often not for a like-for-like board or railing repair, but usually yes for changes to size, height, footings, or layout. Confirm with the local building department."),
        ("How long should a deck last with maintenance?", "Pressure-treated framing can last decades with maintenance; the surface boards and finish need attention every few years. Rot and drainage failures shorten that considerably."),
    ],
    "cta_title": "Plan the repair",
    "cta_text": "Compare deck repair options, or use this guide to scope the work before you call a contractor.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Deck", "page122_deck-deck-repair.html"),
        ("Deck Repair Tips", "page126_deck-deck-repair-tips.html"),
        ("Deck Repair Checklist", "page130_deck-deck-repair-checklist.html"),
        ("Deck Repair Cost", "page136_deck-deck-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page138_deck-deck-repair-services.html",
    "url": "page138_deck-deck-repair-services.html",
    "title": "Deck Repair Services: How to Hire a Pro | Knox Demand",
    "desc": "How to hire a deck repair contractor: define the scope, compare written estimates, ask about licenses, insurance, permits, payment, and warranty, and risks.",
    "h1": "Deck Repair Services: How to Hire a Deck Contractor",
    "crumb": "Exterior",
    "img": "img-wooden-deck.jpg",
    "alt": "Deck framing and railing ready for repair",
    "answer": "A deck repair quote is only comparable to another quote when the scope is the same. Define the damage and the desired result, ask for a written scope, and compare line items rather than bottom-line prices. The contractor's license, insurance, permit handling, and warranty matter as much as the price.",
    "body": """
<h2>Start with the scope, not the price</h2>
<p>Before you call anyone, write down what is wrong, where it is, and what you want done. Replace three boards and two railing posts, rebuild the stair stringers, or stop a ledger leak? A one-line "fix my deck" gets a range, not a price. Photos help, but measurements and a clear description of the problem are what let a contractor price the job properly.</p>

<h2>What the work usually includes</h2>
<ul class="plain">
<li>Inspection and a written scope of work, including what is and is not included.</li>
<li>Demo and haul-away of removed material, if that is part of the agreement.</li>
<li>Replacement of boards, fasteners, railing components, or structural members as scoped.</li>
<li>Flashing, sealing, or finish work only when it is in the scope.</li>
<li>Cleanup and a debris-removal line item, especially if old material leaves the property.</li>
</ul>

<h2>Get estimates on the same plan</h2>
<p>Give every contractor the same written description, photos, and any measurements you have. Ask for a fixed-price scope rather than an hourly ballpark, and ask what is excluded. Three quotes is a reasonable target; more than that usually produces noise. Compare the scope line by line, not just the bottom number.</p>

<h2>What to ask before work starts</h2>
<ul class="plain">
<li>Are you licensed and insured for this work, and can you provide the certificate?</li>
<li>Will you pull the permit if one is required, and who is responsible for inspections?</li>
<li>What is the payment schedule, and is a deposit required?</li>
<li>What is the warranty on workmanship, and what does it exclude?</li>
<li>How will you protect the house, landscaping, and anything you cannot move?</li>
<li>What happens if hidden rot or a structural issue is found mid-job?</li>
</ul>

<h2>Read the contract and the payment schedule</h2>
<p>A written contract should state the scope, materials and finishes, start and completion dates, payment schedule, change-order process, and warranty. Be cautious with large upfront deposits, cash-only work, and quotes that are dramatically low because the scope is vague. Progress payments tied to completed work are safer than a final payment before inspection.</p>

<h2>Warranty, permits, and closeout</h2>
<p>Ask for the warranty in writing: workmanship, manufacturer parts, and how long each lasts. Confirm who pulls the permit and that final inspection is done before you pay the balance. At closeout, keep the invoice, permit records, and warranty documents together; they are what you will need if a problem appears or you sell the house.</p>
""",
    "before": "Do not pay a large deposit up front, and do not let work start before you have a written scope and a permit plan if one is required. A contractor who resists either is a reason to walk away.",
    "faqs": [
        ("How do I find a reputable deck contractor?", "Ask for local references, check license and insurance, get written scopes, and compare several estimates. Avoid contractors who will not put the scope in writing."),
        ("Should I repair or replace my deck?", "Repair when the damage is local and the structure is sound. Replace when framing, footings, or multiple members are compromised, or when repair approaches replacement cost."),
        ("Do deck repairs need a permit?", "Sometimes. Like-for-like repairs often do not; changes to size, height, footings, or layout usually do. Confirm locally before work starts."),
        ("How much should I put down as a deposit?", "Keep it modest and tie payments to completed work. A large upfront deposit with no written schedule is a red flag."),
    ],
    "cta_title": "Compare contractors",
    "cta_text": "Browse more exterior and deck guides, or use these questions when you request estimates.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Deck", "page122_deck-deck-repair.html"),
        ("Deck Repair Guide", "page134_deck-deck-repair-guide.html"),
        ("Deck Repair Checklist", "page130_deck-deck-repair-checklist.html"),
        ("Deck Repair Cost", "page136_deck-deck-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page254_toilet-toilet-repair-guide.html",
    "url": "page254_toilet-toilet-repair-guide.html",
    "title": "Toilet Repair Guide: Diagnose Before You Shop | Knox Demand",
    "desc": "A toilet repair guide: map symptoms to flappers, fill valves, chains, and wax rings, match parts to your toilet, and know when replacement is the better call.",
    "h1": "Toilet Repair Guide: Diagnose the Problem Before You Buy Parts",
    "crumb": "Plumbing",
    "img": "img-toilet.jpg",
    "alt": "A toilet in a bathroom",
    "answer": "Most failed toilet repairs start with the wrong part: a flapper that fits one seat and not another, a fill valve that does not shut off, or a wax ring installed over a damaged flange. Identify the symptom, trace it to a component, and only then shop for parts.",
    "body": """
<h2>Diagnose before you buy parts</h2>
<p>The toilet is one of the few fixtures where a cheap part fixes most problems, but only the right cheap part. Running, weak flush, base leaks, and tank leaks point to different components. Start by watching the toilet fill and flush, then isolate whether the problem is in the tank, the bowl, or the connections.</p>

<h2>Map the symptom to the component</h2>
<ul class="plain">
<li><strong>Runs constantly or refills periodically:</strong> flapper not sealing, chain too long or caught, fill valve or float misadjusted, or a slow leak into the bowl.</li>
<li><strong>Weak or incomplete flush:</strong> rim jets clogged, partial clog in the trapway, low fill level, or a worn flush valve seal.</li>
<li><strong>Leak at the base:</strong> wax ring, closet bolts, or a cracked base. Check for a bulge or soft floor before tightening anything.</li>
<li><strong>Leak under the tank:</strong> tank bolts, tank-to-bowl gasket, or supply connection. Dry the area, then use a paper towel to find which side is wet.</li>
<li><strong>Hissing or running water in the walls:</strong> supply valve or fill valve, not the toilet itself.</li>
<li><strong>Squealing or shuddering:</strong> fill valve, water pressure, or a failing flush valve.</li>
</ul>

<h2>Match the part to the toilet</h2>
<p>Flappers are sized by seat and shape, not by brand. Measure the seat opening and the valve seat, or use the old flapper as a template. Two-inch and three-inch flush valves are not interchangeable. Fill valves come in different heights and styles, so check tank depth and fill-hole spacing. If the old part is worn through, bring it to the store or photograph it next to a ruler.</p>

<h2>When replacement is the better call</h2>
<p>Replace the toilet if the bowl or tank is cracked, the flange is broken or the floor is rotting, the toilet is loose at the base, or repair costs approach the price of a new unit. Replacing also lets you upgrade water use and fix a rough-in or height mismatch. Measure the rough-in distance from the wall to the closet bolts before buying, and confirm the height and bowl shape fit the room.</p>

<h2>Install day, without the surprises</h2>
<ol class="steps">
<li>Shut off the supply and flush to drain the tank; sponge out remaining water.</li>
<li>Disconnect the supply, remove the tank if it comes off separately, and unbolt the toilet from the flange.</li>
<li>Inspect the flange and floor; scrape old wax and check for damage or rot.</li>
<li>Set a new wax ring or urethane ring, seat the toilet, and hand-tighten the closet bolts.</li>
<li>Level the toilet, tighten evenly in stages, and reconnect the supply.</li>
<li>Test for leaks at the base and supply, then flush several times.</li>
</ol>

<h2>Keep it working</h2>
<ul class="plain">
<li>Run water through the rim jets occasionally to prevent mineral buildup.</li>
<li>Avoid harsh chemical cleaners in a toilet with a plastic flush valve.</li>
<li>Check the base and supply line every few months; early leaks are cheap to fix.</li>
<li>Replace a flapper or fill valve at the first sign of a slow leak rather than waiting.</li>
</ul>
""",
    "before": "If the bowl or tank is cracked, the base is leaking, or you cannot stop the water, stop and call a plumber. A cracked base or a rotting floor is not a wax-ring job.",
    "faqs": [
        ("How do I know which flapper I need?", "Measure the seat opening and valve seat, or use the old flapper as a template. Two-inch and three-inch valves are not interchangeable."),
        ("Why does my toilet run after it fills?", "Usually a flapper that is not sealing, a chain that is too long or caught, or a fill valve/float that is not shutting off."),
        ("Should I replace the wax ring every time?", "Yes when the toilet is removed and the flange or floor may be wet or damaged. Reusing a compressed ring is how leaks come back."),
        ("How do I know when to replace the whole toilet?", "When the bowl or tank is cracked, the flange is broken, the floor is rotting, the toilet rocks and leaks, or repair approaches replacement cost."),
    ],
    "cta_title": "Plan the repair",
    "cta_text": "Compare toilet repair options, or use this diagnosis before you buy parts or call a plumber.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Toilet", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair Tips", "page246_toilet-toilet-repair-tips.html"),
        ("Toilet Repair Checklist", "page250_toilet-toilet-repair-checklist.html"),
        ("Toilet Repair Cost", "page256_toilet-toilet-repair-cost.html"),
    ],
})

PAGES.append({
    "file": "page258_toilet-toilet-repair-services.html",
    "url": "page258_toilet-toilet-repair-services.html",
    "title": "Toilet Repair Services: When to Hire a Plumber | Knox Demand",
    "desc": "When to hire a plumber for a toilet, what a service visit includes, pricing structures, replacement and disposal, warranty, and questions to ask before booking.",
    "h1": "Toilet Repair Services: When a Plumber Pays Off",
    "crumb": "Plumbing",
    "img": "img-toilet.jpg",
    "alt": "A plumber working on a toilet",
    "answer": "A running toilet or a weak flush is often a quick DIY job. A leak at the base, a cracked bowl, a broken flange, a shutoff that will not close, or a toilet that rocks and leaks is a different job. Those involve the wax ring, subfloor, or supply plumbing, and mistakes can mean water damage.",
    "body": """
<h2>Call a pro when the problem is structural or the water is at risk</h2>
<p>If you see water spreading, mold, or a soft floor, or the shutoff will not close, stop using the toilet and call. A service visit can isolate whether the problem is the wax ring, the flange, the subfloor, or the supply. Those jobs need tools, experience, and often a permit or inspection that a part swap does not.</p>

<h2>What a service visit covers</h2>
<ul class="plain">
<li>Diagnostic visit and an explanation of the cause before work.</li>
<li>Parts and labor for the repair, with the parts list or receipt.</li>
<li>If you replace the toilet, removal, disposal, and installation of the new unit.</li>
<li>Testing for leaks and a fill/flush check before the visit ends.</li>
<li>Documentation of the work and any warranty.</li>
</ul>

<h2>What to ask when you call</h2>
<ul class="plain">
<li>Is the diagnostic fee applied to the repair if I go ahead?</li>
<li>What is the total before parts, and how are parts priced?</li>
<li>Are you licensed and insured, and can you provide proof?</li>
<li>Do you handle permits and disposal for a replacement?</li>
<li>What is the warranty on labor and parts?</li>
<li>What happens if the flange or subfloor is damaged?</li>
</ul>

<h2>Understand the pricing structure</h2>
<p>Plumbing pricing is usually a service or diagnostic fee plus parts and labor, sometimes with a minimum trip charge. Flat-rate pricing is easier to compare but may not cover hidden damage. Ask for an estimate range before work starts and confirm whether the diagnostic fee is credited. For a simple flapper or fill valve, a service call can cost more than the part; for a wax ring or base repair, the call is often the value.</p>

<h2>Replacement and disposal</h2>
<p>If you replace the toilet, confirm that removal and disposal are included and that the new toilet is set with a new wax ring or gasket and the correct bolts. Ask about rough-in and height compatibility so you do not bring home the wrong model. Keep the receipt; some warranties are tied to the installer.</p>

<h2>Preventing the next call</h2>
<ul class="plain">
<li>Fix running toilets early; a small flapper leak can waste a lot of water.</li>
<li>Avoid flushing wipes, paper towels, or grease.</li>
<li>Test the base and supply line each season.</li>
<li>Replace brittle or worn parts before they fail.</li>
</ul>
""",
    "before": "Get the diagnostic fee, the estimated repair total, and the warranty in writing before work starts. If the plumber will not commit to a range or a warranty, get a second opinion.",
    "faqs": [
        ("When should I call a plumber instead of repairing the toilet myself?", "For base leaks, cracked bowls, broken flanges, a stuck shutoff, soft floors, or repeated clogs. Those involve the wax ring, subfloor, or supply plumbing."),
        ("How is toilet repair pricing usually structured?", "A service or diagnostic fee plus parts and labor, sometimes with a minimum trip charge. Flat rates are easier to compare but may not cover hidden damage."),
        ("Do I need a permit to replace a toilet?", "Usually not for a like-for-like replacement, but local rules vary. Ask the plumber or building department, especially if the flange or rough-in changes."),
        ("What if the flange is damaged?", "That is a signal to stop and let a pro assess it. A damaged flange can mean subfloor repair, and a poor repair will leak again."),
    ],
    "cta_title": "Compare plumbers",
    "cta_text": "Browse more plumbing guides, or use these questions when you call for a toilet repair.",
    "related": [
        ("Browse all home guides", "browse.html"),
        ("How to Repair a Toilet", "page242_toilet-toilet-repair.html"),
        ("Toilet Repair Guide", "page254_toilet-toilet-repair-guide.html"),
        ("Toilet Repair Checklist", "page250_toilet-toilet-repair-checklist.html"),
        ("Toilet Repair Cost", "page256_toilet-toilet-repair-cost.html"),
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
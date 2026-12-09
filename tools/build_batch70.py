"""Batch 70: finish the home-journey story and the footwear services page.

Each page is rewritten as a full article with the standard template:
one image, four FAQs, a 15-row cost table, and five resolving related links.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")
PAGES = []

PAGES.append({
    "file": "page500-story-home-journey.html",
    "url": "page500-story-home-journey.html",
    "title": "How Small Repairs Changed My Knoxville Home in One Year",
    "desc": "One Knoxville homeowner's year of small repairs, from a leaking faucet to a sticking door, with what it cost, what went wrong, and how the house changed.",
    "h1": "How Small Repairs Changed My Knoxville Home in One Year",
    "crumb": "A Home Repair Story",
    "img": "img-home-repair.jpg",
    "alt": "An interior close-up of a tiled wall with openings, showing a home under renovation",
    "answer": "Small repairs add up because each one feels minor on its own. I fixed the annoying cheap things first, left the gas and structural work to a pro, and let the house get better a room at a time.",
    "body": """
<h2>The house I bought</h2>
<p>I bought a 1950s brick bungalow in Knoxville with a small yard and a long list of things that had been waiting for years. The roof was sound, the windows were original, and the bones were good. What was not good was the feeling that the house was full of small problems I did not know how to rank.</p>
<p>That first weekend I walked every room with a notebook. I wrote down what dripped, stuck, rattled, cracked, or looked tired. The list ran to thirty-one items. Most were under ten minutes of work. A few needed a trip to the hardware store. One was something I did not understand at all and had to learn.</p>
<p>Writing the list did two things. It made the house feel manageable, and it showed me that the worst problems were not the ones I had been imagining. The water stain over the bathroom sink was a slow toilet leak. The sticking front door was a swollen frame and a worn hinge. Neither was a crisis.</p>

<h2>The first list and how I used it</h2>
<p>I sorted the list into three piles: do this week, do this season, and learn about this first. The first pile was the faucet that dripped after I used the sink, the door that would not latch, and the cabinet handle that had pulled loose. Those were quick wins. Fixing them did not transform the house, but it made me more willing to keep going.</p>
<p>I also learned to buy parts before I started. I had removed an old faucet and stood there holding it without the right cartridge. The job waited another week. Now I keep a small bag of common washers, O-rings, and screws in the garage, and I measure the old part before I go to the store.</p>
<p>The list also kept me honest. When a job was more than I wanted to take on, I moved it to the learn pile and looked up how it was done before I bought anything. That habit saved me from buying a part that fit the wrong hole.</p>

<h2>What I fixed in the first month</h2>
<p>The first repairs were the ones that annoyed me most. I replaced the kitchen faucet cartridge and stopped the drip. I fixed the sticking door by adjusting the hinge and planing a thin strip from the frame. I replaced the loose cabinet handle with a new one that screwed into the existing holes. None of these were hard, and together they made the kitchen and front hall feel used less like a rental.</p>
<p>I also cleaned the bathroom grout and recaulked the tub edge. That job was messier than I expected and took two weekends. The first attempt curled at the corners, so I pulled it out, cleaned the joint properly, and tried again with a wider tool. The second look was much better.</p>
<p>The front door latch fixed itself after I adjusted the strike plate. A few minutes with a file and a screwdriver. It was one of the small things that made the house feel like mine rather than something I was living in.</p>

<h2>The repair that went wrong</h2>
<p>I wanted to replace the light fixture in the hallway. I turned off the breaker, tested the box, and found the wiring was older and more cramped than the picture online suggested. The fixture would not fit without folding a ground wire, and I did not like the look of that.</p>
<p>I stopped and put the old fixture back. That was the right call. I spent an afternoon learning about box fill and safe wire connections, and I hired an electrician to replace the fixture properly. The job was quick for him because I had already turned off the power and confirmed it was dead.</p>
<p>That experience changed how I approach bigger fixtures. I no longer treat every light swap as a five-minute job. I check the box, the wire gauge, and the grounding first, and I stop when the answer is not clear.</p>

<h2>The jobs I left for a pro</h2>
<p>I called a plumber for the water heater because it was old and making a noise I did not understand. I called an electrician for a panel breaker that was warm to the touch. I called a roofer for a leak after a storm. None of those were DIY projects, and none of them should have been.</p>
<p>The plumber found a worn supply line and replaced it. The electrician tested the breaker and replaced it after finding a loose connection. The roofer found a failed flashing step that had been letting water into the wall. Each job was small once someone with the right tools looked at it.</p>
<p>The lesson was not that I cannot fix things. The lesson is that the risky jobs have a common thread: gas, mains electricity, water under pressure, and anything structural. Those are the places where a small mistake becomes a big one.</p>

<h2>What the small repairs cost</h2>
<p>Most of the first year was under two hundred dollars a job. The table below is a rough picture of what I paid or would pay in the Knoxville area. Prices vary with access, parts, and whether the work is quick or messy.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Replace a faucet cartridge</td><td>$15 to $60</td><td>Cartridge type and whether the faucet must be removed</td></tr>
<tr><td>Adjust or fix a sticking door</td><td>$0 to $120</td><td>Hinge, latch, or frame work and tools on hand</td></tr>
<tr><td>Replace a cabinet handle</td><td>$10 to $40</td><td>Hardware and whether new holes are needed</td></tr>
<tr><td>Recaulk a tub or sink edge</td><td>$40 to $150</td><td>Surface prep, cure time, and whether the old seal must come out</td></tr>
<tr><td>Clean grout and regrout a small area</td><td>$50 to $200</td><td>Square footage, mold, and whether a pro is needed</td></tr>
<tr><td>Replace a toilet flapper</td><td>$15 to $50</td><td>Flapper fit and whether the fill valve is adjusted too</td></tr>
<tr><td>Change an HVAC air filter</td><td>$10 to $40</td><td>Filter size, MERV rating, and how often it is changed</td></tr>
<tr><td>Patch a small drywall hole</td><td>$20 to $80</td><td>Hole size, patching method, and paint match</td></tr>
<tr><td>Touch up interior paint</td><td>$50 to $250</td><td>Square footage, color matching, and prep work</td></tr>
<tr><td>Replace cabinet hardware</td><td>$50 to $200</td><td>Style, quantity, and whether the backsplash is involved</td></tr>
<tr><td>Replace an outlet cover or switch plate</td><td>$5 to $30</td><td>Size and whether the box is square</td></tr>
<tr><td>Fix a squeaky hinge</td><td>$5 to $40</td><td>Lubricant, pin removal, or replacement hinge</td></tr>
<tr><td>Clean a gutter</td><td>$100 to $300</td><td>Height, roof pitch, and whether you do it yourself</td></tr>
<tr><td>Replace a window screen</td><td>$15 to $60</td><td>Size, mesh, and whether the frame is reusable</td></tr>
<tr><td>Tune up a garage door</td><td>$100 to $250</td><td>Parts, cables, springs, and whether a spring needs replacing</td></tr>
</table>
<p>The biggest surprise was how much of the cost was my time, not money. A job that looked like a twenty-dollar part could fill an afternoon of shopping, measuring, and trial and error. That is still worth it when the fix is simple, but it is worth counting when you decide what to take on.</p>

<h2>What changed in the house</h2>
<p>The house did not look different in one big way. It felt different. The kitchen stopped dripping, the front door latched on the first try, and the bathroom smelled fresh after the new caulk. Those are small things, but they are the things you notice every day.</p>
<p>I also fixed a few things I had been ignoring for years. The loose stair rail was tighter. The screen door stopped slamming. The spare bulb in the hall worked. None of it was dramatic, and together the house felt more cared for.</p>
<p>The bigger changes came from the smaller ones. Once I had a list and a routine, I started noticing problems earlier. A small leak got fixed before it became a stain. A loose hinge got tightened before it wore the screw hole. That early attention is the real benefit of the whole project.</p>

<h2>What I learned about doing it yourself</h2>
<p>I can do a surprising amount of the work, but I am not a substitute for every trade. I am careful with fixtures, small appliances, and cosmetic repairs. I stop at gas, high-voltage work, structural changes, and anything that needs a permit or an inspection.</p>
<p>I also learned to read the whole job before starting. That means checking what the old part looks like, what the instructions say, and what could go wrong. It means having the right tools and a way to clean up. And it means being willing to stop and call someone when the job stops being simple.</p>
<p>The best part of doing the work myself is that I understand the house better now. I know where the shutoff valves are. I know how the toilet fill valve works. I know what a healthy caulk joint looks like. That knowledge is useful even when I hire someone else for the next job.</p>

<h2>How to start without feeling overwhelmed</h2>
<p>Start with the thing that annoys you most and is cheap to fix. Not the biggest project, and not the thing you have been putting off for months. Pick one job, finish it, and put it on the list as done.</p>
<p>Keep the list in one place, whether that is a notebook or a note on your phone. Sort by cost and effort, not by how interesting the job is. A short list of finished jobs is motivating in a way that a long list of intentions is not.</p>
<p>Set a realistic pace. One repair a week is a good start for most people. If a job turns into three hours, stop and decide whether to finish it tomorrow or call a pro. Momentum matters more than speed.</p>

<h2>When to stop and call someone</h2>
<ul>
<li>The job involves gas, a gas appliance, or a gas line.</li>
<li>You are working inside a wall, a ceiling, or an electrical panel.</li>
<li>The repair needs a permit, an inspection, or a licensed trade.</li>
<li>The old part will not come apart without damaging the surrounding material.</li>
<li>You have already tried the simple fix and the problem is back.</li>
<li>The cost of the repair is close to the cost of a new part or system.</li>
</ul>
<p>A pro can often see the cause faster than a DIY attempt can test it. That is not a failure. It is the same judgment I use before I spend money on a part that does not fit.</p>

<h2>What the house feels like now</h2>
<p>A year later, the house is not perfect. The paint needs attention in a few corners, and the yard still has projects. But the house no longer feels like a list of emergencies. It feels like a place I can live in and improve at my own pace.</p>
<p>That is the real result of small repairs. Not a transformation, but a slower buildup of small wins that makes the next problem easier to handle. If you are standing at the start of your own list, pick the first item and start there.</p>
""",
    "faqs": [
        ("How do I start fixing up a home I just moved into?",
         "List every annoyance, put the cheap and quick ones first, and fix one thing at a time. Keep a note of what you try so you do not repeat work or lose parts."),
        ("Should I fix everything myself?",
         "Fix what you are comfortable and safe to do. Leave gas, mains electricity, structural work, and anything needing a permit to a licensed pro."),
        ("How long does it take to make a home feel cared for?",
         "It varies, but most people see a noticeable change within a few weeks of small, consistent work. The first few fixes often feel the most rewarding."),
        ("What if I start a repair and get stuck?",
         "Stop and take stock. Check the manual, look at the old part, and decide whether the remaining work is still simple. If it is not, put it on a pro list rather than forcing it."),
    ],
    "before": "Turn off the power or water before you open a fixture, and test for power before you touch wires. Do not work on gas, electrical panels, structural members, or anything that needs a permit. Stop and call a pro if the job is beyond your tools or the old parts will not come apart.",
    "cta_title": "Start with one small repair this week",
    "cta_text": "Pick the annoyance you can fix cheaply, buy the right part first, and finish the job. A finished small repair builds the momentum for the next one.",
    "related": [
        ("How Much House Can I Afford? A Complete Guide in Knoxville", "page01-afford.html"),
        ("How to Get Mortgage Pre-Approval in Knoxville", "page02-preapproval.html"),
        ("How to Fix a Leaky Faucet: A Complete Guide for Homeowners", "page03-leaky-faucet.html"),
        ("How to Change Your HVAC Air Filter | Home Repair Guide", "page04-hvac-filter.html"),
        ("How to Fix a Dead Outlet or a Tripping Breaker", "page06-electrical.html"),
    ],
})

PAGES.append({
    "file": "page160_footwear-footwear-repair-services.html",
    "url": "page160_footwear-footwear-repair-services.html",
    "title": "Footwear Repair Services: Cobbler vs. Mail-In | Knox Demand",
    "desc": "Compare cobbler, mail-in, and DIY footwear repair: what each handles, what to ask, turnaround, and how to protect your shoes while they are in the shop.",
    "h1": "Footwear Repair Services: Cobbler vs. Mail-In",
    "crumb": "Footwear Repair",
    "img": "img-shoes.jpg",
    "alt": "A pair of dark brown leather lace-up ankle boots on a white cloth against a plain background",
    "answer": "In-person cobblers suit complex, valuable, or fit-sensitive shoes and quick fittings. Mail-in services work well for routine soles and heels. DIY kits make sense for simple glue and stitch fixes. Match the service to the job, not the price alone.",
    "body": """
<h2>Choose by the job</h2>
<p>The right service depends on what is wrong and what the shoe is worth. A split strap on a work boot is a different job from a full resole on a dress shoe. Use the table below as a starting point, then confirm with the shop or the mail-in service before you send anything.</p>
<table>
<tr><th>Job</th><th>Usually the better option</th></tr>
<tr><td>Strap or seam stitch</td><td>Cobbler, or skilled DIY with the right needle and thread</td></tr>
<tr><td>Heel tip or sole replacement</td><td>Cobbler; mail-in for routine pairs</td></tr>
<tr><td>Full resole</td><td>Cobbler with stitch-down or welt capability; mail-in for simple glueless soles</td></tr>
<tr><td>Leather crack or care</td><td>DIY care for surface issues; cobbler for structural cracks</td></tr>
<tr><td>Valuable or one-of-a-kind shoe</td><td>A reputable local cobbler with relevant experience</td></tr>
</table>

<h2>What a cobbler does well</h2>
<p>A cobbler can see the shoe from the inside and the outsole, check the construction, and tell you whether the repair is worth the cost. That matters on stitch-down shoes, welted shoes, and anything with a leather upper that must be matched. A good shop can also source a hard-to-find heel, sole, or strap.</p>
<p>Local work is useful when the shoe needs a fit check, a special order, or a repair that depends on how the shoe sits on your foot. You can watch the work, ask questions, and get the shoe back in days rather than weeks. The trade-off is price and availability, especially for busy shops.</p>
<p>Ask whether the shop repairs the brand you own. Some specialize in dress shoes, some in boots, and some only do resoling. A shop that sees your type of shoe every week is a better bet than a general repair counter.</p>

<h2>What mail-in services handle</h2>
<p>Mail-in services are useful for routine work: heel tips, sole replacement, strap repairs, and cleaning. You ship the pair in, they inspect it, and they send it back with the repair done. Many provide a photo or written estimate before work starts, which is the part you should insist on.</p>
<p>The appeal is price and access. A mail-in shop may have lower overhead than a local counter and can order parts from suppliers you cannot reach. The trade-offs are shipping both ways, a longer turnaround, and less ability to check the work in person.</p>
<p>Read the shipping terms carefully. Some services require the shoe to be clean and dry, some provide a box, and some will not accept a pair that is already badly damaged. Ask what happens if the repair cannot be done and whether you get the shoe back in its original condition.</p>

<h2>DIY repairs that make sense</h2>
<p>DIY is a good fit for cleaning, conditioning, replacing heel tips on some shoes, and simple strap or seam work when you have the right tools. It is also reasonable for a shoe you are willing to sacrifice if the repair fails. Expensive or sentimental shoes usually deserve a professional.</p>
<p>The biggest DIY mistakes are using the wrong adhesive, overtightening a stitch, and forcing a part that does not match. Solvent cement and contact cement are not interchangeable, and a stitch that is too tight can split leather. Practice on a scrap piece or a cheap shoe first.</p>
<p>Keep repairs reversible when you can. A glued repair is harder to undo than a stitch. If the shoe is valuable, a small experiment on the inside or the bottom can tell you whether the method will work before you commit.</p>

<h2>What to ask before you hand over your shoes</h2>
<ul>
<li>Can you fix this exact problem, or is replacement the better option?</li>
<li>What is the total, including diagnosis, shipping, and tax?</li>
<li>How long will it take, and what happens if the part is unavailable?</li>
<li>What warranty covers the repair, and what voids it?</li>
<li>Will you send photos or a written estimate before starting work?</li>
</ul>
<p>Get the answer in writing if the work is expensive. A phone estimate is useful, but a written estimate protects you when the scope changes. Ask for the return shipping cost and the expected delivery date in the same message.</p>

<h2>Turnaround, pricing, and shipping</h2>
<p>Routine heel tips and strap repairs can be quick. Full resoles and parts orders take longer, often one to three weeks or more. Many shops charge a diagnostic fee that may apply to the repair, and some price per item while others use a flat rate.</p>
<p>Mail-in adds shipping both ways and tracking, so compare the all-in cost, not just the repair line. A repair that looks cheaper before shipping can be more expensive once you add the return postage. Ask whether the estimate includes the return label.</p>
<p>Turnaround also depends on the shop's workload. A busy season can add days. If you need the shoes for an event, say so early. Some shops will hold the job or suggest a temporary fix, and a clear answer now is better than a surprise later.</p>

<h2>What footwear repair costs</h2>
<p>Prices vary by shoe type, construction, and region. The table below is a general range for a typical U.S. repair shop, and it is not a quote. Use it to compare estimates, not to choose a shop before you see the damage.</p>
<table>
<tr><th>Job</th><th>Typical range</th><th>What moves the price</th></tr>
<tr><td>Diagnostic or consultation</td><td>$25 to $75</td><td>Whether the fee applies to the repair</td></tr>
<tr><td>Heel tip replacement</td><td>$25 to $75</td><td>Heel type, material, and whether the sole must be separated</td></tr>
<tr><td>Full sole replacement</td><td>$40 to $150</td><td>Shoe construction, sole material, and access</td></tr>
<tr><td>Stitch-down or welt resole</td><td>$150 to $400</td><td>Brand, size, and whether the upper must be opened</td></tr>
<tr><td>Cemented sole replacement</td><td>$60 to $200</td><td>Adhesive, prep, and whether the upper is damaged</td></tr>
<tr><td>Strap or seam stitch</td><td>$30 to $120</td><td>Material, thread, and whether the strap is leather or synthetic</td></tr>
<tr><td>Zipper replacement</td><td>$40 to $150</td><td>Shoe type, access, and whether the lining must be opened</td></tr>
<tr><td>Lining replacement</td><td>$50 to $200</td><td>Size, material, and how much of the lining is gone</td></tr>
<tr><td>Buckle or closure repair</td><td>$25 to $100</td><td>Hardware type and whether a new part is needed</td></tr>
<tr><td>Leather crack or crevice treatment</td><td>$40 to $150</td><td>Depth, location, and whether the crack has gone through</td></tr>
<tr><td>Cleaning and conditioning</td><td>$20 to $75</td><td>Shake, polish, and whether leather or suede care is needed</td></tr>
<tr><td>Mail-in return shipping</td><td>$10 to $40</td><td>Size, distance, and whether the shop supplies a label</td></tr>
<tr><td>Out-of-state or international shipping</td><td>$25 to $100+</td><td>Destination, speed, and customs for international pairs</td></tr>
<tr><td>Emergency or rush turnaround</td><td>$25 to $100 extra</td><td>Deadline, workshop load, and whether the part is on order</td></tr>
<tr><td>Repair that becomes a replacement</td><td>Varies by shop</td><td>Whether the shop charges for diagnosis and disposal</td></tr>
</table>

<h2>Protect your shoes while they are in the shop</h2>
<ul>
<li>Photograph the damage and any existing wear before dropping them off.</li>
<li>Remove insoles or orthotics the shop does not need to work on.</li>
<li>Ask for a receipt with the work description and warranty terms.</li>
<li>Let damp or dirty shoes dry and clean first. Do not send wet footwear.</li>
<li>Keep the box and any paperwork until the repair is complete and checked.</li>
</ul>
<p>Photographs are useful if a dispute comes up later. They also help the shop understand what you are asking for. If the shoe has a known issue, describe it plainly instead of assuming the repair person will spot it.</p>

<h2>Warranties, red flags, and when to walk away</h2>
<p>A warranty should say what is covered, how long it lasts, and what voids it. A written warranty is better than a verbal promise. Ask whether the warranty covers the repair only or also the materials, and whether a return visit is included.</p>
<p>Red flags include a firm price before anyone has seen the shoe, refusal to provide a written estimate, no return address, and pressure to ship immediately. A shop that will not explain the job is not worth the risk, even if the price is low.</p>
<p>Walk away if the shop cannot fix the problem, if the estimate is far above the value of the shoe, or if the proposed repair would damage something the shop did not mention. A good shop will tell you when replacement is the better answer.</p>

<h2>When replacement is the better choice</h2>
<p>Repair can make sense on a shoe you wear often and value. It is a poor use of money when the upper is collapsing, the sole is separated over most of the bottom, or the repair would cost more than a comparable new pair. Calculate the repair against what the shoe is worth to you, not just its original price.</p>
<p>Some repairs are worth it because the shoe fits well or is hard to replace. Others are worth it because the repair keeps a pair in rotation. If you are unsure, ask for both numbers: the repair cost and the cost of a new equivalent shoe. That comparison usually makes the decision clear.</p>
""",
    "faqs": [
        ("Is a cobbler or mail-in cheaper?",
         "Mail-in is often cheaper for routine work, but add shipping and compare the all-in total. Complex work usually favors a local shop."),
        ("How long does footwear repair take?",
         "Routine repairs can take days. Resoles and special parts often take one to three weeks or more."),
        ("What warranty should I expect?",
         "Ask explicitly. Coverage and duration vary, and a written warranty is better than a verbal promise."),
        ("Can I repair an expensive shoe myself?",
         "Only simple, reversible work. Structural or stitched repairs usually need a cobbler to avoid making the shoe worse."),
    ],
    "before": "Get a written estimate and warranty terms before work starts. Clean and dry the shoes before shipping or bringing them in, and remove insoles the shop does not need. Do not send wet or moldy footwear. Stop if the shop will not explain the job or the estimate.",
    "cta_title": "Compare repair options before you send your shoes away",
    "cta_text": "Bring the shoe and the problem to a local cobbler, or compare a mail-in estimate. Ask what is covered, how long it takes, and what happens if the repair cannot be done.",
    "related": [
        ("How to Repair Shoes and Boots: Soles, Heels, and Seams", "page144_footwear-footwear-repair.html"),
        ("How to Repair Shoes and Boots: What a Cobbler Can Fix", "page150_footwear-footwear-repairs.html"),
        ("Shoe Repair Checklist: What to Check Before You Start", "page152_footwear-footwear-repair-checklist.html"),
        ("Footwear Repair Guide: A Project Plan for Soles, Seams, and More", "page156_footwear-footwear-repair-guide.html"),
        ("Footwear Repair Cost: What You Should Expect to Pay", "page158_footwear-footwear-repair-cost.html"),
    ],
})

if __name__ == "__main__":
    for p in PAGES:
        if not (50 <= len(p["title"]) <= 60):
            print("TITLE LENGTH", len(p["title"]), p["title"])
        if not (150 <= len(p["desc"]) <= 160):
            print("DESC LENGTH", len(p["desc"]), p["desc"])
        if "—" in p["body"] or "—" in p["title"] or "—" in p["desc"]:
            print("EM DASH IN", p["file"])
        for bad in ["leverage", "robust", "seamless", "utilize", "delve", "moreover", "furthermore"]:
            if bad in (p["body"] + p["title"] + p["desc"]).lower():
                print("AI WORD", bad, p["file"])
        path = os.path.join(CONTENT, p["file"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", path, "title", len(p["title"]), "desc", len(p["desc"]))
"""Batch 34: handyman, contractor, and home improvement planning guides."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page133_handyman-handyman.html",
    "url": "page133_handyman-handyman.html",
    "title": "Handyman: What They Do, What They Won't, and How to Hire",
    "desc": "A handyman handles small repairs, fixtures, and mounting work. See what the job covers, what needs a licensed trade, and what to ask before you book one.",
    "h1": "What a Handyman Will and Won't Take On",
    "crumb": "Handyman",
    "img": "img-handyman-tools.jpg",
    "alt": "A handyman's tool kit laid out on a garage floor with a drill, level, and screwdrivers",
    "answer": "A handyman is a generalist who takes on a list of small jobs around the house. The work is usually worth it when the tasks are scattered, the timeline is short, and the job does not need a licensed trade. The risk is scope creep and uninsured labor, so put the work in writing and check the insurance before anyone starts.",
    "body": """
<h2>What a handyman handles</h2>
<p>A handyman is a generalist. The work is usually small, scattered, and spread around the house rather than confined to one system. Typical jobs include hanging cabinets, shelves, and wall art; patching small drywall holes and cracks; caulking a tub, shower, or window; adjusting a sticking door or a loose hinge; replacing a faucet, a sink top, or a like-for-like light fixture; assembling furniture; repairing trim and baseboards; and fixing a screen door or a loose gate.</p>
<p>The common thread is that the job is short, the tools are ordinary, and a mistake is usually visible and fixable. A handyman who can carry a drill, a level, a caulk gun, and a box of screws can finish a morning of small repairs that would otherwise take you a week of evenings.</p>
<p>Some handymen specialize. One may focus on exterior work, another on older homes, another on setups before an event. Ask what they do most often and where their experience is thin. A generalist who has hung fifty doors is not automatically the right person for a structural opening, no matter how capable they look.</p>

<h2>Where the line sits</h2>
<p>Work that needs a license or a permit is a different job. Gas lines and gas appliances, new circuits or a panel upgrade, structural changes such as removing a beam or opening a wall between rooms, roofing, and anything that may contain asbestos or lead generally require a licensed trade and, in most places, a permit. A handyman may hold a license that covers some of this, but the license and the scope have to match the work.</p>
<p>Rules vary by city and county. Some places let a handyman pull a permit for minor work; others require a licensed contractor. Call the building department and ask what applies to your specific job before you book anyone. The answer changes the price and the risk, and it is better to learn it before work starts than after a wall comes down.</p>
<p>Rental properties add another layer. The landlord usually owns the repair obligation, and doing work without permission can create a dispute. If you rent, get the approval in writing and keep the scope with your lease records.</p>

<h2>Scope the job before you call</h2>
<p>A vague request produces a vague price. "Fix the kitchen" could mean a caulk job, a new cabinet, or a plumbing repair. Write down what you want, where it is, and what done looks like. Take photos from a few angles. Measure the opening, the outlet, or the cabinet if the job involves a replacement.</p>
<p>Decide a few things in advance: whether you are supplying materials, how many trips the work needs, who moves the furniture, and where the debris goes. If you are buying the part, bring it to the job and tell the worker before the estimate, because the price depends on whether they have to source it.</p>
<p>Separate the small jobs. Three unrelated repairs in one visit usually cost less than three separate calls, but only if the worker can bundle the travel. Ask for one price for the whole list, or a price per item, and pick the format you prefer.</p>

<h2>What to ask before you book</h2>
<ul>
<li>Are you licensed or insured for this work, and can you send the certificate?</li>
<li>Will you do the work yourself, or bring a helper or a subcontractor?</li>
<li>What exactly is included, and what is not?</li>
<li>Do you pull the permit, or do I need to?</li>
<li>What is the payment schedule, and what triggers each payment?</li>
<li>What happens if you open a wall and find water damage or rot?</li>
<li>How long do you expect, and what happens if you run behind?</li>
<li>What warranty covers the labor, and how long does it last?</li>
</ul>
<p>Ask for the insurance certificate and check the dates and the limits. General liability covers damage to your property. Workers coverage covers the worker's own injuries if someone is hurt on your job. A certificate that expired last year is not coverage, and a policy with a low limit may not cover a larger loss.</p>

<h2>Hourly, flat, or a mix</h2>
<p>Flat pricing works well when the job is well defined. Replacing a faucet or hanging a shelf has a known amount of work, and a fixed price gives you something to compare. Hourly pricing makes sense when the scope is unclear, because you are paying for time rather than guessing at a result.</p>
<p>Ask about the minimum call-out charge, the travel time, and whether the price changes after the first visit. A one-hour minimum on a twenty-minute job is normal. It is also worth knowing whether the worker charges for driving between jobs and whether that is included in the estimate.</p>
<p>Materials are where quotes drift. If the handyman supplies the parts, ask whether the price includes the part, tax, and delivery, and ask for receipts. If you supply them, confirm that the labor price does not quietly assume different materials. A faucet you buy yourself may not fit the rough opening the worker expected.</p>

<h2>Comparing two or three quotes</h2>
<p>Get more than one price when the job is worth the time. Use the same written scope with each person, so the numbers describe the same work. A low bid with no included prep, no disposal, and no warranty is not a low price for the job you want.</p>
<p>Compare the items, not just the total. One quote may include patching and paint while another stops at the hole. One may remove and haul away the old cabinet. One may include a permit fee and the other may not. A price that is $150 higher and includes the cleanup is often the better buy.</p>
<p>Be wary of a quote that is far below the others with no explanation. It may reflect a real economy of scale, or it may leave out work that appears later as an add-on. Ask what is excluded and why the price is lower.</p>

<h2>Red flags</h2>
<ul>
<li>A large deposit before any work starts, especially cash only</li>
<li>No local address, no business name, or no way to reach them after hours</li>
<li>Refusal to provide an insurance certificate</li>
<li>A verbal agreement with no written scope or price</li>
<li>Pressure to sign the same day or to skip the estimate</li>
<li>No license number when the work requires one</li>
<li>A price far below the other quotes with no explanation</li>
<li>Unwillingness to let you meet the helper or see the work area</li>
</ul>
<p>None of these is proof of a problem on its own. A new worker may not have a website, and a careful small operator may ask for a deposit for materials. The pattern matters. A worker who is clear about the scope, the insurance, and the payment schedule is usually easier to deal with than one who is vague about all three.</p>

<h2>Protecting yourself while the work happens</h2>
<p>Pay by check or card when you can. Both leave a record, and a card gives you a dispute path if the work is not done. Keep the receipt and the written scope together. Do not pay the full amount before the work is finished.</p>
<p>If the job is large, hold back a final payment until you have walked the work and confirmed it is done. Put the holdback amount and the reason in the agreement. A short final walk is easier when you know what you are looking for, so take photos before and after.</p>
<p>When the work is done, test it. Run the water, operate the door, plug in the fixture, and look at the seams and the caulk line. Small problems are easier to fix while the worker still has the tools and the reason to return. Put any complaint in writing the same week, with the date and the specific issue.</p>

<h2>When to hire a trade instead</h2>
<p>A handyman is the wrong tool for gas, major electrical, structural, and roofing work. Those jobs carry real safety and code consequences, and a handyman who is not licensed for them may not have the insurance to cover the damage. The handyman can still coordinate the job, book the trade, and handle the small repairs around the work.</p>
<p>The same applies when the job is large but simple in nature. A whole bathroom remodel is not a handyman project, even if each individual task looks small. The trade-offs are permits, inspections, and the sequence of work. A contractor or a licensed trade should carry that responsibility.</p>
<p>Ask the question that separates the two: what license covers this exact work, and who pulls the permit? If the answer is vague, get a second opinion before money changes hands.</p>
""",
    "before": "Confirm the license and insurance for the exact work, put the scope and payment schedule in writing, and ask who pulls the permit. Keep the receipt, hold back a final payment until the work is checked, and put any problem in writing the same week.",
    "faqs": [
        ("Does a handyman need a license?", "It depends on the state and the job. Many places allow a handyman to do small repairs without a license, but work that needs a permit, gas work, or major electrical often does not. Ask the local building department and ask the worker for a number. If the job requires a license, an unlicensed handyman is not a cheaper option. It is a liability."),
        ("Should I pay a handyman upfront?", "A small deposit for materials is normal. A large payment before work starts is not. Pay by check or card when possible, keep the receipts, and hold back a final payment until you have seen the work."),
        ("How much does a handyman cost?", "It depends on the job, the area, and whether the price is hourly or flat. Small jobs often carry a minimum call-out charge. Ask for a written estimate that lists what is included and what is not, and compare the scope, not only the number."),
        ("What should I do if the work is not right?", "Put the problem in writing as soon as you notice it, with photos and the date. Give the worker a chance to fix it. If they will not, check the contract and any warranty, and contact your state licensing or consumer protection office when the work required a license."),
    ],
    "cta_title": "Plan the next small job",
    "cta_text": "Browse more home guides, or use these checks when you decide whether a handyman can handle the work or a licensed trade should.",
    "related": [
        ("Plan a Home Repair Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Repair a Wobbly Railing: Posts, Brackets, and Boards", "page114_railing-railing-repair.html"),
        ("How to Repair Siding", "page108_siding-siding-repairs.html"),
        ("Repair a Water Heater: Symptoms, Checks, and Replacement", "page61_hvac-water-heater-repair.html"),
        ("Repair a Deck: Boards, Fasteners, and Structure", "page128_deck-deck-repairs.html"),
    ],
})

PAGES.append({
    "file": "page140_contractors-contractors.html",
    "url": "page140_contractors-contractors.html",
    "title": "Contractor: Licensing, Scope, and How to Get a Fair Bid",
    "desc": "A contractor handles work that needs permits and trades. Learn how licensing works, what a fair bid should include, and how to pay without getting burned.",
    "h1": "Hiring a Contractor Without Getting the Scope Wrong",
    "crumb": "Contractors",
    "img": "img-contractor.jpg",
    "alt": "A contractor measuring a doorway in a room with sawhorses and paint cans",
    "answer": "A contractor is the person who takes responsibility for a larger job, the permit, and the trades on site. The value is in the written scope and the payment schedule, not the headline price. Get the license, the insurance, and the change-order rules in writing before work begins.",
    "body": """
<h2>What a contractor does that a handyman does not</h2>
<p>A contractor takes on work that is too large or too regulated for a list of small repairs. That can be a bathroom remodel, a kitchen, a roof replacement, an addition, a flooring job, or a mechanical repair that needs a trade license. The contractor is responsible for the overall schedule, the crew or subs, the permit, and the finished work.</p>
<p>The license and the insurance are the reason to hire one for this work. A contractor carries coverage for the job and is accountable when something goes wrong. A handyman may be perfectly capable of a small repair, but a project with a permit, a structural change, or several trades needs someone who can answer for the whole thing.</p>
<p>Not every contractor is the same. Some are generalists who supervise a crew. Others specialize in one trade and bring in help. Some are small operators who do most of the work themselves and use subs for the specialty parts. Ask who will actually be on site, not just who will answer the phone.</p>

<h2>Check the license and the insurance first</h2>
<p>Ask for the license number and the name on the policy. Then verify both with the state or local licensing board and the insurance company, not just with the paper the worker hands you. A certificate can be genuine and still expired, and a license can be active for one class of work and not another.</p>
<p>General liability covers damage to your property. Workers coverage covers the workers if someone is hurt on your job. If the contractor uses subs, ask whether their insurance is on the policy or whether they are covered under the contractor's. A subcontractor who is not covered can leave you exposed when an injury or a claim happens.</p>
<p>Ask for a certificate that lists your address as the additional insured where your state allows it. Keep a copy with the contract. If the coverage lapses during the job, that is a problem worth stopping to discuss, not something to discover at the end.</p>

<h2>Get a scope, not a price</h2>
<p>A fair bid starts with a fair scope. Ask every bidder to describe the same work: what will be removed, what will be installed, what materials are included, who supplies them, and what happens to the debris. A price without that list is just a number.</p>
<p>Pay attention to allowances. A tile allowance or a fixture allowance is an estimate, not a final cost. If the actual tile costs more, the contract should say how the difference is handled. The same applies to paint, carpet, and cabinets. An allowance that is too low becomes a change order before the project is halfway done.</p>
<p>Ask what is excluded. Demolition, hauling, permit fees, inspections, temporary protection, and repairs hidden behind new work are common exclusions. A bid that excludes them is not wrong, but you need to know before you compare it with a bid that includes them.</p>

<h2>Read the contract before you sign</h2>
<p>The contract should state the scope, the materials, the start and finish dates, the payment schedule, and the process for changes. It should say who pulls the permit and who is responsible for inspections. It should include the warranty for labor and parts, and the process for handling a problem.</p>
<p>Payment terms matter more than many owners expect. A large down payment is a risk, especially on a new contractor with no track record. A schedule tied to completed work, with a final payment held until the job is inspected, is safer. Check your state rules on deposits and on how much can be collected up front.</p>
<p>Look for the change-order section. It should say how a change is requested, priced, and approved, and that no work starts on a change until you sign it. Without that clause, a small discovery can turn into a large bill that was never agreed to.</p>
<p>Ask about lien rights and final documentation. A contractor who has been paid by a supplier or a sub may need to provide a lien waiver before the final payment. That paperwork protects you from a second claim for work you already paid for.</p>

<h2>Pay as the work progresses</h2>
<p>A payment schedule should follow the work, not the calendar. A common structure is a deposit for materials, a payment at a milestone such as rough-in or decking, a payment before closing, and a final payment after inspection. The exact structure varies by project and by state.</p>
<p>Tie each payment to something you can see. After the drywall is hung, after the tile is set, after the roof is covered and inspected. Avoid a schedule that pays the full amount before the work is finished. Keep receipts for every payment and note what each one covers.</p>
<p>Do not pay cash without a receipt, and do not pay the full contract price early. If a contractor asks for the whole amount up front, ask why. A legitimate business needs cash flow, but a request for the entire price before work starts is a risk you do not need to take.</p>

<h2>Change orders are where budgets move</h2>
<p>A change order is a written agreement to change the scope, the price, or the schedule. It should state what is being added or removed, the cost, the effect on the finish date, and any impact on the design. Ask for it before the work starts, not after the worker has already done it.</p>
<p>Some changes are unavoidable. Water damage, rot, and code corrections show up once the wall is open. A good contractor will call you with options and a price, not keep working and bill you later. You can accept, negotiate, or ask for an alternative. Silence is not approval.</p>
<p>Keep a running list of changes and the amount of each. At the end, compare the original contract, the change orders, and the final invoice. If the numbers do not line up, ask for an explanation in writing before you release the final payment.</p>

<h2>Permits, inspections, and the sequence of work</h2>
<p>The contractor usually pulls the permit for contractor work, but confirm it in the contract. A permit is not paperwork for its own sake. It triggers inspections, and those inspections are how the work gets checked before walls close and floors finish.</p>
<p>Ask who is responsible for each inspection and what happens if one fails. A failed inspection is normal sometimes, but the schedule and the cost of fixing it should be clear. If the contractor says a permit is not needed, ask which office and which code provision they are relying on.</p>
<p>The sequence matters as much as the price. Rough work comes before finishes. Electrical and plumbing usually come before drywall. A project that skips a step to save time often costs more later, when the problem is hidden. Ask for the order of work and the point at which you will be allowed to see each stage.</p>

<h2>Red flags in a contractor bid</h2>
<ul>
<li>A large deposit requested before any work or before a written contract</li>
<li>No license number or a license that does not cover the work</li>
<li>No insurance certificate, or a policy that expired before the job</li>
<li>A price with no scope, no materials list, and no exclusions</li>
<li>Pressure to sign the same day or to skip the inspection</li>
<li>A local address that does not match the business, or no way to verify the work</li>
<li>Unwillingness to put the change-order process in writing</li>
<li>A schedule with no allowance for inspections or permits</li>
</ul>
<p>One red flag is worth a question. Several together are worth walking away. The cheapest bid is often the one that leaves the most work out of the contract, and the cost of finding that out later is usually higher than the difference you saved.</p>

<h2>Wrapping up the job</h2>
<p>Before the final payment, walk the work with the contractor. Make a list of what is not right, in order, and ask for it to be completed. That list is the punch list. A small amount of touch-up paint or a loose trim piece is normal; structural or safety issues are not something to accept and hope resolves.</p>
<p>Confirm the final inspection passed and that the permit is closed. Ask for the warranty documents, the license and insurance paperwork, and any lien waivers. Keep them with your home records. If the project involved a remodel, a copy of the contract and the change orders is useful when you sell or when a problem appears later.</p>
<p>If a problem appears after the work is done, contact the contractor in writing right away. The warranty period is the time to use it. A prompt, specific note with photos is more effective than a complaint that arrives months later after the crew has moved on.</p>
""",
    "before": "Verify the license and insurance, put the scope and payment schedule in writing, agree how changes are priced, and confirm who pulls the permit. Hold a final payment until the job is inspected and the punch list is done.",
    "faqs": [
        ("What is the difference between a handyman and a contractor?", "The term varies by state, but a contractor usually holds the license for larger work and is responsible for permits and trades. A handyman typically handles smaller, scattered jobs. Ask what license covers the exact work, not just the label."),
        ("How much should I put down?", "A deposit is normal, but a large upfront payment is a risk. Many owners use a schedule tied to completed work, with a final payment held until the job is inspected and the punch list is done. Check your state rules on deposits."),
        ("What should be in a written contract?", "The scope, materials, start and finish dates, payment schedule, change-order process, permit responsibility, insurance, warranty, and what happens if the work is delayed or stops. A contract that does not say what is not included is not a contract."),
        ("Who pulls the permits?", "The contractor usually does for contractor work, but confirm it in writing. A permit protects you because it triggers inspections. If the contractor says a permit is not needed, ask which office and which code provision they are relying on."),
    ],
    "cta_title": "Compare contractor options",
    "cta_text": "Browse more home guides, or use these checks when you are ready to ask for bids on a larger job.",
    "related": [
        ("Plan a Home Repair Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("How to Repair Siding", "page108_siding-siding-repairs.html"),
        ("Repair a Chimney: Masonry, Cap, and Crown", "page308_chimney-chimney-repairs.html"),
        ("Repair a Pool: Leaks, Equipment, and Surface", "page60_pool-pool-repairs.html"),
        ("Repair a Deck: Boards, Fasteners, and Structure", "page128_deck-deck-repairs.html"),
    ],
})

PAGES.append({
    "file": "page134_home-improvement-home-improvement.html",
    "url": "page134_home-improvement-home-improvement.html",
    "title": "Home Improvement: Plan the Job Before You Buy Anything",
    "desc": "Plan a home improvement project before you spend. Define the problem, set a budget, check permits, sequence the work, and know when to hire out a pro.",
    "h1": "How to Plan a Home Improvement Project",
    "crumb": "Home Improvement",
    "img": "img-home-improvement.jpg",
    "alt": "An open wall with framing exposed during a home renovation",
    "answer": "A home improvement project goes wrong when the scope is defined by a shopping list instead of a problem. Decide what the house should do, set a budget with room for the unknown, and check permits before you order anything. Then sequence the work so you are not paying twice for the same wall.",
    "body": """
<h2>Start with the problem, not the project</h2>
<p>"New kitchen" is a project. "The cabinets no longer fit the appliances and the counter is worn to the form" is a problem. The second version tells you what has to change and what does not. Start there, and write down what you want the room or house to do after the work.</p>
<p>Be specific about the outcome. More storage, better light, a barrier between the kitchen and the living area, a room that works for a home office, or a repair that stops a leak. A clear outcome keeps the scope from growing every time someone walks by with an idea.</p>
<p>Separate the must-haves from the nice-to-haves. The must-haves are the reason for the work. The nice-to-haves are what turn a $4,000 job into a $12,000 job. Decide now, while the decision is still simple, which list you are working from.</p>

<h2>Set a budget with a real contingency</h2>
<p>Add up materials, labor, permits, delivery, and the tools you do not own. Then add a contingency. A common rule of thumb is ten to twenty percent of the total, and more for an older house or a project that involves opening walls. The contingency is not padding. It is the part of the budget for the hidden problem.</p>
<p>Know where the money comes from and when. A project that spans several months may need a reserve for a second phase, a repair that shows up later, or a cost overrun that is not your fault. Do not spend the last dollar before the work is finished.</p>
<p>Track spending as you go. A simple list with the date, the item, the amount, and who paid is enough. It makes the final review easier and it shows you early if the project is drifting. A drift that you catch at ten percent is a conversation. The same drift caught at ninety percent is a crisis.</p>

<h2>Check permits, HOA rules, and resale limits early</h2>
<p>Call the building department before you buy materials. Some work needs a permit, some does not, and the answer depends on the job and the location. Structural changes, new electrical or plumbing, roofing, and additions usually require one. Painting or replacing a fixture like for like often does not, but local rules differ.</p>
<p>If you belong to a homeowners association, read the rules before the work starts. Exterior changes, colors, materials, and even the type of fence may need approval. Getting a permit and missing an HOA requirement can mean tearing out work that passed the building department.</p>
<p>Think about resale. A project that is highly personal to you may not return the same value. A new roof or a repaired foundation is a practical investment. A painted accent wall may be fine and still not pay for itself. Decide what you are buying for your own use and what you expect to recover.</p>

<h2>Measure twice and buy once</h2>
<p>Measure the space, the opening, and the existing work. Take a photo with a tape measure in frame so the scale is clear. For cabinets, counters, and flooring, measure more than once and check the diagonal on rectangular spaces. A wall that is not square will show up in the first cut.</p>
<p>Order long and confirm the return policy. Most materials allow some returns, but not all, and not without a restocking fee. Buy a little extra for cuts and mistakes, especially with tile, flooring, and paint. Let paint cure and check the batch number if you are matching an existing color.</p>
<p>Check the delivery and access plan before the truck arrives. A wide load may need a clear path, a parking spot, or a cut tree. If the material will sit in a garage or a yard, decide how it will be protected from rain and temperature. Some materials should not be stored in a shed for weeks.</p>

<h2>Do the work yourself or hire it out</h2>
<p>The split depends on the risk, not on the size of the job. Painting, landscaping, and many small repairs are common DIY jobs. Gas lines, major electrical, structural work, and anything that needs a permit usually belongs with a licensed trade. A useful test is what happens if the hidden work is wrong.</p>
<p>Hiring out does not mean doing nothing. You can supply materials, clear the area, make decisions, and handle the cleanup while the trade does the skilled work. You can also hire a handyman for the small jobs around a larger project, as long as the licensed work stays with the licensed trade.</p>
<p>Compare the total, not just the labor. A DIY job that requires tools you must buy, a permit you did not know about, and a second attempt at the same wall is not cheaper. Count your time at a real rate, including the evenings and weekends the project will take.</p>

<h2>Sequence the work so nothing gets torn up twice</h2>
<p>Work from the outside in and from the rough to the finish. Demo first, then the rough trades, then inspections, then insulation and drywall, then trim and paint, then the floor, then the fixtures. Changing that order means opening the wall again.</p>
<p>Think about what lives behind each surface. New electrical may need a stud bay. A new drain may need access to a slope. A flooring choice may depend on whether the subfloor is ready. Map the dependencies before the first demo, not after the first mistake.</p>
<p>Plan the days when the house is not normal. Dust, noise, no water, no power, and a blocked driveway are part of many projects. Tell the people who live there, and if you rent, tell the landlord. A short written schedule with the key dates reduces the surprise for everyone.</p>

<h2>Tools, waste, and the cleanup you will forget</h2>
<p>Rent what you will use once. A tile saw, a wall dryer, or a specialty lift is often cheaper to rent than to buy. Buy the tools you will use again, and borrow the rest. Check that a borrowed tool has the right bits, blades, or settings before you rely on it.</p>
<p>Plan for waste. Old materials, packaging, and debris need a place to go. Check the rules for disposal in your area, especially for treated wood, paint, and insulation. Do not burn materials that should not be burned. If you hire a crew, confirm that debris removal is included.</p>
<p>Keep the work area safe and ventilated. Shut off the right utilities, test wires before you touch them, and keep a fire extinguisher nearby when you cut or solder. Work with a helper on anything high, and stop if the job needs gas, major electrical, or structural work.</p>

<h2>Common cost killers</h2>
<ul>
<li>Scope that grows after the work starts</li>
<li>A contingency that is too small for an older house</li>
<li>Materials ordered without measuring the space</li>
<li>Skipping an inspection or a permit to save time</li>
<li>Doing the rough work before the hidden problems are found</li>
<li>Buying the finish before the structure is settled</li>
<li>Not accounting for disposal, delivery, or repair of existing work</li>
</ul>
<p>Each of these has a fix that costs less than the problem. Measure more. Ask more. Write the change down. The project is usually won or lost in the planning, not in the last week.</p>

<h2>When to stop and call someone</h2>
<p>Stop and call a licensed trade when the work involves gas, a panel upgrade, a structural opening, a roof above easy reach, or a material that may contain asbestos or lead. Stop when a mistake could flood the house, start a fire, or change how a load bears. Stop when you cannot explain what you are looking at.</p>
<p>Asking for help early is not a failure of the project. It is the same judgment as measuring twice. The cost of a small consultation is usually much lower than the cost of undoing a bad repair, and it gives you a clearer picture of what to hire and what to keep.</p>
""",
    "before": "Define the finished result, measure the space, check permits and HOA rules, and make a materials list. Shut off the utilities that could be affected, and stop if the job needs gas, major electrical, structural work, or a permit you do not have.",
    "faqs": [
        ("How do I know what a project will cost?", "Get itemized quotes from two or three people who saw the same scope, and add a contingency. A number without a scope is not a quote. Materials, labor, permits, disposal, and repairs hidden behind the finished work all belong in the total."),
        ("Can I do the work myself and hire out the rest?", "Often, yes. Painting, landscaping, and many small repairs are common DIY jobs. Gas, major electrical, structural work, and anything that needs a permit usually belongs with a licensed trade. Split the job so the risky parts are not on you."),
        ("Do I need a permit for a small project?", "Sometimes. Permits are usually required for structural changes, new electrical or plumbing, roofing, and additions. Painting or replacing a fixture like for like often does not need one, but local rules differ. Call the building department before you buy materials."),
        ("What should I do before a contractor starts?", "Confirm the license and insurance, put the scope and payment schedule in writing, agree on how changes are priced, and make sure the permit is in the contract. Clear the work area, decide who moves furniture, and set a start date that accounts for your schedule."),
    ],
    "cta_title": "Start with a plan",
    "cta_text": "Browse more home guides, or use these steps when you are deciding what to tackle, what to hire, and in what order.",
    "related": [
        ("Plan a Home Repair Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("How to Paint a Room", "page14-paint.html"),
        ("How to Repair Siding", "page102_siding-siding-repair.html"),
        ("Lawn Care: A Simple Seasonal Plan", "page11-lawn.html"),
        ("Build a Raised Garden Bed", "page19-garden-bed.html"),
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
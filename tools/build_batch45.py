"""Batch 45: local repair service, contractor repair cost, and getting help with home repairs."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page111_repair-service-repair-service-near-me.html",
    "url": "page111_repair-service-repair-service-near-me.html",
    "title": "Local Repair Service: How to Choose a Pro Near You",
    "desc": "Compare local repair service options, check licensing and insurance, read a quote, and know what a fair diagnostic and warranty look like before you approve it.",
    "h1": "Local Repair Service: How to Choose a Pro Near You",
    "crumb": "Repair Services",
    "img": "img-home-services.jpg",
    "alt": "A homeowner reviewing a repair estimate with a local service provider at a kitchen table",
    "answer": "A local repair service handles fixes for appliances, electronics, and home systems. Choosing the right provider means checking licensing, pricing, and warranty. This guide covers how to evaluate repair services and what to expect from a professional visit.",
    "body": """
<h2>Know what kind of help you are buying</h2>
<p>Repair service is a broad label. Some companies fix appliances, some handle electronics, some do drywall and carpentry, and some will touch anything you point at. The label tells you little. Write down the job in one sentence, name the item or room, and say what is not working. A service that fixes washing machines should not be your first call for a stuck window.</p>
<p>Match the work to the trade. Appliance repair, electronics repair, handyman services, and licensed trades such as plumbing, electrical, and HVAC are different jobs with different training and licensing rules. A general repair service may handle a cabinet door or a drywall patch. It may not be licensed to change an outlet or repair a gas line. Ask what the specific job requires before you book.</p>

<h2>Check credentials, insurance, and local history</h2>
<p>Ask for the company's license number and the license type that covers your job. Ask for a certificate of insurance and confirm that it covers the work you are hiring, not just general liability. A policy with a clear limit is better than a one-page promise. If the company will not provide a number or a certificate, treat that as a reason to keep looking.</p>
<p>Check how long the company has served Knoxville and whether the people coming to your home are employees or subcontractors. Read reviews for the job you have, not the overall rating. Look for repeated comments about the same problem, such as missed appointments or unclear invoices. A few recent repairs similar to yours are a better sign than a perfect average built mostly on one type of work.</p>

<h2>Get quotes that compare</h2>
<p>Ask for a written estimate before work starts. A useful estimate names the problem, the proposed fix, the parts, the labor, the diagnostic fee, and the total. It should say whether the diagnostic is applied to the repair and what happens if the job turns out to be larger. A phone quote is fine for a small, well-known job. For anything involving a wall, a floor, or a removed appliance, ask for a written scope.</p>
<p>Get two or three quotes when the job is large. Compare the scope, not just the number. The lowest bid may skip a needed part, use a cheaper material, or leave cleanup and testing out. Ask each company what it would do differently and why. If one quote is far below the others, ask what is not included. If a company will not put the scope in writing, treat that as a warning.</p>

<h2>What the visit should include</h2>
<p>A good visit starts with a diagnosis and ends with a test. The technician should explain what was wrong, what was done, what parts were used, and how to tell if the fix worked. Ask for the old parts if you are replacing something, or at least a photo. Confirm who cleans up and who tests the system before payment.</p>
<p>Ask about the warranty before work begins. It should cover parts and labor, state how long it lasts, and explain what voids it. Keep the receipt and the invoice. If the work is done under a home warranty or a protection plan, confirm in writing that the company is an approved provider and that the plan will pay.</p>

<h2>What a repair service costs</h2>
<table>
<thead><tr><th>Service or job</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Diagnostic visit, applied to repair</td><td>$50-$150</td></tr>
<tr><td>Small part replacement</td><td>$100-$300</td></tr>
<tr><td>Appliance repair visit</td><td>$100-$300</td></tr>
<tr><td>Electronics repair, device included</td><td>$75-$400</td></tr>
<tr><td>Drywall patch or small carpentry</td><td>$200-$600</td></tr>
<tr><td>Fixture swap, installed</td><td>$250-$700</td></tr>
<tr><td>Full appliance replacement, installed</td><td>$500-$1,500</td></tr>
<tr><td>After-hours call-out</td><td>$150-$400</td></tr>
</tbody>
</table>
<p>Diagnostic fees are often $50-$150 and may be applied to the repair if you proceed. Small part replacements are usually cheaper than a full teardown. Labor rates vary by trade and by how much access the job needs. A repair that requires a wall opened, an appliance removed, or a permit is a different price than a same-day adjustment. Use the ranges to plan a budget, not to set a winning bid.</p>

<h2>When to hire a licensed pro instead</h2>
<p>Call a licensed plumber, electrician, or HVAC technician for work involving gas, live wiring, structural changes, or a hidden leak. Call the city or county if a permit is required. A repair service can coordinate the work, but it should not substitute for the license the job requires. If the company suggests skipping a permit or working without insurance, walk away.</p>
<p>If the quote is much higher than expected, ask for an itemized breakdown and a second opinion before approving work. A diagnostic is not a commitment. If the technician cannot explain the problem in plain language or will not put the scope in writing, walk away. A good repair service would rather explain the work than surprise you with a larger bill.</p>
""",
    "before": "Confirm the company is licensed for the job, carries liability insurance, and can show a certificate before work starts. Get the scope and price in writing, and ask what happens if the repair is larger than expected. Do not allow work on gas, live electrical, or structural issues without the proper license and permit.",
    "faqs": [
        ("What does a local repair service actually do?", "It handles a range of household fixes, from appliance and electronics repairs to small carpentry, drywall, and fixture work. The exact scope depends on the company and the license behind it. Ask for the specific job to be confirmed before booking."),
        ("How much should a diagnostic cost?", "Many companies charge $50-$150 to inspect and diagnose, and some apply that fee to the repair if you go ahead. Ask whether the fee is separate, how long the visit takes, and what the quote includes."),
        ("Should I get a written quote before work starts?", "Yes, for anything beyond a small, same-day adjustment. A written quote should list the problem, the proposed fix, parts, labor, the diagnostic fee, and the total. It should also say what triggers a change in price."),
        ("What happens if the repair fails soon after?", "Ask about the warranty in writing before you approve the work. A clear warranty covers parts and labor for a set period and explains what voids it. Keep the invoice and report the problem right away if the same fault returns."),
    ],
    "cta_title": "Get the scope and the license number in writing",
    "cta_text": "Describe the problem, ask what type of help the job needs, and request a written estimate with parts, labor, the diagnostic fee, and the warranty. If the work involves gas, wiring, or structure, confirm the right license before anyone starts.",
    "related": [
        ("Repair Service: How to Hire Someone for a Home Repair", "page109_repair-service-repair-service-providers.html"),
        ("Handyman Services Near Me: What to Ask and How to Hire", "page116_handyman-services-handyman-near-me.html"),
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
        ("Contractor: Licensing, Scope, and How to Get a Fair Bid", "page140_contractors-contractors.html"),
        ("Local Plumbing Repair: How to Hire a Plumber and Plan a Job", "page104_plumbing-repair-plumbing-repair-near-me.html"),
    ],
})

PAGES.append({
    "file": "page148_contractors-contractor-cost.html",
    "url": "page148_contractors-contractor-cost.html",
    "title": "How Much Does Contractor Repair Cost in 2026? (Real Ranges)",
    "desc": "Typical contractor repair costs for home jobs, what drives the price, how estimates are built, and how to compare bids without choosing the cheapest number.",
    "h1": "How Much Does Contractor Repair Cost in 2026?",
    "crumb": "Contractors",
    "img": "img-contractor.jpg",
    "alt": "A contractor measuring a doorway before giving a homeowner a repair estimate",
    "answer": "Contractor repair costs depend on the trade, the access, the parts, and whether the job needs a permit. Small adjustments are cheap. Wall, floor, and system work is not. This guide gives typical ranges for common home repairs, explains how an estimate is built, and shows how to compare bids without chasing the lowest number.",
    "body": """
<h2>What drives the price</h2>
<p>Three things move the number more than the company's reputation: access, parts, and permitting. A repair that is easy to reach costs less than the same repair behind drywall, under a floor, or inside a cabinet. New parts cost more than repaired ones, and branded parts cost more than compatible ones. A permit and inspection add a fee and sometimes a second visit.</p>
<p>Labor is usually the largest line. A handyman may bill by the hour, while a trade company may charge a flat visit fee plus labor and parts. Ask which model you are paying for. A flat rate can be better for a small job and worse for a job that grows. An hourly rate is easier to control if the scope is clear and you can watch the clock.</p>

<h2>Typical contractor repair costs</h2>
<table>
<thead><tr><th>Job or repair</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Small adjustment or part swap</td><td>$75-$250</td></tr>
<tr><td>Faucet or fixture replacement, installed</td><td>$200-$600</td></tr>
<tr><td>Toilet replacement, installed</td><td>$250-$800</td></tr>
<tr><td>Drywall patch or repair</td><td>$200-$600</td></tr>
<tr><td>Door adjustment or hinge repair</td><td>$150-$450</td></tr>
<tr><td>Appliance repair visit</td><td>$100-$300</td></tr>
<tr><td>Cabinet door or drawer repair</td><td>$150-$500</td></tr>
<tr><td>Major repair (window, flooring, water heater)</td><td>$500-$2,500</td></tr>
</tbody>
</table>
<p>These are planning ranges, not a quote. Access, materials, and local rates move the number. A repair that needs a permit, a second visit, or a removal and reinstall sits at the top of the range. Use the table to set expectations, then ask for a written estimate that names the work and the parts.</p>

<h2>How an estimate is put together</h2>
<p>A written estimate usually breaks the job into diagnosis, labor, parts, and fees. The diagnostic visit may be separate or applied to the repair. Parts may be quoted with or without tax and delivery. Ask whether the price includes cleanup, disposal, and testing. If the answer is no, add those costs to your comparison.</p>
<p>Ask whether the quote is firm or an estimate. A firm price holds for a stated period and a defined scope. An estimate can change if the condition is different once the wall or floor opens. A good contractor will tell you which one it is and what would trigger a change. If the answer is vague, ask for a range and the conditions behind it.</p>

<h2>How to compare bids</h2>
<p>Compare the scope first, the price second. Two quotes for different work are not a competition. Check that each bid covers the same items: the same parts, the same access, the same cleanup, and the same warranty. A lower price with missing items is not a lower total.</p>
<p>Ask each contractor what it would do differently and why. A bidder who explains the tradeoffs is easier to trust than one who only repeats the number. If a bid is far below the others, ask what is not included before you assume it is a bargain. If a bid is far above, ask for a breakdown and a second opinion.</p>

<h2>Where costs move the most</h2>
<p>Access and time of day matter. After-hours calls, emergency visits, and work in a finished room often cost more. Permit work adds a fee and a schedule. A repair that requires removing a countertop, a furnace, or a water heater needs more labor and more care. A simple adjustment can be a fraction of the cost of a replacement, but only if the problem is the adjustment and not the part.</p>
<p>Material quality changes the price and the lifespan. A cheaper part may save money now and cost more to replace. Ask what material is being used and why. For structural, electrical, gas, or plumbing work, use a licensed trade and follow the local code. The cheapest permit-free shortcut is rarely the cheapest job.</p>

<h2>When the cheapest bid is not the cheapest</h2>
<p>A low bid may skip a needed inspection, use a lower grade of material, or leave out disposal and testing. It may also mean the contractor is new to the area or has too little work to buffer delays. Ask for proof of insurance, a license number, and two local references for similar jobs. Check that the license covers the work, not just the company name.</p>
<p>Get the contract in writing before work starts. It should include the scope, the price, the payment schedule, the start date, the cleanup, and the warranty. Never pay the full amount upfront. A reasonable deposit is common, but a large deposit before work begins is a risk. Keep the final payment until you have inspected the work and tested it.</p>
""",
    "before": "Get the scope, price, payment schedule, and warranty in writing before work starts. Confirm the license and insurance for the specific job, and never pay the full amount upfront. Stop work if the scope changes without a written change order.",
    "faqs": [
        ("What is a typical cost for a small contractor repair?", "Small adjustments and part replacements often run $75-$250. A fixture replacement, a drywall patch, or a door repair usually lands between $200 and $800 depending on access and materials. Complex work runs higher."),
        ("Why do contractor quotes differ so much?", "The trades, parts, access, and scope are rarely identical. One bid may include a permit, another may not. One may use a new part, another a repaired one. Compare the written scope, not just the total."),
        ("Should I get a warranty on contractor work?", "Yes, if the work is significant. A written warranty should cover parts and labor for a set period and explain what voids it. Keep the invoice and note the start date."),
        ("How much should I put down upfront?", "A small deposit is common, but avoid paying the full amount before work starts. A reasonable schedule ties payments to progress, with the final payment after inspection and testing."),
    ],
    "cta_title": "Ask for a written estimate with parts, labor, fees, and a warranty",
    "cta_text": "Send the contractor the problem, the access situation, and the items you want compared. Request a firm price or a clear estimate, plus the license and insurance details. Compare the scope before the number.",
    "related": [
        ("Contractor: Licensing, Scope, and How to Get a Fair Bid", "page140_contractors-contractors.html"),
        ("Repair Service: How to Hire Someone for a Home Repair", "page109_repair-service-repair-service-providers.html"),
        ("Handyman Services Near Me: What to Ask and How to Hire", "page116_handyman-services-handyman-near-me.html"),
        ("Local Plumbing Repair: How to Hire a Plumber and Plan a Job", "page104_plumbing-repair-plumbing-repair-near-me.html"),
        ("Toilet Repair Services: When to Hire a Plumber", "page258_toilet-toilet-repair-services.html"),
    ],
})

PAGES.append({
    "file": "page174_help-help-repair.html",
    "url": "page174_help-help-repair.html",
    "title": "Getting Help With Home Repairs: Helper, Handyman, or Pro?",
    "desc": "Decide what help a home repair needs, what a helper versus a licensed pro should do, and what to clarify on scope, price, and timing before anyone starts.",
    "h1": "Getting Help With Home Repairs: Helper, Handyman, or Pro?",
    "crumb": "Hiring Help",
    "img": "img-handyman-tools.jpg",
    "alt": "A handyman and a homeowner reviewing tools and a repair list in a garage",
    "answer": "Getting help with home repairs is normal and often smart. Knowing what kind of help a job needs, what to ask, and what to expect makes the process easier. This guide covers helpers, handymen, and licensed professionals, and how to choose the right level of support.",
    "body": """
<h2>Decide whether the job needs help at all</h2>
<p>Many small repairs can be handled with a toolkit and a clear procedure. A loose handle, a squeaky hinge, a tilted shelf, or a slow drain may be a same-day fix. Before you pay anyone, check whether the problem is the part, the install, or something larger. A repair that keeps coming back usually has a cause underneath.</p>
<p>Be honest about your skills and your tools. If the job involves gas, live wiring, structure, or a wall that carries weight, stop and use a licensed trade. If it involves lifting, heights, or a system you do not understand, a helper is not the right fit. The goal is a safe fix, not the cheapest one.</p>

<h2>Compare the levels of help</h2>
<p>A helper is usually an untrained person hired for a specific task, such as cleaning up, holding a panel, or painting a room. A handyman is a generalist who may handle small repairs and installations. A licensed professional has training, insurance, and a license for a defined trade. The levels are not interchangeable, and the price should reflect the responsibility.</p>
<p>Ask what the person will and will not do. A handyman may adjust a door but not replace a breaker panel. A helper may move furniture but not test a circuit. Clear limits prevent surprises. If the person cannot explain the boundary, ask why the job needs that level of help.</p>

<h2>What to clarify before anyone starts</h2>
<p>Write down the job, the finish you want, the start and end dates, and how payment works. Confirm whether the person will supply materials or expect you to. Ask about access, parking, pets, and cleanup. If the work affects another system, ask who coordinates it.</p>
<p>Get the agreement in writing, even for a small job. A text or a simple note is enough if it names the scope, the price, the timing, and what happens if the work is not done. For larger work, use a contract with a payment schedule and a warranty. Never hand over the full amount before the work is finished.</p>

<h2>What different help costs</h2>
<table>
<thead><tr><th>Type of help</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Untrained helper, hourly</td><td>$25-$60 per hour</td></tr>
<tr><td>Handyman, hourly</td><td>$50-$100 per hour</td></tr>
<tr><td>Handyman, flat visit</td><td>$150-$400</td></tr>
<tr><td>Licensed plumber, service call</td><td>$150-$500</td></tr>
<tr><td>Licensed electrician, service call</td><td>$150-$500</td></tr>
<tr><td>Licensed HVAC technician, service call</td><td>$150-$500</td></tr>
<tr><td>Permit and inspection</td><td>$50-$400</td></tr>
<tr><td>Final inspection</td><td>$75-$250</td></tr>
</tbody>
</table>
<p>Rates vary by market, job size, and access. A helper may charge a low hourly rate but is not insured for specialized work. A handyman may charge a flat visit fee plus materials. A licensed trade usually charges more because of training, insurance, and code compliance. The higher rate is buying a license, insurance, and a warranty, not just labor.</p>

<h2>How to check someone before you hire</h2>
<p>Ask for a license number and a certificate of insurance, and confirm they cover the work. Check reviews for the specific job, and ask for a local reference. For licensed work, verify the license with the state or local authority. If the person is a helper, ask who is responsible if something goes wrong.</p>
<p>Get the scope and price in writing, and confirm what happens if the job grows. A written change order protects both sides. If the person refuses to put the agreement in writing or asks for the full amount upfront, walk away. A good helper or pro would rather explain the work than surprise you later.</p>
""",
    "before": "Match the help to the job. Use a licensed trade for gas, live electrical, structural, or permitted work. Get the scope, price, and payment terms in writing, and confirm insurance and credentials before anyone starts.",
    "faqs": [
        ("What is the difference between a helper and a handyman?", "A helper is usually an untrained person hired for a specific task, while a handyman is a generalist who handles small repairs and installations. Neither replaces a licensed trade for gas, electrical, structural, or plumbing work."),
        ("How much does a handyman cost?", "Handyman rates vary by market and job. Many charge an hourly visit fee plus materials, and some quote a flat price for a defined task. Ask what the rate covers, including travel, cleanup, and materials."),
        ("Should I hire a licensed professional for a small repair?", "Use a licensed pro for work that involves gas, live electrical, structure, or a permit. For small, non-licensed tasks, a handyman or a careful DIY fix may be enough. Check local rules before deciding."),
        ("What should I put in writing before work starts?", "Include the scope, the finish, the price or rate, the payment schedule, the start and end dates, who supplies materials, and the warranty. Add what happens if the work changes or is not completed."),
    ],
    "cta_title": "Decide the level of help, then put the agreement in writing",
    "cta_text": "Write down the job, the finish, the price or rate, and the timing. Confirm the person's license, insurance, and scope limits. For larger work, use a contract with a payment schedule and a warranty.",
    "related": [
        ("Handyman: What They Do, What They Won't, and How to Hire", "page133_handyman-handyman.html"),
        ("Handyman Services Near Me: What to Ask and How to Hire", "page116_handyman-services-handyman-near-me.html"),
        ("Repair Service: How to Hire Someone for a Home Repair", "page109_repair-service-repair-service-providers.html"),
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Local Plumbing Repair: How to Hire a Plumber and Plan a Job", "page104_plumbing-repair-plumbing-repair-near-me.html"),
    ],
})

AI_WORDS = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
    "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
    "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
    "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
    "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
    "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking",
]

srcs = set()
for line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "—" not in h, p["file"] + " has an em dash"
    low = h.lower()
    found = sorted({w for w in AI_WORDS if w in low})
    assert not found, p["file"] + " has AI words: " + str(found)
    assert "<li>h</li>" not in low and "what causes it" not in low, p["file"] + " has old blob pattern"
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    assert 50 <= len(t) <= 60, p["file"] + " title " + str(len(t)) + ": " + t
    assert 150 <= len(d) <= 160, p["file"] + " desc " + str(len(d)) + ": " + d
    assert h.count('class="faq"') == 4, p["file"] + " faq count"
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    assert len(rel) == 5 and len(set(rel)) == 5, p["file"] + " related count"
    for u in rel:
        assert u not in srcs and os.path.exists(os.path.join(CONTENT, u)), p["file"] + " bad link " + u
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in srcs, p["file"] + " is a redirect source"
    assert p["file"] not in rel, p["file"] + " self-linked"
    assert 'alt="' in h and len(re.findall(r'alt="', h)) == 1, p["file"] + " alt"
    assert not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I), p["file"] + " generic closer"
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
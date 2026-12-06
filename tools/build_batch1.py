"""Batch 1: four rewritten pages (one job each) + their researched notes."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page02-preapproval.html",
    "url": "page02-preapproval.html",
    "title": "How to Get Mortgage Pre-Approval in Knoxville | Knox Demand",
    "desc": "How mortgage pre-approval works in Knoxville: what documents to gather, how long it takes, what it costs, and how to use the letter when you make an offer.",
    "h1": "How to Get Mortgage Pre-Approval in Knoxville",
    "crumb": "Mortgage pre-approval",
    "img": "img-home.png",
    "alt": "A house front porch, ready for a home purchase",
    "answer": "A pre-approval is a lender's written estimate of how much it may lend you, based on a review of your income, assets, debts, and credit. It is not a promise of a loan, but it gives you a real budget and shows sellers you are serious.",
    "body": """
<h2>First, know which letter you are getting</h2>
<ul class="plain">
<li><strong>Pre-qualification</strong> — a quick estimate, often from a soft credit check. Useful for a ballpark, not for an offer.</li>
<li><strong>Pre-approval</strong> — a lender reviews income, assets, debts, and credit, then issues a letter with a loan amount. Stronger, but still not a guarantee.</li>
<li><strong>Fully underwritten</strong> — the whole file is underwritten before you shop. Best for competitive offers, and it takes longer.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Photo ID and your Social Security number for the credit pull.</li>
<li>Two most recent pay stubs and the last two years of W-2s.</li>
<li>Two months of statements for checking, savings, and investment accounts.</li>
<li>Proof of other income: bonus letter, commission stubs, child support, or self-employment tax returns plus a profit-and-loss statement.</li>
<li>Current rent or mortgage payment and a list of monthly debts (cars, cards, student loans).</li>
<li>Your down payment and closing-cost cash, and the purchase price you have in mind.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Pull your free credit reports at annualcreditreport.com and dispute errors before you apply.</li>
<li>Decide a target price and down payment. Your approval amount should match a payment you can afford, not the maximum a calculator allows.</li>
<li>Contact two or three lenders — a local Knoxville mortgage broker, a bank, and a credit union — and ask the same questions so you can compare.</li>
<li>Submit the application and documents. Many lenders can issue a pre-approval in a day when everything is complete.</li>
<li>Review the Loan Estimate you receive within three business days. Compare the interest rate, points, lender fees, and closing costs.</li>
<li>Make your offer with the pre-approval letter attached, and keep your finances frozen until closing.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Pre-approval application</td><td>Often $0; some lenders charge an application fee</td></tr>
<tr><td>Credit report</td><td>Usually $0–30, often rolled into lender fees</td></tr>
<tr><td>Appraisal (later, not for the letter)</td><td>Roughly $400–700 in most markets</td></tr>
<tr><td>Lender/origination and other closing costs</td><td>Often 0–1% of the loan, plus third-party fees</td></tr>
</table>

<h2>How long it takes</h2>
<p>With documents ready, many pre-approvals take one to five business days. The letter is often valid for 60–130 days. Closing usually takes 30–45 days from an accepted offer.</p>

<h2>Mistakes that can sink it</h2>
<ul class="plain">
<li>Opening a new credit card or car loan after you apply.</li>
<li>Changing jobs or employers during the process.</li>
<li>Moving a large sum between accounts without a paper trail.</li>
<li>Borrowing from a retirement account without telling the lender.</li>
<li>Treating the pre-approval amount as your budget.</li>
</ul>
""",
    "before": "You are self-employed, your credit score is below 620, you have had a foreclosure or short sale, or you are unsure which loan program fits. A HUD-approved housing counselor can review your situation at no cost.",
    "faqs": [
        ("Does pre-approval mean my loan is approved?", "No. It means a lender reviewed your current information and is willing to move forward. Final approval comes after the appraisal, title work, and underwriting."),
        ("How long does a pre-approval letter last?", "Usually 60–130 days, depending on the lender. Ask for the expiration date when you apply."),
        ("Will pre-approval hurt my credit?", "A full application usually causes a hard inquiry that can shave a few points. Shopping several lenders within a 14–45 day window is often counted as one inquiry for scoring."),
        ("Can I get pre-approved with no credit history?", "Sometimes, using alternative credit or manual underwriting programs. It takes more lender shopping and may mean a larger down payment."),
    ],
    "before_extra": "",
    "cta_title": "Start with a realistic budget",
    "cta_text": "See how home prices, taxes, and loan payments fit together before you fall for a house.",
    "related": [("How much house can I afford?", "page01-afford.html"), ("Browse all guides", "browse.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page06-electrical.html",
    "url": "page06-electrical.html",
    "title": "How to Fix a Dead Outlet or Tripping Breaker | Knox Demand",
    "desc": "Find out why an outlet is dead or a breaker keeps tripping, test power safely, and know the electrical jobs that need a licensed electrician. Start at the panel.",
    "h1": "How to Fix a Dead Outlet or a Tripping Breaker",
    "crumb": "Electrical",
    "img": "img-electrical.png",
    "alt": "Electrical outlet and wiring components on a workbench",
    "answer": "Most dead outlets are a tripped breaker, a GFCI that lost power, or a loose connection. Start with the panel and the breaker that controls the area — do not start pulling outlets apart until you know the circuit is off.",
    "body": """
<h2>First, see how far the problem spreads</h2>
<ul class="plain">
<li><strong>One outlet only</strong> — that receptacle or its wire is the likely culprit.</li>
<li><strong>A whole room or circuit</strong> — check the breaker and any GFCI upstream.</li>
<li><strong>Several rooms and lights</strong> — the panel, a main breaker, or a shared connection.</li>
<li><strong>The outlet works but the device does not</strong> — test the device and its plug before changing anything.</li>
</ul>

<h2>Safety first — do not skip this</h2>
<ul class="plain">
<li>Turn the breaker fully off before you touch anything.</li>
<li>Test the outlet with a non-contact voltage tester, not just by looking.</li>
<li>If the panel cover has to come off, stop. That is a licensed electrician's job.</li>
<li>Never work with wet hands or standing water.</li>
<li>If you smell burning or see scorch marks, stop and call an electrician.</li>
</ul>

<h2>What you will need</h2>
<ul class="plain">
<li>Non-contact voltage tester</li>
<li>Screwdriver set (flathead and Phillips)</li>
<li>Flashlight and a phone camera</li>
<li>Painter's tape to label wires</li>
<li>New receptacle if you are replacing one</li>
<li>Wire nuts if you find a spliced connection</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Find the breaker that controls the area using the panel label. If it is unclear, flip breakers one at a time and test the outlet with your tester.</li>
<li>Turn the breaker fully off, then test the outlet again to confirm power is gone.</li>
<li>Look for a GFCI outlet nearby — kitchen, bath, garage, or exterior — and press Reset. A tripped GFCI can kill other outlets on the same circuit.</li>
<li>Remove the cover plate and look, but do not touch the wires. Look for burn marks, a loose receptacle, or a backstabbed wire pulling out of the hole.</li>
<li>If the receptacle is loose, replace it. Keep the same orientation: black to brass, white to silver, ground to green. Avoid backstabs when you can.</li>
<li>Restore power and test. If the breaker trips again right away, stop — that is a fault, not a switch problem.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Reset a GFCI or tripped breaker</td><td>$0–25 if you are comfortable doing it</td></tr>
<tr><td>Replace a receptacle, installed</td><td>$150–300</td></tr>
<tr><td>Fault tracing</td><td>$100–250</td></tr>
<tr><td>New circuit or panel work</td><td>$500 and up</td></tr>
</table>

<h2>When to call a licensed electrician</h2>
<ul class="plain">
<li>Burning smell, scorch marks, buzzing, or a warm faceplate.</li>
<li>A breaker that trips repeatedly, even after you reset it.</li>
<li>Water near electrical wiring.</li>
<li>Aluminum branch wiring or knob-and-tube.</li>
<li>Anything that requires opening the panel or a permit.</li>
</ul>
""",
    "before": "You are not sure which breaker controls the circuit, the panel cover needs to come off, or the breaker trips again immediately after you reset it. Stop there and call a licensed electrician.",
    "faqs": [
        ("Why does one outlet work but the one next to it does not?", "They may share a circuit, a GFCI upstream may have tripped, or one device may have a loose connection. Trace the circuit before replacing anything."),
        ("Should I keep resetting a breaker that keeps tripping?", "No. A breaker that trips repeatedly is signaling a short, an overload, or a faulty device. Reset it once to confirm, then call an electrician."),
        ("Is it safe to replace an outlet myself?", "Only if you can shut off and verify power, and local rules allow it. If you are not confident, use a licensed electrician."),
        ("What causes a breaker to keep tripping?", "An overload, a short circuit, a bad appliance, or a failing breaker. The fix depends on finding the cause, not the breaker brand."),
    ],
    "cta_title": "Need a hand with the panel?",
    "cta_text": "Browse more electrical guides or ask a local pro for an estimate before the problem repeats.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page10-roof-gut.html",
    "url": "page10-roof-gut.html",
    "title": "How to Repair a Roof Leak and Clean Gutters | Knox Demand",
    "desc": "Find a roof leak from the attic, clear gutters and downspouts, and make minor repairs safely. Costs included, plus the jobs that need a roofer. Safety first.",
    "h1": "How to Repair a Roof Leak and Clean the Gutters",
    "crumb": "Roof and gutters",
    "img": "img-roofing.png",
    "alt": "Roofing materials and shingles for a home repair project",
    "answer": "Most leaks trace back to a failed seal, a clogged gutter that overflows, or damaged flashing. You can do a lot of the diagnosis from the ground and the attic; roof replacement and structural work are not DIY jobs.",
    "body": """
<h2>Find the leak before you fix it</h2>
<ul class="plain">
<li>Inspect the attic on a sunny day. Look for stains, dark rings, daylight, or a soft spot.</li>
<li>Trace uphill from the stain — water often travels before it shows.</li>
<li>Check around chimneys, skylights, vents, and the roof edge first.</li>
<li>A hose test can help: one person sprays from the ground while another watches inside. Only do this from a safe position.</li>
</ul>

<h2>Gutters first</h2>
<ol class="steps">
<li>Clear debris from the gutters and downspouts with gloves and a bucket.</li>
<li>Run water and check that it flows freely out the downspout.</li>
<li>Reseal small gaps with gutter sealant and re-secure loose brackets.</li>
<li>Check that water drains away from the foundation, not toward it.</li>
</ol>

<h2>Minor roof repairs</h2>
<ol class="steps" start="5">
<li>Work only in dry weather, and only if the roof is safe to walk. Otherwise use a contractor.</li>
<li>Identify the material: asphalt shingle, metal, or rubber. The patch is different for each.</li>
<li>For a lifted shingle, lift it gently, apply roofing cement, reseal it, and weight it until it sets.</li>
<li>For a small puncture, patch it with a piece of metal flashing and roofing cement.</li>
<li>Check the flashing around vents and the chimney — that is where many leaks start.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Job</th><th>Typical cost</th></tr>
<tr><td>Gutter cleaning</td><td>$100–250</td></tr>
<tr><td>Minor leak repair</td><td>$350–1,900</td></tr>
<tr><td>Flashing repair</td><td>$300–1,000</td></tr>
<tr><td>Shingle repair (per square)</td><td>$300–500+</td></tr>
</table>

<h2>When to call a roofer</h2>
<ul class="plain">
<li>An active leak inside the house, especially one that returns.</li>
<li>Sagging, soft, or crumbling roof decking.</li>
<li>Widespread missing shingles after wind.</li>
<li>More than a couple of separate leaks.</li>
<li>A steep or high roof, or one near the end of its life.</li>
</ul>
""",
    "before": "You are not comfortable on a ladder, the roof is steep or wet, or the leak is still coming after a minor patch. Stop and get a roofer out rather than layering repairs on top of a structural problem.",
    "faqs": [
        ("Can I use a hose to find a leak?", "Yes, with someone inside watching, but it can take time and may not reveal a fast-draining path. Work from the attic and the roof surface too."),
        ("How do I know if the leak is the roof or the gutter?", "Overflowing gutters can dump water behind the gutter or down the fascia. Test the gutters separately from the roof surface."),
        ("How often should I clean my gutters?", "At least twice a year, and more often if trees overhang the roof."),
        ("Is it safe to walk on my roof?", "Only when it is dry, not too steep, and you have proper safety gear. If any of that is not true, do not go up."),
    ],
    "cta_title": "Get a roofer's eyes on it",
    "cta_text": "Browse more exterior guides or compare repair estimates before you commit to a patch.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page19-garden-bed.html",
    "url": "page19-garden-bed.html",
    "title": "How to Build a Raised Garden Bed (Full Guide) | Knox Demand",
    "desc": "Build a raised bed that drains and lasts: the right size, safe materials, soil mix, assembly steps, and a realistic cost for a Knoxville yard. Size, soil, cost.",
    "h1": "How to Build a Raised Garden Bed",
    "crumb": "Garden and yard",
    "img": "img-garden.png",
    "alt": "Raised garden bed with soil and greenery ready for planting",
    "answer": "A 4-foot-wide, 6-to-8-foot-long bed that is 10–12 inches deep fits most vegetables and is easy to reach from both sides. Use rot-resistant wood, keep drainage open, and fill with a balanced soil mix rather than pure compost.",
    "body": """
<h2>Pick the size and the spot</h2>
<ul class="plain">
<li>Keep the bed <strong>4 feet wide</strong> so you can reach the middle from either side.</li>
<li>Six to eight feet long is a good starting size.</li>
<li>10–12 inches deep suits most vegetables; go deeper for root crops.</li>
<li>Choose full sun — 6 to 8 hours — and level ground with a hose nearby.</li>
</ul>

<h2>Materials</h2>
<ul class="plain">
<li>2x10 or 2x12 boards: cedar, cypress, or heat-treated lumber.</li>
<li>Avoid unknown chemical-treated wood or pallet wood for food beds.</li>
<li>3-inch exterior screws, corner braces, and a drill.</li>
<li>Cardboard for weed control; landscape fabric only if you need it.</li>
<li>Soil: about 60% topsoil, 30% compost, and 10% perlite or pumice.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Mark the site and level it. Strip turf and loosen the ground underneath.</li>
<li>Assemble the box with screws and corner braces, and brace the long sides.</li>
<li>Set the box down, add cardboard on the bottom, and check that water can still drain.</li>
<li>Fill in layers, watering between layers so the soil settles.</li>
<li>Plant, then mulch to hold moisture.</li>
</ol>

<h2>What it should cost</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Kit or pre-made bed</td><td>$100–300</td></tr>
<tr><td>Lumber only, built by you</td><td>$80–200</td></tr>
<tr><td>1–2 cubic yards of soil</td><td>$40–100+ depending on local delivery</td></tr>
<tr><td>Total for a basic bed</td><td>Roughly $150–400</td></tr>
</table>

<h2>Common mistakes</h2>
<ul class="plain">
<li>Making the bed wider than 4 feet, so the middle gets ignored.</li>
<li>Skipping drainage or sealing the bottom tight.</li>
<li>Filling it with pure compost, which shrinks and dries fast.</li>
<li>Not watering deeply enough at the roots.</li>
</ul>
""",
    "before": "You are building on concrete or a hard surface, or you are unsure whether your lumber is treated for food contact. Check the treatment and use a barrier, and check local rules before you fasten into a slab.",
    "faqs": [
        ("How deep should a raised bed be?", "10–12 inches is enough for most vegetables. Go 15–18 inches for root crops and deeper-rooted plants."),
        ("Do I need a bottom?", "No. A cardboard layer can suppress weeds, but the bottom should stay open to drainage and soil life."),
        ("What soil should I use?", "A mix of topsoil and compost with some drainage material. Avoid pure potting soil or pure compost as the whole fill."),
        ("Can I build one on concrete?", "Yes, but plan for a bottom layer, drainage, and the extra height. Check what is allowed where you live."),
    ],
    "cta_title": "Plan the whole yard",
    "cta_text": "Browse more garden and maintenance guides, or start with a simpler project this weekend.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
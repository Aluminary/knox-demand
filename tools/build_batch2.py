"""Batch 2: toddler bed, mattress sizes, and the home-repair planning hub."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

PAGES = []

PAGES.append({
    "file": "page20-toddler-bed.html",
    "url": "page20-toddler-bed.html",
    "title": "How to Convert a Crib to a Toddler Bed | Knox Demand",
    "desc": "Turn a crib or twin mattress into a safe toddler bed: readiness, conversion kit parts, assembly, height, guardrails, and safety checks. Safety checks included.",
    "h1": "How to Convert a Crib or Twin Mattress to a Toddler Bed",
    "crumb": "Kids and bedrooms",
    "img": "img-toddler-bed.jpg",
    "alt": "A toddler bed set up in a bedroom",
    "answer": "Most children are ready somewhere between 18 months and 3 years, or when they outgrow the crib's height and weight limits. A conversion kit keeps the mattress and adds side rails; the safety checks matter more than the kit itself.",
    "body": """
<h2>Is your child ready?</h2>
<ul class="plain">
<li>They have outgrown the crib's height or weight limit, or the crib manual says so.</li>
<li>They can climb out, or are trying to.</li>
<li>Most children move somewhere between 18 months and 3 years, but age alone is not the test.</li>
<li>If they are still sleeping well in the crib and within the limits, waiting is fine.</li>
</ul>

<h2>Choose the setup</h2>
<ul class="plain">
<li><strong>Conversion kit</strong> made for your exact crib model — same brand and model number.</li>
<li><strong>Twin mattress on a low frame</strong> if you are buying new or the crib is not convertible.</li>
<li>A fresh <strong>toddler mattress</strong> if the old one is thin, sagging, or no longer fits snugly.</li>
</ul>

<h2>What the kit usually includes</h2>
<ul class="plain">
<li>Side rails or one side panel.</li>
<li>Brackets and hardware for your crib model.</li>
<li>Sometimes an extra rail or a bed rail for the open side.</li>
<li>Read the parts list for your model; kits are not interchangeable.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Check the crib manual for the toddler conversion and its weight/height limits.</li>
<li>Assemble the rail or panel exactly to the kit instructions.</li>
<li>Set the mattress at the lowest height the frame allows.</li>
<li>Check the fit: the mattress should sit snugly with no gap a limb can get caught in, and every part should be tight.</li>
<li>Add a guardrail on the side that faces open floor if the kit calls for one.</li>
<li>Remove soft bedding that could trap or suffocate a child, and test the bed before use.</li>
</ol>

<h2>Safety checks</h2>
<ul class="plain">
<li>Mattress fits snugly — no gap a limb or head can slip into.</li>
<li>Rails and brackets are secure and cannot be pried loose.</li>
<li>No cords, blind loops, or loose furniture nearby.</li>
<li>Keep the bed away from windows and heaters.</li>
</ul>

<h2>What it costs</h2>
<table>
<tr><th>Item</th><th>Typical cost</th></tr>
<tr><td>Conversion kit</td><td>$30–100</td></tr>
<tr><td>New toddler/twin mattress</td><td>$200–600</td></tr>
<tr><td>Low frame or adjustable crib</td><td>$100–300</td></tr>
<tr><td>Total, if you already own the crib</td><td>Roughly $50–150</td></tr>
</table>
""",
    "before": "Your child is climbing out and there is no proper toddler conversion, or the crib has no kit for its model. In that case, a purpose-built toddler bed or a low twin bed is safer than a makeshift rail.",
    "faqs": [
        ("When should my child move to a toddler bed?", "When they outgrow the crib by height or weight, or can climb out. Many families move somewhere between 18 months and 3 years; ask your pediatrician if you are unsure."),
        ("Can I use any twin mattress?", "It must fit the frame or kit snugly. A crib mattress is smaller, so check the kit's mattress size before you buy."),
        ("How do I make the bed safe?", "Use a snug mattress, secure rails, the lowest height, and no soft bedding. Check the fit before your child uses it."),
        ("What if my child keeps climbing out?", "Recheck the setup and the room, and consider a different sleep arrangement or advice from your pediatrician."),
    ],
    "cta_title": "Set up the room properly",
    "cta_text": "Browse more kids and home guides, or check the rest of the bedroom and safety basics.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page21-mattress.html",
    "url": "page21-mattress.html",
    "title": "How to Choose the Right Mattress Size | Knox Demand",
    "desc": "A plain guide to mattress sizes, room minimums, and how to pick a bed that fits your space, your partner, and your sleep style. Sizes, room fit, costs.",
    "h1": "How to Choose the Right Mattress Size",
    "crumb": "Bedrooms and mattresses",
    "img": "img-mattress.jpg",
    "alt": "A double bed in a bright bedroom",
    "answer": "Size is about more than length: it is about room fit, space for two, and how you sleep. Queen is the default for most adults; king if you want more room; twin or full for kids and small spaces.",
    "body": """
<h2>Standard sizes</h2>
<table>
<tr><th>Size</th><th>Width × length (in)</th></tr>
<tr><td>Twin</td><td>38 × 75</td></tr>
<tr><td>Twin XL</td><td>38 × 80</td></tr>
<tr><td>Full / double</td><td>54 × 75</td></tr>
<tr><td>Queen</td><td>60 × 80</td></tr>
<tr><td>King</td><td>76 × 80</td></tr>
<tr><td>California king</td><td>72 × 84</td></tr>
</table>

<h2>Match the size to the room</h2>
<ul class="plain">
<li>Leave about 24–36 inches of walking space where you actually walk.</li>
<li>A queen usually needs at least a 10 × 10 foot area, more if you want dressing space.</li>
<li>A king needs a larger room. Measure doorways, stairs, and hallways before you buy.</li>
<li>Check the path from the door to the bedroom — mattresses are bulky.</li>
</ul>

<h2>Couples and pets</h2>
<ul class="plain">
<li>A queen gives each person about 30 inches of width.</li>
<li>A king gives about 38 inches, which helps if you sleep differently.</li>
<li>A full is tight for two adults; it works for one or a child.</li>
<li>Think about motion transfer and edge support if you share a bed.</li>
</ul>

<h2>Types and firmness</h2>
<ul class="plain">
<li>Innerspring, memory foam, hybrid, and latex each feel different.</li>
<li>Firmness is personal — try it in store or check the sleep trial.</li>
<li>Read the return policy and who pays return shipping.</li>
<li>Use a protector and air the mattress out before making the bed.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Measure the room and the walking space.</li>
<li>Measure doorways, stairs, and hallways.</li>
<li>Decide the size and set a budget, including a protector.</li>
<li>Try in store or check the trial terms carefully.</li>
<li>Buy from a retailer with a clear return policy.</li>
<li>Unbox, air it out, and build the bed around it.</li>
</ol>

<h2>What it costs</h2>
<table>
<tr><th>Size</th><th>Typical range</th></tr>
<tr><td>Twin</td><td>$150–400</td></tr>
<tr><td>Full</td><td>$200–500</td></tr>
<tr><td>Queen</td><td>$300–900</td></tr>
<tr><td>King</td><td>$600–1,500+</td></tr>
</table>
""",
    "before": "You are buying online and cannot try it, or the bedroom has an awkward doorway. Check the trial and return terms, and measure the delivery path before you order.",
    "faqs": [
        ("What size bed is best for two people?", "Queen is the common minimum for a couple; king gives more space. Full is usually too tight for two adults."),
        ("Can a twin fit in a small room?", "Yes, if you leave enough clearance on at least two sides. Measure the walkways, not just the bed."),
        ("What is the difference between full and queen?", "Width: 54 inches versus 60 inches. The length is the same on standard sizes."),
        ("How do I know what size I need?", "Measure the room and your walking space, then decide whether you need length for height or width for two people."),
    ],
    "cta_title": "Ready to set up the bedroom?",
    "cta_text": "Browse more bedroom and home maintenance guides, or start with a smaller project.",
    "related": [("Browse all home guides", "browse.html"), ("Home repair planning guide", "page100_home-repair-home-repairs.html"), ("Home maintenance topics", "glossary.html")],
})

PAGES.append({
    "file": "page100_home-repair-home-repairs.html",
    "url": "page100_home-repair-home-repairs.html",
    "title": "Home Repair: How to Plan a Job You Can Finish | Knox Demand",
    "desc": "A simple plan for any home repair: define the problem, set a budget, gather tools, sequence the work, and know when to call a pro. A practical, hands-on plan.",
    "h1": "Home Repair: How to Plan a Job You Can Finish",
    "crumb": "Planning",
    "img": "img-home-repair.jpg",
    "alt": "Tools and materials laid out for a home repair job",
    "answer": "Most failed repairs fail at the planning stage, not the screwdriver stage. If you can name the problem, the finished result, the budget, and the shutoff, you are ready to start.",
    "body": """
<h2>The five questions</h2>
<ol class="steps">
<li>What exactly is wrong, and how do you know?</li>
<li>What does done look like when you finish?</li>
<li>What is your budget, including a cushion for mistakes?</li>
<li>What do you need to shut off, move, or protect?</li>
<li>What is your skill limit — and when do you stop?</li>
</ol>

<h2>Order of operations</h2>
<ul class="plain">
<li>Shut off water, gas, or power before you start.</li>
<li>Clear the work area and protect what stays.</li>
<li>Do the reversible demo first, so you can change your mind.</li>
<li>Test as you go instead of waiting until the end.</li>
<li>Finish, clean up, and note what you would do differently.</li>
</ul>

<h2>Tools worth having</h2>
<ul class="plain">
<li>Tape measure, level, and a flashlight.</li>
<li>Cordless drill and a screwdriver set.</li>
<li>Adjustable wrench, pliers, and a hammer.</li>
<li>Utility knife, safety glasses, and gloves.</li>
<li>An extension cord and a small bucket for debris.</li>
</ul>

<h2>Budget for mistakes</h2>
<p>Add 15–25% to your material estimate, buy one extra fastener or length of material, and keep receipts. A small overrun is cheaper than stopping halfway.</p>

<h2>When to stop and call a pro</h2>
<ul class="plain">
<li>Gas, main electrical, or structural load work.</li>
<li>Sewer lines or anything you cannot shut off safely.</li>
<li>Work that requires a permit or inspection.</li>
<li>A job that needs a specialist tool you do not have.</li>
</ul>

<h2>Start with one of these</h2>
<ul class="plain">
<li><a href="page06-electrical.html">Dead outlet or tripping breaker</a></li>
<li><a href="page10-roof-gut.html">Roof leak and gutters</a></li>
<li><a href="page19-garden-bed.html">Build a raised garden bed</a></li>
<li><a href="page03-leaky-faucet.html">Fix a leaky faucet</a></li>
</ul>
""",
    "faqs": [
        ("How do I know if a repair is DIY-worthy?", "If it is within your skill, safe, and reversible, and you can shut off what needs shutting off. Gas, main electrical, and structural work are different."),
        ("How much should I budget for mistakes?", "Add 15–25% to materials and keep a small contingency. It is cheaper than stopping mid-job."),
        ("What tools do I really need?", "Start with a tape measure, level, drill, screwdrivers, a wrench, pliers, a knife, safety glasses, and gloves."),
        ("When should I hire a professional?", "For gas, main electrical, structural, sewer, permitted work, or anything you cannot safely shut off or finish."),
    ],
    "before": "This is a planning guide, not a substitute for a licensed tradesman. If the job involves gas, the main electrical panel, structural load, or a permit, stop and get a professional.",
    "cta_title": "Pick a small job and finish it",
    "cta_text": "Browse more guides by topic, or start with one of the fixes listed above.",
    "related": [("Browse all home guides", "browse.html"), ("Electrical help", "page06-electrical.html"), ("Roof and gutter help", "page10-roof-gut.html"), ("Home maintenance topics", "glossary.html")],
})

if __name__ == "__main__":
    for p in PAGES:
        html = render(p)
        path = os.path.join("..", "content", p["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", p["file"], len(html), "bytes")
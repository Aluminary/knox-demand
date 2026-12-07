"""Batch 50: washing machine repair, covering parts, brands, and who to call."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

CONTENT = os.path.join(os.path.dirname(__file__), "..", "content")

PAGES = []

PAGES.append({
    "file": "page182_washing-machine-washing-machine-repair.html",
    "url": "page182_washing-machine-washing-machine-repair.html",
    "title": "Washing Machine Repair: Parts, Brands, and Who to Call",
    "desc": "Repair a washer by symptom and part, see what each brand needs, and compare service, independent shops, and parts options before you pay for a diagnosis.",
    "h1": "Repair a Washing Machine: Parts, Brands, and Who to Call",
    "crumb": "Appliances",
    "img": "img-washing-machine.jpg",
    "alt": "An open front-loading washing machine with its drum exposed",
    "answer": "Most washer failures are not mysterious. No water means the inlet valves or screens. No drain means the pump, filter, or drain hose. No spin points to the motor, belt, clutch, lid lock, or control board. A leak at the bottom is usually a hose, a seal, or the pump. The brand matters less than the part number, but it changes where you get the part and which errors mean what.",
    "body": """
<h2>Start with the symptom, not the part</h2>
<p>A washer that will not fill, will not drain, will not spin, or leaks at one specific spot points to a small group of parts. Diagnose from the symptom, then confirm with a part number before you buy anything. Guessing is how a $40 pump turns into a $200 mistake.</p>
<ul>
<li><strong>Will not fill, or fills slowly:</strong> clogged inlet screens, a failed inlet valve, a kinked or plugged fill hose, or a water pressure problem at the house.</li>
<li><strong>Fills but will not drain:</strong> a drain pump that is stuck or dead, a lint filter packed with lint, a drain hose that is plugged or loops too high, or a pump impeller clogged with debris.</li>
<li><strong>Will not spin or agitate:</strong> a lid lock that is engaging too early, a broken belt or a failed direct-drive motor, a worn clutch or transom coupling on a top-loader, or a control board that is not sending the signal.</li>
<li><strong>Walks or vibrates badly:</strong> worn shock absorbers, loose suspension springs, a shipping bolt left in, or a load that is too large or too small for the drum.</li>
<li><strong>Leaks at the bottom:</strong> a loose or split fill hose, a drain hose that is not clipped, a door seal on a front-loader, or a pump seal that has failed.</li>
<li><strong>Door or lid will not open:</strong> a lid lock that is still thinking the cycle is running, a failed latch, or a cycle that needs to finish its drain step.</li>
</ul>

<h2>The parts that fail most often</h2>
<p>The drum and its bearings carry the weight. When bearings go, you hear a low rumble or a grind that gets worse with speed, and the drum can feel rough. The motor turns the drum; on a belt-driven machine a worn belt slips or snaps, while a direct-drive motor has no belt but more electronics. The drain pump moves water out and is one of the most common failures, especially in machines that wash sandy or linty loads.</p>
<p>The lid lock or switch keeps the drum still while the door is open and stops the cycle if the lid is moved. A failing lock can stop a cycle early or leave the door locked after the power returns. The control board reads sensors and runs the cycle; when it fails, the machine may ignore buttons, show a blink code, or do nothing at all. Inlet valves fill the tub and are common failure points on machines that sit unused.</p>
<p>The drain hose and its clamp move water out; a soft hose that sags can trap water and smell. Shock absorbers and springs keep the drum steady, and a top-loader may use a clutch or transom coupling instead of a belt. On most machines the thermistor tells the board the water temperature, and a bad reading can stop a heat cycle or throw an error.</p>

<h2>Brand by brand</h2>
<p>The brand changes the part, the error code, and the service network more than it changes the repair. Use these as a starting point, then confirm with the model number on the door or the back panel.</p>
<h3>Whirlpool and Maytag</h3>
<p>These two share a lot of parts and service channels. Lid lock faults, control board problems, and drain pump failures show up often. Parts are usually easy to find, and an independent tech can often cross-reference between the two brands.</p>
<h3>GE and GE Profile</h3>
<p>Input water valve and drain pump issues are common, and the control panels vary by model. GE's service network is large, but the same model number can have different boards, so match the number on the failed part.</p>
<h3>Samsung</h3>
<p>Samsung machines are known for error codes that point to a specific subsystem, such as drainage, water, or motor issues. Code meanings change by series, so read the code against the model's manual. Door lock and control faults are frequent.</p>
<h3>LG</h3>
<p>LG washers often fail on the control board, the door lock, or the pump. Some models use direct drive, which removes the belt but adds complexity to a motor repair. Parts are widely available through distributors.</p>
<h3>Electrolux and Frigidaire</h3>
<p>These share heritage in some parts and service channels. Drain and fill problems are common, and the boards can be model specific. A repair shop that already services the brand will save diagnostic time.</p>
<h3>Speed Queen</h3>
<p>Speed Queen builds commercial-style machines meant to be repaired rather than replaced. Transmission, pump, and control failures are the usual work, and the brand's parts support is a selling point.</p>
<h3>Bosch and Miele</h3>
<p>These are higher-end machines with more electronics and tighter tolerances. Repairs are often worth it, but use a tech who knows the brand; generic part swaps can cause new faults.</p>
<h3>Kenmore</h3>
<p>Kenmore machines were often built by other manufacturers, so the repair depends on the Sears model number and the actual builder. Identify the builder before ordering parts.</p>

<h2>Who to call: the businesses that deal with washers</h2>
<p>There is no single best shop. The right choice depends on whether the machine is under warranty, whether the fault is simple, and whether the repair costs more than half of a replacement.</p>
<p><strong>Manufacturer authorized service</strong> is the safe first call when the machine is under warranty or the brand is difficult to service. Whirlpool's support site can point you to an authorized local provider, and GE Appliances, Samsung, LG, and Electrolux all run similar programs. You pay more, but the parts and diagnostics match the machine.</p>
<p><strong>Independent repair shops</strong> are usually the better value once a warranty ends. A shop that services the brand regularly will have the boards and pumps in stock. Ask for the diagnosis in writing, the part number, and the price before approval. A shop that will not diagnose before quoting is a shop to walk away from.</p>
<p><strong>Parts retailers and distributors</strong> let you do the work yourself. RepairClinic and AppliancePartsPros publish exploded diagrams and model-specific part lists, and both are useful for confirming a number. Home Depot and Lowe's sell parts and tools, and some stores will install what they sell. Check the model number before ordering; washers from the same brand can use completely different pumps and boards.</p>
<p><strong>Finding a pro</strong> is where marketplaces help. Angi and Thumbtack let you compare local washer repair quotes and read reviews, which is useful when you do not know a shop. Ask for a flat diagnosis fee, a written estimate, and a warranty on both parts and labor. A quote that is much lower than the rest usually means a narrower scope or a surprise later.</p>
<p><strong>Landlords and rentals.</strong> If you rent, the machine is usually the landlord's responsibility, and a lease or local habitability rule may require repair or replacement. Ask in writing and keep the request on record. If you rent a machine from a supplier, use their service plan and do not open the unit yourself.</p>
<p><strong>Consumer Reports</strong> and ENERGY STAR are useful before you buy a replacement, not during a repair. The first tells you which models hold up; the second helps you compare running cost. Neither will fix a drum, but both help you decide when to stop repairing.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Service or part</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Diagnostic visit</td><td>$75-$150</td></tr>
<tr><td>Drain pump replacement</td><td>$150-$300</td></tr>
<tr><td>Lid lock or door lock</td><td>$150-$350</td></tr>
<tr><td>Control board</td><td>$250-$600</td></tr>
<tr><td>Belt or direct-drive motor repair</td><td>$200-$450</td></tr>
<tr><td>Bearing or drum assembly</td><td>$300-$700</td></tr>
<tr><td>Inlet valves and hoses</td><td>$120-$300</td></tr>
<tr><td>Shock absorbers or suspension</td><td>$200-$450</td></tr>
<tr><td>Repair shop labor, per hour</td><td>$75-$150</td></tr>
<tr><td>Replacement washer, mid-range</td><td>$600-$1,200</td></tr>
</tbody>
</table>
<p>Useful starting points: <a href="https://www.whirlpool.com/">Whirlpool</a>, <a href="https://www.geappliances.com/">GE Appliances</a>, <a href="https://www.samsung.com/us/support/">Samsung</a>, <a href="https://www.lg.com/us/support">LG support</a>, <a href="https://www.electrolux.com/">Electrolux</a>, <a href="https://www.repairclinic.com/">RepairClinic</a>, <a href="https://www.appliancepartspros.com/">AppliancePartsPros</a>, <a href="https://www.homedepot.com/">Home Depot</a>, <a href="https://www.lowes.com/">Lowe's</a>, <a href="https://www.angi.com/">Angi</a>, <a href="https://www.thumbtack.com/">Thumbtack</a>, and <a href="https://www.consumerreports.org/">Consumer Reports</a>.</p>
<p>Repair is usually worth it when the part is under half the cost of a new machine and the unit is less than about eight years old. It stops making sense when the board, drum, and multiple leaks stack up, or when the machine is a low-cost model that costs more to fix than to replace.</p>

<h2>Questions to ask before you approve the work</h2>
<ul>
<li>What is the exact part number, and is it in stock?</li>
<li>Is the diagnosis in writing, and what does the diagnostic fee cost if I decline the repair?</li>
<li>What is the warranty on the part and on the labor, and how long does it last?</li>
<li>Will the shop test the machine after the repair and show you it running?</li>
<li>What is the total price, including tax, and what would make it go higher?</li>
</ul>
""",
    "faqs": [
        ("How much does it cost to fix a washing machine?", "Most washer repairs land between $150 and $450, with control boards and drum assemblies at the high end. A diagnostic visit often runs $75 to $150 and may be credited toward the repair."),
        ("Is it worth repairing a washing machine or replacing it?", "Repair is usually worth it when the part costs less than half of a new machine and the washer is under about eight years old. If the board, drum, and several leaks are all failing, replacement is often the better buy."),
        ("Why does my washer fill but not drain?", "Most often it is a clogged drain pump, a packed lint filter, a kinked or plugged drain hose, or a stuck pump impeller. Check the filter and the hose before assuming the pump is dead."),
        ("Can I repair a washing machine myself safely?", "You can do routine work like replacing hoses, a pump, or a belt if you unplug the machine, shut off the water, and drain the lines. Anything involving the cabinet, the motor wiring, or the lid lock is safer left to a shop, especially on a front-loader."),
    ],
    "before": "Unplug the washer and shut off both water supplies before you open anything. Pull the machine away from the wall only if you can reach the hoses and drain safely, and put a towel down. If the machine is under warranty, call the manufacturer first; opening it can void coverage.",
    "cta_title": "Match the fix to the machine",
    "cta_text": "If the fault is a hose, a filter, or a pump, you can save the diagnostic fee by doing the work yourself. If it is a board, a drum, or a leak you cannot see, take it to a shop that will put the diagnosis and the warranty in writing.",
    "related": [
        ("How to Choose a Home Repair Pro", "page114_services-service.html"),
        ("What a Handyman Handles and Where the Line Sits", "page133_handyman-handyman.html"),
        ("Contractor Repair: Scope, Contracts, and Change Orders", "page140_contractors-contractors.html"),
        ("Home Repair Basics: Fix It Yourself or Call a Pro", "page194_fix-fix-repair.html"),
        ("How to Fix a Water Heater: Noises, Leaks, and No Hot Water", "page61_hvac-water-heater-repair.html"),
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
    print(f"checked {p['file']}: title={len(t)} desc={len(d)} words={words} ext_links={low.count('href=\"http')}")

for p in PAGES:
    h = render(p)
    path = os.path.join(CONTENT, p["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(h)
    body = re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1].split("</body>", 1)[0])
    print(f"wrote {p['file']}: {len(h)} bytes, {len(body.split())} body words")
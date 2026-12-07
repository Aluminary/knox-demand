"""Batch 47: home repair basics (what to DIY vs. call a pro).

page194 was a junk "fix fix" template with eight old redirects pointing at it.
This writes the real guide on that URL, then retires the three remaining
duplicate blobs: page67 -> page62, page178 -> page111, page77 -> page140.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from page_kit import render

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")

PAGES = []

PAGES.append({
    "file": "page194_fix-fix-repair.html",
    "url": "page194_fix-fix-repair.html",
    "title": "Home Repair Basics: What to Fix Yourself vs. Call a Pro",
    "desc": "See which home repairs are safe to do yourself, which need a licensed pro, and what each job costs before you buy tools or call anyone in Knoxville, TN.",
    "h1": "Home Repair Basics: What to Fix Yourself vs. Call a Pro",
    "crumb": "Home Repair",
    "img": "img-home-repair.jpg",
    "alt": "A homeowner comparing a toolbox, a stud finder, and a pipe wrench in a clean garage workshop",
    "answer": "Some repairs are cheap and low risk. Others look small but can hurt you or the house if they go wrong. This guide sorts common jobs by risk, shows the line between a fair DIY project and a pro job, and covers the shutoffs, tests, and costs that belong before you start.",
    "body": """
<h2>Start with the risk, not the size</h2>
<p>A small repair can be more dangerous than a large one. Replacing a toilet flapper is cheap and low risk. Opening an electrical panel to look at a breaker is high risk even if you only touch the cover. Size the job by what can hurt you and what happens if it goes wrong, not by how much material the project needs.</p>
<p>Ask three questions before you buy anything. Does the repair involve water, gas, or electricity under pressure or current? Will the work open a wall, ceiling, or floor? Can you undo the job and put everything back if it fails? Two yes answers usually mean the job belongs with a licensed trade. One yes may still be fine with the right shutoff and experience.</p>

<h2>Jobs that are usually safe to start yourself</h2>
<ul>
<li>Paint a room or a single wall, including sanding and patching small nail holes.</li>
<li>Caulk a tub, sink, or window, and replace weatherstripping or door sweeps.</li>
<li>Change a toilet flapper, fill valve, or supply line hose when the shutoff works.</li>
<li>Replace a faucet aerator or cartridge if the valve is shut off and the parts match.</li>
<li>Patch a small drywall hole, prime it, and paint it to match.</li>
<li>Adjust a sticking hinged door, replace a strike plate, or tighten loose hinges.</li>
<li>Replace an HVAC filter and clear furniture away from vents.</li>
<li>Swap a light switch or outlet only with the breaker off and a tester in hand.</li>
</ul>
<p>The last item has a condition: if you are not confident testing for power, do not do it. A fixture swap is a common first project, but it is still live electrical work.</p>

<h2>Where the line moves to a pro</h2>
<ul>
<li>Gas lines, gas appliances, and anything connected to a gas meter.</li>
<li>The electrical panel, new circuits, and any work that requires a permit.</li>
<li>Structural changes: removing a wall, adding a beam, or cutting an opening that carries the structure.</li>
<li>Roof work at height, and any repair that needs to open a roof deck.</li>
<li>Asbestos or lead paint in an older home, especially before sanding or demo.</li>
<li>Plumbing that has to be moved, soldered, or connected to a water heater.</li>
<li>Anything that needs a permit, an inspection, or a warranty that covers the work.</li>
</ul>
<p>Tennessee and Knox County rules vary by permit type and by whether the work is in a rental or a single-family home. Call the building department before you assume a job is exempt. A permit is not a substitute for skill, and a contractor is not a substitute for reading the plan.</p>

<h2>Before you start</h2>
<ol>
<li>Turn off the right breaker, valve, or gas supply, and label it so someone does not turn it back on.</li>
<li>Put down drop cloth, ventilate the room, and wear eye and ear protection.</li>
<li>Photograph the open cavity before you cut, so you can see what you are dealing with.</li>
<li>Keep the original fasteners and parts in a bag for the return or the repair.</li>
<li>Set a time limit. If the job passes your first serious attempt, stop and reassess.</li>
</ol>
<p>In an older Knoxville home, assume there may be lead paint, asbestos wrap, or knob-and-tube wiring until you know otherwise. Do not sand or demo suspect material. A small test kit or a lab sample is cheaper than a contaminated house.</p>

<h2>What it costs</h2>
<table>
<thead><tr><th>Service or item</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td>Paint one room with primer and two coats</td><td>$150-$600</td></tr>
<tr><td>Caulk, weatherstrip, and door seals</td><td>$30-$150</td></tr>
<tr><td>Toilet flapper or fill valve</td><td>$15-$80</td></tr>
<tr><td>Faucet cartridge or aerator</td><td>$10-$60</td></tr>
<tr><td>Small drywall patch and touch-up paint</td><td>$20-$100</td></tr>
<tr><td>Hinged door adjustment or strike repair</td><td>$50-$200</td></tr>
<tr><td>HVAC filter and airflow check</td><td>$12-$120</td></tr>
<tr><td>Professional diagnostic visit</td><td>$100-$250</td></tr>
</tbody>
</table>
<p>The low end is materials and your time. The high end is often the damage a failed attempt causes. A $40 faucet cartridge that weeps again and forces a plumber costs more than hiring one for the first attempt. Use the table to plan, not to set a ceiling.</p>

<h2>When to stop mid-job</h2>
<p>Stop if you hit something you did not expect: a wall that is not where the plan says, wiring that is not dead, a pipe that is corroded through, or a smell you cannot place. Stop if the work requires a tool you do not have and a borrow would take longer than a pro visit. Stop if the next step means cutting into a structure. Photograph what you have, keep the area safe, and call someone before the problem grows.</p>

<h2>Knoxville notes</h2>
<p>Humidity drives mold and condensation in closets and behind furniture. A repair that traps moisture without fixing the source will come back. Older homes may have soft floors, uneven framing, or sewer lines that are not where the plans show. A small opening can reveal a much larger problem. That is not a failure of the job. It is the job.</p>
""",
    "before": "Shut off the water, gas, or power before you open anything. If the job needs a permit, a license, or a test you cannot do safely, stop and call a pro. Keep the old parts and a photo of the open cavity.",
    "faqs": [
        ("Can I replace a toilet flapper myself?", "Yes, if the water is shut off and the old part comes out easily. Shut the supply, flush to clear the tank, and compare the new flapper before you install it. If the fill valve is also leaking or the tank is cracked, replace both."),
        ("What repairs usually need a permit?", "Structural changes, new electrical circuits, gas work, and most roofing or exterior alterations. Simple replacements like a faucet or a fixture often do not, but rules vary by city and county. Call the building department and ask about your specific job."),
        ("How do I know if an electrical repair is safe to DIY?", "Only if you can turn off the circuit, test it with a verified tester, and confirm the tester works on a live source first. If you cannot do that, or the work is in the panel, hire a licensed electrician."),
        ("What should I do if I find asbestos or lead paint?", "Stop sanding or demo work and keep people out of the area. Do not sweep or vacuum the dust with a normal vacuum. Use a certified inspector or abatement contractor, and follow their instructions for the test and the cleanup."),
    ],
    "cta_title": "Start with the smallest job you can finish well",
    "cta_text": "Pick one repair from the safe list, buy only the parts you need, and finish it before you take on another. Then decide whether the next job is still a good fit for you.",
    "related": [
        ("Home Repair: How to Plan a Job You Can Finish", "page100_home-repair-home-repairs.html"),
        ("Local Repair Service: How to Choose a Pro Near You", "page111_repair-service-repair-service-near-me.html"),
        ("What a Handyman Will and Won't Take On", "page133_handyman-handyman.html"),
        ("Contractor: Licensing, Scope, and How to Get a Fair Bid", "page140_contractors-contractors.html"),
        ("Home Maintenance: A Room-by-Room Plan for Knoxville Homes", "page113_maintenance-maintenance.html"),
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

redirect_sources = set()
for _line in open(os.path.join(CONTENT, "_redirects"), encoding="utf-8"):
    _line = _line.strip()
    if _line and not _line.startswith("#"):
        redirect_sources.add(_line.split()[0].lstrip("/"))

for p in PAGES:
    h = render(p)
    assert "\u2014" not in h, p["file"] + " has an em dash"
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
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    assert words >= 550, p["file"] + " words " + str(words)
    assert "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9, p["file"] + " cost table"
    assert p["file"] not in redirect_sources, p["file"] + " is a redirect source"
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

# page194 keeps its URL because eight old redirects point at it.
redirects = [
    ("page67_hvac-energy-repair.html", "page62_hvac-energy-repair.html"),
    ("page178_local-home-repairs-local-home-repair-near-me.html", "page111_repair-service-repair-service-near-me.html"),
    ("page77_contractor-contractor-tips.html", "page140_contractors-contractors.html"),
    ("page194_local-home-repairs-local-home-repairs-near-me.html", "page111_repair-service-repair-service-near-me.html"),
]
redir_path = os.path.join(CONTENT, "_redirects")
lines = [ln.rstrip("\n") for ln in open(redir_path, encoding="utf-8")]
existing = {ln.split()[0] for ln in lines if ln.strip() and not ln.startswith("#")}
added = []
for src, dst in redirects:
    if src in existing:
        continue
    lines.append(f"{src} /{dst} 301")
    added.append(src)
with open(redir_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines).rstrip("\n") + "\n")
print("redirects added:", added)
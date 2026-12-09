"""Batch 72: finish the two thin live guides and clean six live descriptions."""
import os
import re

ROOT = "content"

PAGE62 = "page62_hvac-energy-repair.html"
PAGE194 = "page194_refrigerator-refrigerator-repair-guide.html"

PAGE62_SECTION = """<h2>A simple seasonal schedule</h2>
<p>Most HVAC problems show up after a season changes, so a short routine prevents many of them. In spring, replace the filter, clear the outdoor unit, and check the insulation on the refrigerant lines. Before summer, clean the coils and confirm the thermostat switches to cooling.</p>
<p>In fall, switch the system to heating and check the filter again. Weatherstrip doors and windows, keep vents clear, and know where the shutoff valve is. In winter, protect pipes in unconditioned spaces and watch for ice on the outdoor unit.</p>
<p>Write the date on each filter and each service visit. A log makes it easier to spot a pattern, such as a filter that clogs fast or a system that loses efficiency after a cold snap.</p>
"""

PAGE194_SECTION = """<h2>What to have ready for a service call</h2>
<p>A technician can diagnose faster when you bring the right details. Have the model and serial numbers from the fridge's interior wall or door frame, a photo of the display if it shows an error, and a note of when the problem started and what changed before it.</p>
<p>Mention the age of the unit, the last repair, and whether it has an ice maker or water line. Keep a receipt or warranty nearby if you have one. Clear space in front of the fridge, and turn it off only if the technician asks; leaving it running can hide a fault.</p>
"""

DESCRIPTIONS = {
    "page04-hvac-filter.html": "Change your HVAC air filter in minutes. Find the filter slot, measure the size, and know when to replace it. A dirty filter restricts airflow and raises costs.",
    "page12-pests.html": "Identify and handle common home pests such as rodents, ants, wasps, spiders, and mosquitoes. Safe removal, prevention, and when to call a professional.",
    "page19-garden-bed.html": "Build a raised garden bed that drains well and fits your space. Choose lumber, set level beds, fill the right soil, and plant with room to grow. Measure twice.",
    "page33_hvac-duct-repair.html": "Fix poor airflow and noisy or leaking ducts with practical checks and repairs. Seal joints, insulate runs, and know when a duct replacement is worth the cost.",
    "page42_hvac-hvac-maintenance.html": "A plain-English guide to how an HVAC system works, common problems, routine care, and when to call a technician in Knoxville and the surrounding area.",
    "page60_hvac-security-system.html": "Diagnose and fix common home security problems, from dead batteries and false alarms to sensor and wiring faults. Include safety steps and when to call a pro.",
}


def body_words(path):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())


def insert_before_faq(path, section):
    t = open(path, encoding="utf-8").read()
    needle = "<h2>Frequently asked questions</h2>"
    assert t.count(needle) == 1, (path, t.count(needle))
    t = t.replace(needle, section + needle, 1)
    open(path, "w", encoding="utf-8").write(t)


def set_description(path, desc):
    t = open(path, encoding="utf-8").read()
    pattern = re.compile(r'(<meta[^>]*name="description"[^>]*content=")([^"]*)(")', re.I)
    if not pattern.search(t):
        pattern = re.compile(r'(<meta[^>]*content=")([^"]*)("[^>]*name="description")', re.I)
    new, n = pattern.subn(lambda m: m.group(1) + desc + m.group(3), t, count=1)
    assert n == 1, (path, "description not found")
    open(path, "w", encoding="utf-8").write(new)


def main():
    p62 = os.path.join(ROOT, PAGE62)
    p194 = os.path.join(ROOT, PAGE194)
    insert_before_faq(p62, PAGE62_SECTION)
    insert_before_faq(p194, PAGE194_SECTION)

    t194 = open(p194, encoding="utf-8").read()
    assert "Often a airflow" in t194
    t194 = t194.replace("Often a airflow", "Often an airflow")
    open(p194, "w", encoding="utf-8").write(t194)

    for f, desc in DESCRIPTIONS.items():
        set_description(os.path.join(ROOT, f), desc)

    for f in [PAGE62, PAGE194] + list(DESCRIPTIONS):
        print(f, "body", body_words(os.path.join(ROOT, f)), "desc", len(DESCRIPTIONS.get(f, "")) or "kept")


if __name__ == "__main__":
    main()
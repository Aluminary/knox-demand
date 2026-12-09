"""Batch 73: add depth to the three thinnest live guides and clean live metadata."""
import os
import re

ROOT = "content"

PAGE11 = "page11-lawn.html"
PAGE36 = "page36_hvac-furnace-repair.html"
PAGE33 = "page33_hvac-duct-repair.html"

LAWN_SECTION = """<h2>A seasonal routine that prevents most problems</h2>
<p>Most lawn failures repeat, so a short calendar beats guesswork. In early spring, test the soil, core-aerate compacted areas, and overseed thin spots once the soil has warmed and the grass is actively growing. Mow high and sharpen the blade before the first cut of the season.</p>
<p>In summer, water deeply one or two times a week instead of a light daily sprinkle, and mow often enough to remove no more than a third of the blade. Keep a log of watering, mowing, and any treatment so you can spot patterns. If grubs or disease appear, confirm the cause before treating; the wrong product wastes money and can hurt the lawn.</p>
<p>In fall, aerate, overseed, and fertilize only if a soil test supports it. Rake or mulch leaves so the grass gets light and air, and keep foot traffic off frozen or saturated ground. In winter, plan the next soil test and seed choice while the lawn is dormant.</p>
"""

FURNACE_SECTION = """<h2>When a furnace keeps short-cycling</h2>
<p>Short-cycling means the system heats, shuts off, and starts again before the house is warm. Note how long each run lasts and how often it restarts, because that pattern tells a technician more than a single symptom.</p>
<p>Check the easy causes first: a clogged filter, a thermostat set to a temperature the room has already reached, or a power switch that is off. A dirty flame sensor can cause repeated ignition and shutoff, and a pressure switch or inducer fault can trip the safety circuit. An oversized furnace may also satisfy the house too quickly and cycle often.</p>
<p>Before a service call, have the model and serial numbers, the error code if the control board shows one, the age of the system, and a short log of run and cycle times. Do not keep resetting a furnace that will not stay lit; repeated starts can make a fault worse.</p>
"""

DUCT_SECTION = """<h2>A room-by-room airflow check</h2>
<p>Walk the house with a tissue or a small anemometer and hold it at each supply vent. Note which rooms feel weak, which feel strong, and whether the difference is noticeable at the vent or only on a cold morning. Compare return grilles too; a return that is blocked or undersized can starve a system even when every supply vent is open.</p>
<p>Check the air handler and filter, then look at accessible duct runs in the attic, basement, or crawlspace. Look for crushed flex duct, disconnected joints, and ducts that run through unconditioned space without insulation. Write down the room names and the airflow you feel; a technician can use that list to focus the diagnosis instead of checking the whole house.</p>
<p>If one or two rooms are always weak while the rest are fine, the issue may be balancing or a closed damp wing rather than a single leak. Ask for a load calculation or a room-by-room report before approving a full duct replacement.</p>
"""

DESCRIPTIONS = {
    "page08-electrical.html": "How to Fix a Tripped Circuit Breaker. Diagnose the problem, fix what you safely can, and know when to call a licensed pro. A guide for Knoxville homeowners.",
    "page11-lawn.html": "How to Fix Common Lawn Problems. Diagnose the problem, fix what you safely can, and know when to call a licensed pro. A guide for Knoxville homeowners.",
    "page17-bathroom-sink.html": "How to Fix a Bathroom Sink Leak. Diagnose the problem, fix what you safely can, and know when to call a licensed pro. A guide for Knoxville homeowners.",
    "page146_appliances-appliance-repair-guide.html": "How to Repair Common Home Appliances. Diagnose the problem, fix what you safely can, and know when to call a licensed pro. A practical guide for Knoxville.",
    "page36_hvac-furnace-repair.html": "How to Repair a Furnace. Diagnose the problem, fix what you safely can, and know when to call a licensed pro. A practical guide for Knoxville homeowners.",
}

OG_DESCRIPTION = "How to Fix a Home Security System Problem. Diagnose the issue, fix what you safely can, and know when to call a licensed pro. A guide for Knoxville homeowners."


def read(path):
    return open(path, encoding="utf-8").read()


def write(path, text):
    open(path, "w", encoding="utf-8").write(text)


def body_words(path):
    t = read(path)
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())


def insert_before_faq(path, section, marker):
    t = read(path)
    if marker in t:
        print("already inserted:", path)
        return
    needle = "<h2>Frequently asked questions</h2>"
    assert t.count(needle) == 1, (path, t.count(needle))
    write(path, t.replace(needle, section + needle, 1))


def set_meta(path, attr, new):
    t = read(path)
    pattern = re.compile(
        r'(<meta[^>]*name="' + attr + r'"[^>]*content=")([^"]*)(")', re.I
    )
    if not pattern.search(t):
        pattern = re.compile(
            r'(<meta[^>]*content=")([^"]*")([^>]*name="' + attr + r'")', re.I
        )
    new_text, n = pattern.subn(lambda m: m.group(1) + new + m.group(3), t, count=1)
    assert n == 1, (path, attr)
    write(path, new_text)


def set_property(path, attr, new):
    t = read(path)
    pattern = re.compile(
        r'(<meta[^>]*property="' + attr + r'"[^>]*content=")([^"]*)(")', re.I
    )
    if not pattern.search(t):
        pattern = re.compile(
            r'(<meta[^>]*content=")([^"]*")([^>]*property="' + attr + r'")', re.I
        )
    new_text, n = pattern.subn(lambda m: m.group(1) + new + m.group(3), t, count=1)
    assert n == 1, (path, attr)
    write(path, new_text)


def main():
    insert_before_faq(os.path.join(ROOT, PAGE11), LAWN_SECTION, "A seasonal routine that prevents most problems")
    insert_before_faq(os.path.join(ROOT, PAGE36), FURNACE_SECTION, "When a furnace keeps short-cycling")
    insert_before_faq(os.path.join(ROOT, PAGE33), DUCT_SECTION, "A room-by-room airflow check")

    for page, desc in DESCRIPTIONS.items():
        assert 150 <= len(desc) <= 160, (page, len(desc), desc)
        set_meta(os.path.join(ROOT, page), "description", desc)

    og_desc = OG_DESCRIPTION
    assert 150 <= len(og_desc) <= 160, (len(og_desc), og_desc)
    set_property(os.path.join(ROOT, "page60_hvac-security-system.html"), "og:description", og_desc)

    # Replace links to consolidated pages with their live canonical targets.
    fixes = {
        "about.html": (
            'href="/page129_maintenance-maintenance-providers.html"',
            'href="/page113_maintenance-maintenance.html"',
        ),
        "privacy.html": (
            'href="/page194_handyman-handyman.html"',
            'href="/page133_handyman-handyman.html"',
        ),
    }
    for page, (old, new) in fixes.items():
        path = os.path.join(ROOT, page)
        t = read(path)
        if new in t:
            print("link already fixed:", page)
            continue
        assert old in t, (page, old)
        write(path, t.replace(old, new, 1))

    for page in [PAGE11, PAGE36, PAGE33] + list(DESCRIPTIONS) + ["page60_hvac-security-system.html"]:
        print(page, "body", body_words(os.path.join(ROOT, page)))

    for page, desc in DESCRIPTIONS.items():
        print("desc", page, len(desc))
    print("og desc", len(og_desc))


if __name__ == "__main__":
    main()
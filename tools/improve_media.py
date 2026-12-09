#!/usr/bin/env python3
"""
Media pass for Knox Demand:
  1. Give every guide page its own gallery image (pg####) as the hero instead of
     a reused/placeholder graphic.
  2. Insert one picture into every step of every `<ol class="steps">`.
  3. Replace the 151-page "Trusted resources" link farm with a category safety tip.

Usage: python3 tools/improve_media.py [--apply]
"""
import hashlib
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"
APPLY = "--apply" in sys.argv

data = json.loads((ROOT / "gallery-data.json").read_text())
by_file = {e["file"]: e for e in data}

# pg#### image pool per category (the guide's own image is excluded per page)
cat_images = {}
for e in data:
    cat_images.setdefault(e["cat"], []).append(e["img"])

# Adjacent categories used only when a category has too few images of its own.
FALLBACK = {
    "Lawn & Garden": ["Exterior", "Interior & Structure", "Home Repair"],
    "Electrical": ["Safety & Security", "Home Repair"],
    "Buying & Selling": ["Home Repair", "Interior & Structure"],
    "Pest Control": ["Safety & Security", "Home Repair"],
}

SAFETY = {
    "Plumbing": "Shut off the water at the main valve before you open any pipe, and put a bucket or towel under the work area.",
    "HVAC & Climate": "Turn the system off at the breaker before touching wiring, and let the equipment cool before you reach in.",
    "Electrical": "Flip the breaker and test the circuit with a non-contact tester before you touch a wire.",
    "Roofing & Weather": "Stay off the roof in wet or windy conditions, and use fall protection if the job requires height.",
    "Exterior": "Check for rot, sharp edges, and loose fasteners before you pull or cut anything.",
    "Pest Control": "Keep pets and children out of the treatment area until the label says it is safe to return.",
    "Interior & Structure": "Support anything you remove before it falls, and check for wiring and pipes inside the wall.",
    "Safety & Security": "Test alarms and locks monthly, and keep codes and spare keys out of plain sight.",
    "Lawn & Garden": "Apply treatments when pollinators are inactive, and store products out of reach.",
    "Buying & Selling": "Get inspections and estimates in writing before you sign anything.",
    "Home Repair": "Turn off power or water at the source before you start, and know where the shutoff is.",
}

DESC = {
    "Plumbing": ["img-plumbing.jpg", "img-toilet.jpg", "img-kitchen-sink.jpg",
                "img-garbage-disposal.jpg", "img-water-heater.jpg", "img-boiler.jpg"],
    "HVAC & Climate": ["img-air-conditioner.jpg", "img-air-filter.jpg", "img-furnace.jpg",
                     "img-thermostat.jpg", "img-heat-pump.jpg", "img-garage-heater.jpg",
                     "img-ventilation.jpg", "img-air-duct.jpg", "img-air-vent.jpg"],
    "Electrical": ["img-light-fixture.jpg", "img-diy-tools.jpg", "img-handyman-tools.jpg"],
    "Roofing & Weather": ["img-chimney.jpg", "img-siding.jpg", "img-window.jpg", "img-fireplace.jpg"],
    "Exterior": ["img-wooden-deck.jpg", "img-wooden-stairs.jpg", "img-railing.jpg",
               "img-siding.jpg", "img-window.jpg"],
    "Interior & Structure": ["img-sofa.jpg", "img-carpet.jpg", "img-mattress.jpg",
                          "img-wood-floor.jpg", "img-storage.jpg", "img-appliance.jpg"],
    "Safety & Security": ["img-security-camera.jpg", "img-security-system.jpg"],
    "Home Repair": ["img-diy-tools.jpg", "img-handyman-tools.jpg", "img-home-repair.jpg",
                  "img-home-improvement.jpg", "img-contractor.jpg", "img-repair-service.jpg",
                  "img-local-repairs.jpg", "img-appliance.jpg", "img-oven.jpg",
                  "img-refrigerator.jpg", "img-washing-machine.jpg", "img-clothes-dryer.jpg",
                  "img-fireplace.jpg", "img-garage-heater.jpg"],
    "Lawn & Garden": [],
    "Buying & Selling": [],
}

# Keep only files that actually exist.
for cat, imgs in DESC.items():
    DESC[cat] = [i for i in imgs if (ROOT / i).exists()]


def build_pool(cat, own_img, page_name=""):
    import hashlib
    seed = int(hashlib.md5((cat + "|" + page_name).encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)

    def shuffled(items):
        out = list(items)
        rng.shuffle(out)
        return out

    pool = []
    # category-specific images first, then adjacent categories only if needed
    for c in [cat] + FALLBACK.get(cat, []):
        for img in DESC.get(c, []):
            if img != own_img and img not in pool:
                pool.append(img)
        for img in shuffled(cat_images.get(c, [])):
            if img != own_img and img not in pool:
                pool.append(img)
    return pool


def set_attr(tag, attr, value):
    if re.search(rf'\b{attr}="[^"]*"', tag):
        return re.sub(rf'(\b{attr}=")[^"]*(")', rf'\g<1>{value}\g<2>', tag, count=1)
    return tag[:-2] + f' {attr}="{value}">'


def swap_hero(text, entry):
    """Replace the first <img> with the guide's gallery image."""
    m = re.search(r"<img\b[^>]*>", text, flags=re.I)
    if not m:
        return text, False
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag, flags=re.I)
    if not src or src.group(1) == entry["img"] or src.group(1) == "logo.png":
        return text, False
    new_tag = set_attr(tag, "src", entry["img"])
    new_tag = set_attr(new_tag, "width", "800")
    new_tag = set_attr(new_tag, "height", "450")
    text = text[:m.start()] + new_tag + text[m.end():]
    # social preview images
    for attr in (r'property="og:image"', r'name="image"'):
        text = re.sub(
            rf'(<meta[^>]*{attr}[^>]*content=")[^"]*(")',
            rf'\g<1>{entry["img"]}\g<2>',
            text,
            count=1,
            flags=re.I,
        )
    return text, True


def replace_trusted(text, cat):
    tip = SAFETY.get(cat, SAFETY["Home Repair"])
    callout = (
        '<div style="margin:24px 0;padding:16px 18px;background:#fff4e5;'
        'border:1px solid #f0c36d;border-radius:10px;">'
        '<h3 style="margin:0 0 6px;font-size:16px;color:#8a4b00;">Safety first</h3>'
        f'<p style="margin:0;font-size:15px;color:#7a4a12;">{tip}</p>'
        "</div>"
    )
    pat = re.compile(
        r'<div style="margin:28px 0;padding:18px 20px;background:#f5f7f9;[^"]*">\s*'
        r'<h2[^>]*>Trusted resources</h2>.*?</div>',
        re.S,
    )
    new, n = pat.subn(callout, text, count=1)
    return new, n == 1


def add_step_images(text, pool, own_img):
    used = set()
    counter = {"n": 0}
    swaps = {"count": 0}

    def pick():
        for img in pool:
            if img != own_img and img not in used:
                used.add(img)
                return img
        # pool exhausted: reuse the first available rather than fail
        for img in pool:
            if img != own_img:
                used.add(img)
                return img
        return None

    def repl_li(m):
        li = m.group(0)
        if "<img" in li.lower():
            return li
        img = pick()
        if not img:
            return li
        counter["n"] += 1
        plain = re.sub(r"<[^>]+>", " ", li)
        plain = re.sub(r"\s+", " ", plain).strip()
        alt = f"Step {counter['n']}: {plain[:140]}"
        alt = alt.replace('"', "&quot;")
        tag = (
            f'<img class="step-img" src="{img}" alt="{alt}" width="800" height="450" '
            'loading="lazy" decoding="async" '
            'style="display:block;width:100%;height:auto;margin:10px 0 2px;border-radius:10px;">'
        )
        swaps["count"] += 1
        return li[:-5] + tag + "</li>"

    # process every steps block, numbering steps continuously per page
    def repl_block(m):
        block = m.group(0)
        return re.sub(r"<li\b.*?</li>", repl_li, block, flags=re.S | re.I)

    text = re.sub(r'<ol class="steps"[^>]*>.*?</ol>', repl_block, text, flags=re.S | re.I)
    return text, swaps["count"]


hero_ok = hero_skip = callouts = step_pages = step_imgs = 0
missing_pool = []

for p in sorted(ROOT.glob("*.html")):
    entry = by_file.get(p.name)
    text = p.read_bytes().decode("utf-8", errors="replace")
    orig = text

    if entry:
        text, did = swap_hero(text, entry)
        if did:
            hero_ok += 1
        else:
            hero_skip += 1

    text, did = replace_trusted(text, entry["cat"] if entry else "Home Repair")
    if did:
        callouts += 1

    if '<ol class="steps"' in text.lower():
        cat = entry["cat"] if entry else "Home Repair"
        own = entry["img"] if entry else ""
        pool = build_pool(cat, own, p.name)
        if len(pool) < 5:
            missing_pool.append((p.name, cat, len(pool)))
        text, n = add_step_images(text, pool, own)
        if n:
            step_pages += 1
            step_imgs += n

    if text != orig:
        if APPLY:
            p.write_bytes(text.encode("utf-8"))
        else:
            # dry run: still report
            pass

print(f"APPLY={APPLY}")
print(f"hero swaps: {hero_ok} (already correct/skipped: {hero_skip})")
print(f"trusted blocks replaced: {callouts}")
print(f"pages with step images: {step_pages}")
print(f"step images inserted: {step_imgs}")
print(f"pages with thin pools: {len(missing_pool)}", missing_pool[:5])
#!/usr/bin/env python3
"""
Second media pass: steps that don't use <ol class="steps">.

Handles:
  - <h3>Step N: ...</h3> sections (one picture per step heading)
  - <div class="steps">...<li>...</li>...</div>
  - plain <ol>...<li>...</ol> step lists

Usage: python3 tools/add_step_images_variants.py [--apply]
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
cat_images = {}
for e in data:
    cat_images.setdefault(e["cat"], []).append(e["img"])

FALLBACK = {
    "Lawn & Garden": ["Exterior", "Interior & Structure", "Home Repair"],
    "Electrical": ["Safety & Security", "Home Repair"],
    "Buying & Selling": ["Home Repair", "Interior & Structure"],
    "Pest Control": ["Safety & Security", "Home Repair"],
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
}
for cat, imgs in DESC.items():
    DESC[cat] = [i for i in imgs if (ROOT / i).exists()]


def build_pool(cat, own_img, page_name):
    seed = int(hashlib.md5((cat + "|" + page_name).encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)

    def shuffled(items):
        out = list(items)
        rng.shuffle(out)
        return out

    pool = []
    for c in [cat] + FALLBACK.get(cat, []):
        for img in DESC.get(c, []):
            if img != own_img and img not in pool:
                pool.append(img)
        for img in shuffled(cat_images.get(c, [])):
            if img != own_img and img not in pool:
                pool.append(img)
    return pool


def img_tag(img, alt):
    alt = alt.replace('"', "&quot;")
    return (
        f'<img class="step-img" src="{img}" alt="{alt}" width="800" height="450" '
        'loading="lazy" decoding="async" '
        'style="display:block;width:100%;height:auto;margin:10px 0 2px;border-radius:10px;">'
    )


def process_li_block(block, pool, used, counter):
    start = counter["n"]

    def pick():
        for img in pool:
            if img not in used:
                used.add(img)
                return img
        return None

    def repl(m):
        li = m.group(0)
        if "<img" in li.lower():
            return li
        img = pick()
        if not img:
            return li
        counter["n"] += 1
        plain = re.sub(r"<[^>]+>", " ", li)
        plain = re.sub(r"\s+", " ", plain).strip()
        return li[:-5] + img_tag(img, f"Step {counter['n']}: {plain[:140]}") + "</li>"

    new = re.sub(r"<li\b.*?</li>", repl, block, flags=re.S | re.I)
    return new, counter["n"] - start


def process_page(p):
    entry = by_file.get(p.name)
    cat = entry["cat"] if entry else "Home Repair"
    own = entry["img"] if entry else ""
    pool = build_pool(cat, own, p.name)
    used = set()
    counter = {"n": 0}
    text = p.read_bytes().decode("utf-8", errors="replace")
    orig = text
    added = 0

    h3s = [m for m in re.finditer(r"<h[3][^>]*>.*?</h3\s*>", text, flags=re.I | re.S)
           if re.search(r"Step", m.group(0), flags=re.I)]

    if h3s:
        # insert in document order so step numbers are correct; only skip
        # when an image immediately follows the heading
        parts = []
        last = 0
        for m in h3s:
            parts.append(text[last:m.end()])
            tail = text[m.end():m.end() + 200]
            if re.match(r'\s*<img class="step-img"', tail, flags=re.S):
                last = m.end()
                continue
            img = next((i for i in pool if i not in used), None)
            if not img:
                last = m.end()
                continue
            used.add(img)
            counter["n"] += 1
            alt = f"Step {counter['n']}: {re.sub(r'<[^>]+>', '', m.group(0))[:140]}"
            parts.append(img_tag(img, alt))
            last = m.end()
            added += 1
        parts.append(text[last:])
        text = "".join(parts)
    else:
        # <div class="steps">...</div>
        def div_repl(m):
            nonlocal added
            new, n = process_li_block(m.group(0), pool, used, counter)
            added += n
            return new

        text = re.sub(r'<div class="steps">.*?</div>', div_repl, text, flags=re.S | re.I)

        # plain <ol> step lists (not <ol class="steps">)
        def ol_repl(m):
            nonlocal added
            new, n = process_li_block(m.group(0), pool, used, counter)
            added += n
            return new

        text = re.sub(r'<ol(?![^>]*class)[^>]*>.*?</ol>', ol_repl, text, flags=re.S | re.I)

    if text != orig and APPLY:
        p.write_bytes(text.encode("utf-8"))
    return added


total = 0
pages = 0
for p in sorted(ROOT.glob("*.html")):
    n = process_page(p)
    if n:
        total += n
        pages += 1
print(f"APPLY={APPLY} pages_changed={pages} step_images_added={total}")
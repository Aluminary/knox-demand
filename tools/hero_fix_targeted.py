#!/usr/bin/env python3
"""Targeted hero fix: replace heroes whose topic is a specific DIFFERENT topic
with the best keyword-scored stock image. Skips generic pg images and SVG.
"""
import json
import os
import re
import shutil
from collections import Counter

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')

from PIL import Image, ImageOps

BACKUP = os.path.join(CONTENT_DIR, 'image_fix_backup')
HERO_DIR = os.path.join(CONTENT_DIR, 'heroes')

TOPIC_KEYWORDS = {
    'hvac': ['hvac', 'furnace', 'air-conditioner', 'air duct', 'air-duct', 'air filter',
             'air-filter', 'air vent', 'air-vent', 'heat pump', 'heat-pump', 'thermostat',
             'ventilation', 'garage heater', 'garage-heater', 'energy efficient',
             'energy-efficient'],
    'plumbing': ['plumbing', 'faucet', 'toilet', 'kitchen sink', 'kitchen-sink', 'drain',
             'pipe', 'leak', 'clog', 'water heater', 'water-heater', 'garbage disposal',
             'garbage-disposal', 'sink'],
    'electrical': ['electrical', 'breaker', 'outlet', 'wiring', 'light fixture',
             'light-fixture', 'panel', 'security camera', 'security-camera',
             'security system', 'security-system'],
    'roof': ['roof', 'gutter', 'shingle', 'chimney', 'fireplace'],
    'siding': ['siding', 'window', 'front door', 'front-door', 'railing', 'wooden deck',
             'wooden-deck', 'wood floor', 'wood-floor', 'wooden stairs', 'wooden-stairs',
             'door'],
    'dry_cleaning': ['dry cleaning', 'dry-cleaning', 'clothes dryer', 'clothes-dryer',
             'fabric', 'clothing'],
    'handyman': ['handyman tools', 'handyman-tools', 'repair service', 'repair-service',
             'contractor', 'local repairs', 'local-repairs', 'home repair', 'home-repair',
             'diy tools', 'diy-tools', 'home services', 'home-services'],
    'appliance': ['appliance', 'refrigerator', 'washing machine', 'washing-machine', 'oven'],
    'pest': ['pest'],
    'mattress': ['mattress', 'toddler bed', 'toddler-bed'],
    'carpet': ['carpet'],
    'pool': ['swimming pool', 'swimming-pool'],
    'storage': ['storage'],
    'hearing': ['hearing aid', 'hearing-aid'],
    'electronics': ['computer', 'mobile phone', 'mobile-phone', 'smartphone', 'television',
             'wristwatch', 'eyeglasses', 'jewelry', 'shoes'],
    'maintenance': ['home maintenance', 'home-maintenance', 'home improvement',
             'home-improvement', 'insulation'],
}

def norm(s):
    return s.lower().replace('_', '-')

def filename_topic(filename):
    stem = os.path.basename(filename).lower()
    stem = re.sub(r'-\d{4}x\d{4}\.jpg$', '', stem)
    if re.fullmatch(r'pg\d+\.jpg', stem) or re.fullmatch(r'pg\d+-\d+x\d+\.jpg', stem):
        return 'generic'
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if norm(kw) in norm(stem):
                scores[cat] += 1
    return scores.most_common(1)[0][0] if scores else 'generic'

def page_topic(title, h1=''):
    text = norm(f'{title} {h1}')
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if norm(kw) in text:
                scores[cat] += 1
    return scores.most_common(1)[0][0] if scores else 'generic'

def stem_of(filename):
    return re.sub(r'-\d{4}x\d{4}\.jpg$', '', os.path.basename(filename).lower())

def score_image(filename, title, h1, body):
    stem = stem_of(filename)
    score = 0
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if norm(kw) in norm(stem):
                if norm(kw) in norm(title):
                    score += 10
                elif norm(kw) in norm(h1):
                    score += 5
                elif norm(kw) in norm(body):
                    score += 2
                else:
                    score += 1
    return score

def make_hero_variant(src):
    name = os.path.splitext(os.path.basename(src))[0] + '-1920x1080.jpg'
    out = os.path.join(HERO_DIR, name)
    if not os.path.exists(out):
        with Image.open(os.path.join(CONTENT_DIR, src)) as im:
            im = ImageOps.exif_transpose(im).convert('RGB')
            im = ImageOps.fit(im, (1920, 1080), method=Image.LANCZOS)
            im.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
    return os.path.join('heroes', name)

def hero_topic_of(hero):
    """Topic of the current hero, treating heroes/ prefix and size suffix away."""
    base = os.path.basename(hero)
    stem = re.sub(r'-\d{4}x\d{4}\.jpg$', '', base)
    if re.fullmatch(r'pg\d+\.jpg', stem) or re.fullmatch(r'pg\d+-\d+x\d+\.jpg', stem):
        return 'generic'
    return filename_topic(base)

def main():
    img_files = [f for f in os.listdir(CONTENT_DIR)
                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    stock = [f for f in img_files if filename_topic(f) != 'generic']

    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    os.makedirs(HERO_DIR, exist_ok=True)
    os.makedirs(BACKUP, exist_ok=True)

    fixed = []
    skipped = []

    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()
        title_m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        title = title_m.group(1).strip() if title_m else ''
        h1_m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S | re.I)
        h1 = re.sub(r'<[^>]+>', '', h1_m.group(1)).strip() if h1_m else ''
        body_html = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
        body_text = re.sub(r'<[^>]+>', ' ', body_html)
        body_text = re.sub(r'\s+', ' ', body_text)
        pt = page_topic(title, h1)

        hero = None
        for img in re.findall(r'<img[^>]*>', html, re.I):
            if 'step-img' in img.lower():
                continue
            src_m = re.search(r'src=["\']([^"\']+)["\']', img, re.I)
            if src_m:
                hero = src_m.group(1)
                break
        if hero is None or hero.lower().endswith('.svg'):
            continue

        htopic = hero_topic_of(hero)
        if htopic == pt or pt == 'generic':
            continue
        # Only fix when the current hero is a SPECIFIC wrong topic (not generic)
        if htopic == 'generic':
            continue

        best, best_score = None, 0
        for f in stock:
            s = score_image(f, title, h1, body_text)
            if s > best_score:
                best, best_score = f, s
        if best_score < 3:
            skipped.append((page, hero, f'no strong stock match (score {best_score})'))
            continue

        try:
            rel = make_hero_variant(best)
        except Exception as e:
            skipped.append((page, hero, f'variant failed: {e}'))
            continue

        new_html = html.replace(hero, rel, 1)
        idx = new_html.find(rel)
        seg = new_html[idx:idx + 3000]
        seg2 = re.sub(r'width="\d+"', 'width="1920"', seg, count=1)
        seg2 = re.sub(r'height="\d+"', 'height="1080"', seg2, count=1)
        new_html = new_html[:idx] + seg2 + new_html[idx + 3000:]
        shutil.copy2(path, os.path.join(BACKUP, page))
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_html)
        fixed.append((page, hero, rel))

    with open(os.path.join(CONTENT_DIR, 'hero_fix_targeted.json'), 'w', encoding='utf-8') as f:
        json.dump({'fixed_count': len(fixed), 'fixed': fixed,
                   'skipped': [{'page': a, 'hero': b, 'reason': c} for a, b, c in skipped]},
                  f, indent=2)
    print(f'Targeted hero fixes: {len(fixed)}')
    print(f'Skipped: {len(skipped)}')

if __name__ == '__main__':
    main()

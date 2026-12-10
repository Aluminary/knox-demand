#!/usr/bin/env python3
"""Verify current hero state: for each page, hero src, its category, and whether
it matches the page topic. Reports true remaining mismatches after all fixes."""
import json
import os
import re
from collections import Counter

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')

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

def main():
    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    report = []
    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()
        title_m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        title = title_m.group(1).strip() if title_m else ''
        h1_m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S | re.I)
        h1 = re.sub(r'<[^>]+>', '', h1_m.group(1)).strip() if h1_m else ''
        pt = page_topic(title, h1)

        hero = None
        for img in re.findall(r'<img[^>]*>', html, re.I):
            if 'step-img' in img.lower():
                continue
            src_m = re.search(r'src=["\']([^"\']+)["\']', img, re.I)
            if src_m:
                hero = src_m.group(1)
                break
        if hero is None:
            continue
        # topical from final filename (heroes/xxx-1920x1080.jpg strips to xxx)
        base = os.path.basename(hero)
        stem = re.sub(r'-\d{4}x\d{4}\.jpg$', '', base)
        itopic = 'generic'
        if not re.fullmatch(r'pg\d+\.jpg', stem) and not re.fullmatch(r'pg\d+-\d+x\d+\.jpg', stem):
            for cat, keywords in TOPIC_KEYWORDS.items():
                for kw in keywords:
                    if norm(kw) in norm(stem):
                        itopic = cat
                        break
                if itopic != 'generic':
                    break
        report.append({'page': page, 'page_topic': pt, 'hero': hero, 'hero_topic': itopic,
                       'match': itopic == pt or pt == 'generic'})

    with open(os.path.join(CONTENT_DIR, 'hero_verification.json'), 'w', encoding='utf-8') as f:
        json.dump({'pages': len(report),
                   'mismatch_count': sum(1 for r in report if not r['match']),
                   'pages': report}, f, indent=2)
    mism = [r for r in report if not r['match']]
    print(f'Pages verified: {len(report)}')
    print(f'Remaining hero mismatches: {len(mism)}')
    for r in mism[:20]:
        print(f"  {r['page']:55} topic={r['page_topic']:14} hero={r['hero_topic']:14} {r['hero']}")

if __name__ == '__main__':
    main()

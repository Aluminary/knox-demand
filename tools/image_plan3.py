#!/usr/bin/env python3
"""Image catalog + hero matching with precise keyword scoring.

Fixes: 'home' removed from generic maintenance keyword; title matches weighted
heavily; recommendation requires a strong score (>=3) or same-topic stock exists.
Outputs image_catalog.json + image_plan.json
"""
import json
import os
import re
from collections import Counter

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')

TOPIC_KEYWORDS = {
    'hvac': ['hvac', 'furnace', 'air-conditioner', 'air-duct', 'air-filter', 'air-vent',
             'heat-pump', 'thermostat', 'ventilation', 'garage-heater', 'energy-efficient'],
    'plumbing': ['plumbing', 'faucet', 'toilet', 'kitchen-sink', 'drain', 'pipe', 'leak',
             'clog', 'water-heater', 'garbage-disposal', 'sink'],
    'electrical': ['electrical', 'breaker', 'outlet', 'wiring', 'light-fixture', 'panel',
             'security-camera', 'security-system'],
    'roof': ['roof', 'gutter', 'shingle', 'chimney', 'fireplace'],
    'siding': ['siding', 'window', 'front-door', 'railing', 'wooden-deck', 'wood-floor',
             'wooden-stairs', 'door'],
    'dry_cleaning': ['dry-cleaning', 'clothes-dryer', 'fabric', 'clothing'],
    'handyman': ['handyman-tools', 'repair-service', 'contractor', 'local-repairs',
             'home-repair', 'diy-tools', 'home-services'],
    'appliance': ['appliance', 'refrigerator', 'washing-machine', 'oven'],
    'pest': ['pest'],
    'mattress': ['mattress', 'toddler-bed'],
    'carpet': ['carpet'],
    'pool': ['swimming-pool'],
    'storage': ['storage'],
    'hearing': ['hearing-aid'],
    'electronics': ['computer', 'mobile-phone', 'smartphone', 'television', 'wristwatch',
             'eyeglasses', 'jewelry', 'shoes'],
    'maintenance': ['home-maintenance', 'home-improvement', 'insulation'],
}

def filename_topic(filename):
    stem = os.path.basename(filename).lower()
    stem = re.sub(r'-\d{4}x\d{4}\.jpg$', '', stem)
    if re.fullmatch(r'pg\d+\.jpg', stem) or re.fullmatch(r'pg\d+-\d+x\d+\.jpg', stem):
        return 'generic'
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if kw in stem:
                scores[cat] += 1
    return scores.most_common(1)[0][0] if scores else 'generic'

def page_topic(title, h1=''):
    text = f'{title} {h1}'.lower()
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                scores[cat] += 1
    return scores.most_common(1)[0][0] if scores else 'generic'

def stem_of(filename):
    return re.sub(r'-\d{4}x\d{4}\.jpg$', '', os.path.basename(filename).lower())

def score_image(filename, title, h1, body):
    stem = stem_of(filename)
    score = 0
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if kw in stem:
                if kw in title.lower():
                    score += 10
                elif kw in h1.lower():
                    score += 5
                elif kw in body.lower():
                    score += 2
                else:
                    score += 1
    return score

def main():
    img_files = [f for f in os.listdir(CONTENT_DIR)
                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    img_topic = {f: filename_topic(f) for f in img_files}
    stock = [f for f in img_files if img_topic[f] != 'generic']

    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    catalog = []
    plan = []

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
        hero_topic = img_topic.get(hero, 'generic') if hero else 'generic'

        best, best_score = None, 0
        for f in stock:
            s = score_image(f, title, h1, body_text)
            if s > best_score:
                best, best_score = f, s
        if best_score < 3:
            best = None

        catalog.append({'page': page, 'page_topic': pt, 'hero': hero, 'hero_topic': hero_topic})
        plan.append({'page': page, 'page_topic': pt, 'hero': hero,
                     'hero_topic': hero_topic,
                     'match': hero_topic == pt or pt == 'generic',
                     'recommended_replacement': best,
                     'replacement_topic': img_topic.get(best, 'generic') if best else None})

    with open(os.path.join(CONTENT_DIR, 'image_catalog.json'), 'w', encoding='utf-8') as f:
        json.dump({'generated_from': len(pages), 'unique_images': len(img_files),
                   'catalog': catalog}, f, indent=2)
    with open(os.path.join(CONTENT_DIR, 'image_plan.json'), 'w', encoding='utf-8') as f:
        json.dump({'pages': plan}, f, indent=2)

    mism = [p for p in plan if not p['match']]
    with_repl = [p for p in mism if p['recommended_replacement']]
    print(f'Pages: {len(plan)}')
    print(f'Hero mismatches: {len(mism)}')
    print(f'With recommended replacement (score>=3): {len(with_repl)}')

if __name__ == '__main__':
    main()

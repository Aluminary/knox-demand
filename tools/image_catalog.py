#!/usr/bin/env python3
"""Catalog every image on every Knox Demand page: src, alt, class, and whether
it matches the page's topic. Outputs image_catalog.json + mismatch report.

Categories derived from filename keywords + page title/H1 topic words.
"""
import json
import os
import re
from collections import Counter, defaultdict

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')
OUT = os.path.join(CONTENT_DIR, 'image_catalog.json')

TOPIC_KEYWORDS = {
    'hvac': ['hvac', 'furnace', 'ac ', 'air conditioning', 'heat pump', 'thermostat', 'vent', 'duct', 'filter'],
    'plumbing': ['plumbing', 'faucet', 'toilet', 'sink', 'drain', 'pipe', 'leak', 'clog', 'water heater'],
    'electrical': ['electrical', 'breaker', 'outlet', 'wiring', 'light', 'lamp', 'panel'],
    'roof': ['roof', 'gutter', 'shingle', 'leak', 'rain', 'storm'],
    'siding': ['siding', 'window', 'door', 'frame', 'trim', 'exterior'],
    'dry_cleaning': ['dry clean', 'dry-cleaning', 'cleaning', 'fabric', 'clothing'],
    'handyman': ['handyman', 'repair service', 'repair-services', 'general repair', 'fix'],
    'maintenance': ['maintenance', 'checklist', 'tips', 'guide'],
    'services': ['services', 'provider', 'contractor', 'near me'],
}

def classify_image(filename, alt_text, page_title):
    """Return (category, confidence) for an image."""
    text = f'{filename} {alt_text} {page_title}'.lower()
    # filename category: strong signal
    stem = os.path.basename(filename).lower()
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if kw in stem:
                scores[cat] += 2
            if kw in alt_text.lower():
                scores[cat] += 1
            if kw in page_title.lower():
                scores[cat] += 1
    if not scores:
        return 'generic', 0
    top = scores.most_common(1)[0]
    return top[0], 1 if top[1] >= 2 else 0

def page_topic(page_title, h1=''):
    text = f'{page_title} {h1}'.lower()
    scores = Counter()
    for cat, keywords in TOPIC_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                scores[cat] += 1
    return scores.most_common(1)[0][0] if scores else 'generic'

def main():
    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    catalog = []
    mismatches = []
    page_counts = defaultdict(lambda: {'images': 0, 'generic': 0, 'mismatch': 0})

    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()
        title_m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        title = title_m.group(1).strip() if title_m else ''
        h1_m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S | re.I)
        h1 = re.sub(r'<[^>]+>', '', h1_m.group(1)).strip() if h1_m else ''
        page_cat = page_topic(title, h1)
        page_counts[page]['page_cat'] = page_cat

        imgs = re.findall(r'<img[^>]*>', html, re.I)
        page_imgs = 0
        for img in imgs:
            src_m = re.search(r'src=["\']([^"\']+)["\']', img, re.I)
            alt_m = re.search(r'alt=["\']([^"\']*)["\']', img, re.I)
            if not src_m:
                continue
            src = src_m.group(1)
            alt = alt_m.group(1) if alt_m else ''
            is_step = 'step-img' in img.lower()
            cat, conf = classify_image(src, alt, title)
            page_imgs += 1
            catalog.append({
                'page': page,
                'src': src,
                'alt': alt[:120],
                'class': 'step' if is_step else 'hero/other',
                'page_topic': page_cat,
                'image_topic': cat,
                'match': (cat == page_cat) or (cat == 'generic'),
                'confidence': conf,
            })
            if not (cat == page_cat) and cat != 'generic':
                mismatches.append({
                    'page': page,
                    'src': src,
                    'alt': alt[:120],
                    'page_topic': page_cat,
                    'image_topic': cat,
                })
        page_counts[page]['images'] = page_imgs

    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump({'generated_from': len(pages), 'images_total': len(catalog),
                   'images': catalog}, f, indent=2)

    with open(os.path.join(CONTENT_DIR, 'image_mismatches.json'), 'w', encoding='utf-8') as f:
        json.dump({'mismatch_count': len(mismatches), 'mismatches': mismatches}, f, indent=2)

    print(f'Cataloged {len(catalog)} images across {len(pages)} pages')
    print(f'Mismatches (image topic != page topic): {len(mismatches)}')

if __name__ == '__main__':
    main()

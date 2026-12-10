#!/usr/bin/env python3
"""Per-page learning layer for Knox Demand skill pipeline.

For each HTML page, extracts a profile:
- title, H1, meta description lengths
- body word count
- funnel stage keywords present (top/middle/bottom funnel)
- business vs home category tag
- section keyword positions: first 25% / middle 50% / last 25% of body
- existing internal links count, sources section present, images used
"""
import json
import os
import re
import sys
from collections import Counter

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')
OUT_PATH = os.path.join(CONTENT_DIR, 'page_profiles.json')

FUNERAL_STAGES = {
    'top': ['how to', 'what is', 'why does', 'guide to', 'step by step', 'beginner'],
    'middle': ['cost', 'repair', 'fix', 'replace', 'diagnose', 'checklist'],
    'bottom': ['near me', 'price', 'best', 'hire', 'booking', 'emergency', 'quote'],
}

BUSINESS_HINTS = {
    'business': ['commercial', 'business', 'contractor', 'rental', 'property management', 'multi-unit', 'hoa'],
    'home': ['homeowner', 'residential', 'single-family', 'apartment', 'renting', 'house'],
}

def tag_business_vs_home(text):
    low = text.lower()
    b_hits = sum(low.count(k) for k in BUSINESS_HINTS['business'])
    h_hits = sum(low.count(k) for k in BUSINESS_HINTS['home'])
    if b_hits > h_hits:
        return 'business'
    if h_hits > b_hits:
        return 'home'
    return 'mixed'

def extract_funnel(text):
    low = text.lower()
    found = {}
    for stage, keywords in FUNERAL_STAGES.items():
        hits = sum(low.count(k) for k in keywords)
        found[stage] = hits
    return found

def section_positions(body_text):
    """Split body into top 25% / middle 50% / bottom 25% and count keyword hits."""
    words = body_text.split()
    total = len(words)
    if total == 0:
        return {'top': {}, 'middle': {}, 'bottom': {}}
    n = total
    top_end = n * 0.25
    bottom_start = n * 0.75
    top_text = ' '.join(words[:int(top_end)])
    middle_text = ' '.join(words[int(top_end):int(bottom_start)])
    bottom_text = ' '.join(words[int(bottom_start):])
    out = {}
    for label, seg in (('top', top_text), ('middle', middle_text), ('bottom', bottom_text)):
        low = seg.lower()
        hits = {}
        for stage, keywords in FUNERAL_STAGES.items():
            hits[stage] = sum(low.count(k) for k in keywords)
        out[label] = hits
    return out

def profile_page(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        html = f.read()
    title = ''
    m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    if m:
        title = m.group(1).strip()
    h1 = ''
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S | re.I)
    if m:
        h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    desc = ''
    m = re.search(r'<meta[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.I)
    if m:
        desc = m.group(1).strip()
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
    body_text = re.sub(r'<[^>]+>', ' ', body)
    body_text = re.sub(r'\s+', ' ', body_text)
    word_count = len(body_text.split())
    images = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html, re.I)
    internal_links = re.findall(r'href=["\'](page[^"\']+\.html)["\']', html, re.I)
    sources_present = 'class="sources"' in html
    combined = f'{title} {h1} {body_text}'
    return {
        'page': os.path.basename(path),
        'title_len': len(title),
        'h1_len': len(h1),
        'desc_len': len(desc),
        'word_count': word_count,
        'category': tag_business_vs_home(combined),
        'funnel_counts': extract_funnel(body_text),
        'funnel_positions': section_positions(body_text),
        'images_count': len(images),
        'internal_links': len(internal_links),
        'has_sources': sources_present,
    }

def main():
    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    profiles = [profile_page(os.path.join(CONTENT_DIR, f)) for f in pages]
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        json.dump({'generated_from': len(pages), 'profiles': profiles}, f, indent=2)
    print(f'Wrote {OUT_PATH}: {len(profiles)} profiles')

if __name__ == '__main__':
    main()

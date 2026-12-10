#!/usr/bin/env python3
"""Hero normalization pass: ensure every hero img is 1920x1080.

For each page, finds the hero (first non-step img). If its source is not already
1920x1080, generates a 1920x1080 center-crop variant in heroes/ and swaps the
src + width/height. Skips SVG heroes. Backs up pages.
"""
import json
import os
import re
import shutil

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')

from PIL import Image, ImageOps

BACKUP = os.path.join(CONTENT_DIR, 'image_fix_backup')
HERO_DIR = os.path.join(CONTENT_DIR, 'heroes')

def hero_variant(src):
    """Return path to 1920x1080 variant for src (creates if needed)."""
    name = os.path.splitext(os.path.basename(src))[0] + '-1920x1080.jpg'
    out = os.path.join(HERO_DIR, name)
    if os.path.exists(out):
        return os.path.join('heroes', name)
    with Image.open(os.path.join(CONTENT_DIR, src)) as im:
        im = ImageOps.exif_transpose(im).convert('RGB')
        im = ImageOps.fit(im, (1920, 1080), method=Image.LANCZOS)
        im.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
    return os.path.join('heroes', name)

def main():
    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    os.makedirs(HERO_DIR, exist_ok=True)
    os.makedirs(BACKUP, exist_ok=True)
    fixed = []
    skipped = []

    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()
        hero = None
        for img in re.findall(r'<img[^>]*>', html, re.I):
            if 'step-img' in img.lower():
                continue
            src_m = re.search(r'src=["\']([^"\']+)["\']', img, re.I)
            if src_m:
                hero = src_m.group(1)
                break
        if not hero:
            continue
        if hero.lower().endswith('.svg'):
            skipped.append((page, hero, 'svg'))
            continue
        src_path = os.path.join(CONTENT_DIR, hero)
        if not os.path.exists(src_path):
            skipped.append((page, hero, 'missing source'))
            continue
        # already 1920x1080?
        with Image.open(src_path) as im:
            if im.size == (1920, 1080):
                continue
        try:
            rel = hero_variant(hero)
        except Exception as e:
            skipped.append((page, hero, f'error: {e}'))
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

    with open(os.path.join(CONTENT_DIR, 'hero_normalize_report.json'), 'w', encoding='utf-8') as f:
        json.dump({'fixed_count': len(fixed), 'fixed': fixed,
                   'skipped': [{'page': a, 'hero': b, 'reason': c} for a, b, c in skipped]},
                  f, indent=2)
    print(f'Hero normalized to 1920x1080: {len(fixed)}')
    print(f'Skipped: {len(skipped)}')

if __name__ == '__main__':
    main()

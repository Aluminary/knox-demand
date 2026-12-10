#!/usr/bin/env python3
"""Fix width/height on img tags whose src is a known replacement.

For every img tag in content pages, if src points to a file in the replacement
map, set width/height to the actual file dimensions. Robust to attribute order.
"""
import json
import os
import re

CONTENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(CONTENT_DIR) != 'content':
    CONTENT_DIR = os.path.join(os.path.dirname(CONTENT_DIR), 'content')

from PIL import Image

def dims(path):
    try:
        with Image.open(os.path.join(CONTENT_DIR, path)) as im:
            return im.size
    except Exception:
        return None

def main():
    with open(os.path.join(CONTENT_DIR, 'image_fix_report.json'), encoding='utf-8') as f:
        report = json.load(f)
    # Build map: new file -> (page, old hero)
    replacements = {}
    for page, old, new, _ in report['fixed']:
        replacements.setdefault(new, []).append(page)

    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    fixed_tags = 0

    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, encoding='utf-8', errors='ignore') as f:
            html = f.read()

        def fix_tag(m):
            nonlocal fixed_tags
            tag = m.group(0)
            src_m = re.search(r'src=["\']([^"\']+)["\']', tag, re.I)
            if not src_m:
                return tag
            src = src_m.group(1)
            if src not in replacements:
                return tag
            d = dims(src)
            if not d:
                return tag
            w, h = d
            fixed_tags += 1
            tag = re.sub(r'width="\d+"', f'width="{w}"', tag, count=1, flags=re.I)
            if not re.search(r'width="\d+"', tag, re.I):
                tag = tag.replace('>', f' width="{w}">', 1)
            tag = re.sub(r'height="\d+"', f'height="{h}"', tag, count=1, flags=re.I)
            if not re.search(r'height="\d+"', tag, re.I):
                tag = tag.replace('>', f' height="{h}">', 1)
            return tag

        new_html = re.sub(r'<img\b[^>]*>', fix_tag, html, flags=re.I)
        if new_html != html:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_html)

    print(f'Corrected width/height on {fixed_tags} img tags')

if __name__ == '__main__':
    main()

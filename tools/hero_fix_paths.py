#!/usr/bin/env python3
"""Fix hero src paths (backslashes -> forward slashes) and set width/height at
the img-tag level for every hero that points into heroes/ or is a replacement."""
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
    pages = sorted(f for f in os.listdir(CONTENT_DIR) if f.endswith('.html'))
    fixed_tags = 0
    path_fixed = 0

    for page in pages:
        path = os.path.join(CONTENT_DIR, page)
        with open(path, encoding='utf-8', errors='ignore') as f:
            html = f.read()
        if '\\' not in html:
            continue
        new_html = html.replace('\\', '/')
        if new_html != html:
            path_fixed += 1
            html = new_html

        def fix_tag(m):
            nonlocal fixed_tags
            tag = m.group(0)
            src_m = re.search(r'src=["\']([^"\']+)["\']', tag, re.I)
            if not src_m:
                return tag
            src = src_m.group(1)
            # Only fix dimensions for hero images in heroes/ (1920x1080)
            if src.startswith('heroes/'):
                d = dims(src)
                if not d:
                    return tag
                w, h = d
                tag = re.sub(r'width="\d+"', f'width="{w}"', tag, count=1, flags=re.I)
                tag = re.sub(r'height="\d+"', f'height="{h}"', tag, count=1, flags=re.I)
                if not re.search(r'width="\d+"', tag, re.I):
                    tag = tag.replace('>', f' width="{w}">', 1)
                if not re.search(r'height="\d+"', tag, re.I):
                    tag = tag.replace('>', f' height="{h}">', 1)
                fixed_tags += 1
            return tag

        final_html = re.sub(r'<img\b[^>]*>', fix_tag, html, flags=re.I)
        if final_html != html:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(final_html)

    print(f'Path-fixed pages: {path_fixed}')
    print(f'Dimension-fixed tags: {fixed_tags}')

if __name__ == '__main__':
    main()

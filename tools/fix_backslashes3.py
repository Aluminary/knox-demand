#!/usr/bin/env python3
"""Replace backslashes in hero paths across all content pages (one-off fix)."""
import os

CONTENT_DIR = '/c/Users/Nathans first comput/knox/content'
BS = chr(92)
OLD = 'heroes' + BS + BS      # heroes\\ (two chars: h,e,r,o,e,s,\, \)
NEW = 'heroes/'               # heroes/

pages = [f for f in os.listdir(CONTENT_DIR) if f.endswith('.html')]
fixed = 0
for page in pages:
    path = os.path.join(CONTENT_DIR, page)
    with open(path, encoding='utf-8', errors='ignore') as f:
        html = f.read()
    if OLD not in html:
        continue
    html = html.replace(OLD, NEW)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    fixed += 1
print(f'Pages fixed: {fixed}')

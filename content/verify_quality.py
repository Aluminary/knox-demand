#!/usr/bin/env python3
import os, re
from pathlib import Path

content_dir = r'C:/Users/Nathans first comput/knox/content'

score_breakdown = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
total_pages = 0
issues_found = {}

for root, dirs, files in os.walk(content_dir):
    for filename in files:
        if not filename.endswith('.html'):
            continue
        
        filepath = os.path.join(root, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        total_pages += 1
        
        # Check alt text on images
        body_start = content.find('<body>')
        if body_start == -1:
            continue
        
        body_text = content[body_start + 6:]
        
        # Count images and check for missing alt
        imgs = re.findall(r'<img[^>]*src="([^"]*)"', body_text)
        files_with_no_alt = sum(1 for img in imgs if 'alt=' not in img.lower())
        issues_found['missing_alt'] += files_with_no_alt
        
        # Word count
        words = len(body_text.split())
        
        # Headings check (min 3 required)
        h_count = sum(len(re.findall(r'<h[1-3][^>]*>', body_text, re.I)))
        
        # Score calculation
        alt_score = min(25, len(imgs))
        word_score = min(50, (words // 100) * 10)
        heading_score = min(25, h_count / 3 * 8)
        
        total = (alt_score + word_score + heading_score) / 3
        
        if total >= 80:
            score_breakdown['A'] += 1
        elif total >= 60:
            score_breakdown['B'] += 1
        elif total >= 40:
            score_breakdown['C'] += 1
        else:
            score_breakdown['D'] += 1

print(f"Total pages scanned: {total_pages}")
if issues_found.get('missing_alt', 0) > 0:
    print(f"Missing alt text on images: {issues_found['missing_alt']} instances")
for grade, count in sorted(score_breakdown.items()):
    print(f"Grade {grade} (threshold >= {int(grade*10)}): {count}")

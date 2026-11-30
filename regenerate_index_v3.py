#!/usr/bin/env python3
"""Regenerate search-index.json for all HTML pages."""
import os
import json
import re
import glob

# Use Windows path with forward slashes (MSYS-compatible)
BASE = "C:/Users/Nathans first comput/knox/content"
NEW_URL = "https://3cae537a.knox-demand.pages.dev"

print(f"Base exists: {os.path.exists(BASE)}")
print(f"Base is dir: {os.path.isdir(BASE)}")
print(f"Contents: {os.listdir(BASE)[:5]}")

# Get all HTML pages
html_files = glob.glob(os.path.join(BASE, "*.html"))
html_files.sort()
print(f"\nFound {len(html_files)} HTML pages")

# Build search index entries
entries = []
for i, filepath in enumerate(html_files):
    filename = os.path.basename(filepath)
    slug = filename.replace(".html", "")
    
    title = ""
    description = ""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        title_match = re.search(r'<title>(.*?)</title>', content, re.DOTALL)
        if title_match:
            title = title_match.group(1).strip()
        
        desc_match = re.search(r'<meta name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', content, re.DOTALL)
        if desc_match:
            description = desc_match.group(1).strip()
        
        if not description:
            p_match = re.search(r'<p[^>]*>(.*?)</p>', content, re.DOTALL)
            if p_match:
                description = re.sub(r'<[^>]+>', '', p_match.group(1)).strip()[:150]
    except Exception as e:
        print(f"Error reading {filename}: {e}")
    
    keywords = []
    title_lower = title.lower()
    if 'knoxville' in title_lower or 'knox' in title_lower:
        keywords.append('knoxville')
    if 'tn' in slug.lower() or 'tennessee' in title_lower:
        keywords.append('tennessee')
    
    entries.append({
        'id': i,
        'title': title,
        'slug': slug,
        'description': description,
        'keywords': keywords,
        'body_keywords': []
    })

# Build the index structure
index = {
    'pages': entries,
    'total': len(entries)
}

# Write the file
output_path = os.path.join(BASE, 'search-index.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(index, f, indent=2)

print(f"\nCreated {output_path}")
print(f"Total entries: {len(entries)}")

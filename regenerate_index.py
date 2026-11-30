#!/usr/bin/env python3
"""Regenerate search-index.json for all pages."""
import os
import json
import glob

BASE = "/c/Users/Nathans first comput/knox/content"
NEW_URL = "https://3cae537a.knox-demand.pages.dev"

# Get all HTML pages
html_files = glob.glob(os.path.join(BASE, "*.html"))
html_files.sort()

print(f"Found {len(html_files)} HTML pages")

# Build search index entries
entries = []
for i, filepath in enumerate(html_files):
    filename = os.path.basename(filepath)
    slug = filename.replace(".html", "")
    
    # Read the HTML file to extract title and description
    title = ""
    description = ""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract title
        import re
        title_match = re.search(r'<title>(.*?)</title>', content, re.DOTALL)
        if title_match:
            title = title_match.group(1).strip()
        
        # Extract meta description
        desc_match = re.search(r'<meta name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', content, re.DOTALL)
        if desc_match:
            description = desc_match.group(1).strip()
        
        if not description:
            # Fallback: extract first paragraph
            p_match = re.search(r'<p[^>]*>(.*?)</p>', content, re.DOTALL)
            if p_match:
                description = re.sub(r'<[^>]+>', '', p_match.group(1)).strip()[:150]
    except Exception as e:
        print(f"Error reading {filename}: {e}")
    
    # Generate keywords from filename and title
    keywords = []
    title_lower = title.lower()
    slug_lower = slug.lower()
    
    # Add local keywords
    if "knoxville" in title_lower or "knox" in title_lower:
        keywords.append("knoxville")
    if "tn" in slug_lower or "tennessee" in title_lower:
        keywords.append("tennessee")
    
    entries.append({
        "id": i,
        "title": title,
        "slug": slug,
        "description": description,
        "keywords": keywords,
        "body_keywords": []
    })

# Build the index structure
index = {
    "pages": entries,
    "total": len(entries)
}

# Write the file
with open(os.path.join(BASE, "search-index.json"), "w", encoding="utf-8") as f:
    json.dump(index, f, indent=2)

print(f"✅ search-index.json written with {len(entries)} entries")

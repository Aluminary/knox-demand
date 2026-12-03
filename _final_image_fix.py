"""
Final fix: update ALL HTML pages to use the correct image for both img src and meta tags.
"""
import os
import re
import json

base = "content"

CATEGORY_MAP = {
    "appliance": "img-appliance.png",
    "cleaning": "img-cleaning.png",
    "lighting": "img-lighting.png",
    "energy": "img-energy.png",
    "plumbing": "img-plumbing.png",
    "electrical": "img-electrical.png",
    "hvac": "img-hvac.png",
    "roof": "img-roofing.png",
    "sink": "img-kitchen.png",
    "faucet": "img-kitchen.png",
    "toilet": "img-kitchen.png",
    "bath": "img-kitchen.png",
    "cabinet": "img-kitchen.png",
    "counter": "img-kitchen.png",
    "pest": "img-pest.png",
    "garden": "img-garden.png",
    "safety": "img-safety.png",
    "diy": "img-diy.png",
    "repair": "img-diy.png",
    "fix": "img-diy.png",
    "deck": "img-exterior.png",
    "door": "img-exterior.png",
    "window": "img-exterior.png",
    "siding": "img-exterior.png",
    "flooring": "img-exterior.png",
    "stairs": "img-interior.png",
    "painting": "img-interior.png",
    "carpet": "img-interior.png",
    "interior": "img-interior.png",
    "kitchen": "img-kitchen.png",
    "bathroom": "img-kitchen.png",
    "smart": "img-smart.png",
    "service": "img-service.png",
    "contractor": "img-service.png",
    "handyman": "img-service.png",
    "community": "img-service.png",
    "insurance": "img-service.png",
    "research": "img-service.png",
    "education": "img-service.png",
    "budget": "img-service.png",
    "climate": "img-hvac.png",
    "structure": "img-home.png",
    "home": "img-home.png",
    "about": "img-home.png",
    "glossary": "img-home.png",
    "search": "img-home.png",
}

def get_category(slug):
    if slug in CATEGORY_MAP:
        return slug
    slug_lower = slug.lower()
    for keyword in CATEGORY_MAP.keys():
        if keyword in slug_lower:
            return keyword
    if any(w in slug_lower for w in ["repair", "fix", "home", "house"]):
        return "home"
    return "home"

def get_image_for_slug(slug):
    cat = get_category(slug)
    return CATEGORY_MAP.get(cat, CATEGORY_MAP["home"])

# Find all HTML files
html_files = []
for dirpath, _, filenames in os.walk(base):
    for fn in filenames:
        if fn.endswith('.html') and not fn.startswith('.'):
            html_files.append(os.path.join(dirpath, fn))

print(f"Found {len(html_files)} HTML files")

updated = 0
mapping = {}

for fp in html_files:
    with open(fp, encoding='utf-8') as f:
        content = f.read()
    
    fname = os.path.basename(fp)
    
    # Extract slug from filename
    if fname.startswith('page') and '_' in fname:
        slug = fname.split('_', 1)[1].replace('.html', '')
    elif fname in ('about.html', 'index.html', 'glossary.html', 'search.html'):
        slug = fname.replace('.html', '')
    else:
        continue
    
    img_file = get_image_for_slug(slug)
    mapping[fname] = img_file
    
    # Define replacement functions for both src and content attributes
    def make_replacer(new_href):
        def replacer(m):
            return f'{m.group(1)}="../content/{img_file}"{m.group(3)}'
        return replacer
    
    # Replace img src: <img ... src="...shape-..." ...>
    new_content = re.sub(r'(<img[^>]*)\s+src="[^"]*shape-[^"]*"([^>]*>)',
                         lambda m: m.group(1) + f' src="../content/{img_file}"' + m.group(2), new_content)
    
    # Replace meta content: <meta ... content="...shape-..." ...>
    new_content = re.sub(r'(<meta[^>]*)\s+content="[^"]*shape-[^"]*"([^>]*>)',
                         lambda m: m.group(1) + f' content="../content/{img_file}"' + m.group(2), new_content)
    
    # Also handle the case where img src is the only attribute (no whitespace before)
    new_content = re.sub(r'(<img[^>]*?)[^>]*?\ssrc="[^"]*shape-[^"]*"([^>]*>)',
                         lambda m: m.group(1) + f' src="../content/{img_file}"' + m.group(2), new_content)
    
    if new_content != content:
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated += 1

print(f"Updated: {updated} files")

with open("/tmp/img_mapping_final.json", "w") as f:
    json.dump(mapping, f, indent=2)

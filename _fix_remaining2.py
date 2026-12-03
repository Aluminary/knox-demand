"""Fix remaining shape references in the 24 leftover files."""
import os
import re

base = "content"

# Category mapping (same as _apply_imgs.py)
CATEGORY_MAP = {
    "home": "img-home.png",
    "plumbing": "img-plumbing.png",
    "electrical": "img-electrical.png",
    "hvac": "img-hvac.png",
    "roof": "img-roofing.png",
    "sink": "img-kitchen.png",
    "faucet": "img-kitchen.png",
    "toilet": "img-kitchen.png",
    "pest": "img-pest.png",
    "garden": "img-garden.png",
    "safety": "img-safety.png",
    "diy": "img-diy.png",
    "appliance": "img-appliance.png",
    "cleaning": "img-cleaning.png",
    "lighting": "img-lighting.png",
    "energy": "img-energy.png",
    "deck": "img-exterior.png",
    "door": "img-exterior.png",
    "window": "img-exterior.png",
    "siding": "img-exterior.png",
    "flooring": "img-exterior.png",
    "stairs": "img-interior.png",
    "railing": "img-interior.png",
    "painting": "img-interior.png",
    "carpet": "img-interior.png",
    "home": "img-home.png",
}

def get_category(slug):
    if slug in CATEGORY_MAP:
        return slug
    slug_lower = slug.lower()
    for keyword, cat in CATEGORY_MAP.items():
        if keyword in slug_lower:
            return keyword
    if any(w in slug_lower for w in ["repair", "fix", "home", "house"]):
        return "home"
    return "home"

files_with_shape = []
for dirpath, _, filenames in os.walk(base):
    for fn in filenames:
        if fn.endswith('.html') and not fn.startswith('.'):
            fp = os.path.join(dirpath, fn)
            with open(fp, encoding='utf-8') as f:
                if 'shape-' in f.read():
                    files_with_shape.append(fp)

print(f"Files with remaining shape refs: {len(files_with_shape)}")

updated = 0
for fp in files_with_shape:
    with open(fp, encoding='utf-8') as f:
        content = f.read()
    
    fname = os.path.basename(fp)
    
    # Extract slug
    if fname.startswith('page') and '_' in fname:
        slug = fname.split('_', 1)[1].replace('.html', '')
    else:
        slug = fname.replace('.html', '')
    
    cat = get_category(slug)
    img_file = CATEGORY_MAP.get(cat, CATEGORY_MAP["home"])
    
    # Replace all src="...shape-..." with new image
    new_content = re.sub(r'src="[^"]*shape-[^"]*"', 
                         lambda m: f'src="../content/{img_file}"', content)
    
    # Replace all content="...shape-..." (meta tags)
    new_content = re.sub(r'content="[^"]*shape-[^"]*"', 
                         lambda m: f'content="../content/{img_file}"', new_content)
    
    if new_content != content:
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated += 1

print(f"Updated: {updated} files")

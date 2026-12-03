"""
Fix remaining shape references in HTML pages.
Handles both src="" and content="" meta tags.
"""
import os
import re

base = "content"
mapping = {}

# Find all HTML files
html_files = []
for dirpath, _, filenames in filenames in os.walk(base):\n  for fn in filenames:\n    if fn.endswith('.html') and not fn.startswith('.'):\n      html_files.append(os.path.join(dirpath, fn))\n\nprint(f'Found {len(html_files)} HTML files')

# Count files with shape references
files_with_shape = []
for fp in html_files:
    with open(fp, encoding='utf-8') as f:
        content = f.read()
    if 'shape-' in content:
        files_with_shape.append(fp)

print(f'Files with shape refs: {len(files_with_shape)}')

updated = 0
skipped = 0
for fp in files_with_shape:
    with open(fp, encoding='utf-8') as f:
        content = f.read()
    
    fname = os.path.basename(fp)
    
    # Extract slug
    slug = None
    if fname.startswith('page') and '_' in fname:
        slug = fname.split('_', 1)[1].replace('.html', '')
    elif fname in ('about.html', 'index.html', 'glossary.html', 'search.html'):
        slug = fname.replace('.html', '')
    
    if not slug:
        skipped += 1
        continue
    
    # Get image
    cat = get_category(slug)
    img_file = CATEGORY_MAP.get(cat, CATEGORY_MAP['home'])
    mapping[fname] = img_file
    
    # Replace src="...shape-..." with new image (all occurrences)
    new_content = re.sub(r'src="[^"]*shape-[^\"]*"', 
                         lambda m: f'src="../content/{img_file}"', content)
    
    # Replace content="...shape-..." (meta tags) with new image
    new_content = re.sub(r'content="[^"]*shape-[^\"]*"', 
                         lambda m: f'content="../content/{img_file}"', new_content)
    
    if new_content != content:
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated += 1
    
print(f'Updated: {updated}, Skipped: {skipped}')

# Save mapping
with open('/tmp/img_mapping.json', 'w') as f:
    json.dump(mapping, f, indent=2)

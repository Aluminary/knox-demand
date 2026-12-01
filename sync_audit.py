import json

# Read search-index slugs
with open('C:/Users/Nathans first comput/knox/search-index.json', encoding='utf-8') as f:
    index_data = json.load(f)
index_slugs = set()
for p in index_data['pages']:
    slug = p.get('slug', '').strip()
    if slug:
        index_slugs.add(slug)

print("Search index slugs:", len(index_slugs))

# Read content directory slugs
with open('C:/Users/Nathans first comput/knox/content_slugs.txt', encoding='utf-8') as f:
    content_slugs = set(f.read().splitlines())

print("Content directory slugs:", len(content_slugs))

# Find slugs in content but not in index
missing_from_index = content_slugs - index_slugs
print("Slugs in content but NOT in index:", len(missing_from_index))
for s in sorted(missing_from_index):
    print("  MISSING:", s)

# Find slugs in index but not in content
missing_from_content = index_slugs - content_slugs
print("Slugs in index but NOT in content:", len(missing_from_content))
for s in sorted(missing_from_content):
    print("  MISSING:", s)

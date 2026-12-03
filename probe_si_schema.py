import json, re, csv
from collections import Counter

d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())

# Check schema URLs in the search index itself
bug = []
total_with_url = 0
for p in items:
    s = p.get('schema') or ''
    # find urls
    urls = re.findall(r'https?://[^"\\s<>]+', s)
    for u in urls:
        total_with_url += 1
        if 'https://https://' in u or '49ac77ed' in u or '.knox-demand.pages.dev.knox-demand.pages.dev' in u:
            bug.append((p['slug'], u))
print('search-index schema URL bug count:', len(bug))
for b in bug[:20]:
    print(b)
print('total schema URLs:', total_with_url)

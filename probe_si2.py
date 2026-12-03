import json, os, glob

d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())
slugs = [p.get('slug') for p in items]
print('total entries:', len(slugs))
print('unique slugs:', len(set(slugs)))
print('duplicates:', len(slugs) - len(set(slugs)))

# check slug format
bad = [s for s in slugs if not s.endswith('.html')]
print('non-html slugs:', bad[:20], 'total', len(bad))

# check IDs sequential
ids = [p.get('id') for p in items]
print('id min/max:', min(ids), max(ids), 'len', len(ids))
print('ids sequential:', ids == list(range(len(ids))))
print('missing ids:', [i for i in range(len(ids)) if i not in ids][:10])

# the site content dir
base = '/c/Users/Nathans first comput/knox/content'
html_files = set()
for root, dirs, files in os.walk(base):
    for f in files:
        if f.endswith('.html'):
            rel = os.path.relpath(os.path.join(root, f), base)
            html_files.add(rel)

# slugs like index.html, about.html -> relative to content dir
site_slugs = set()
for s in slugs:
    # s may be 'index.html' or 'knox/about.html' etc
    site_slugs.add(s)
print('search-index slugs:', len(site_slugs))
print('content html files:', len(html_files))
print('slugs with NO content file:', sorted(site_slugs - html_files)[:30])
print('content files with NO slug:', sorted(html_files - site_slugs)[:30])

import os, json

base = '/c/Users/Nathans first comput/knox'
# all .html files directly in knox root
root_html = set()
for f in os.listdir(base):
    if f.endswith('.html') and os.path.isfile(os.path.join(base, f)):
        root_html.add(f)

# content dir: .audit_scratch has build artifacts
content_html = set()
for root, dirs, files in os.walk(os.path.join(base, 'content')):
    for f in files:
        if f.endswith('.html'):
            content_html.add(os.path.relpath(os.path.join(root, f), base))

d = json.load(open(os.path.join(base, 'search-index.json')))
pages = d.get('pages', d)
si_slugs = set(p['slug'] for p in (pages if isinstance(pages, list) else list(pages.values())))

print('root.html count:', len(root_html))
print('content.html count:', len(content_html))
print('si slugs:', len(si_slugs))

# slugs not in root html
not_in_root = si_slugs - root_html
print('si slugs not in root files:', sorted(not_in_root))

# root html files not in si
not_in_si = root_html - si_slugs
print('root files not in si:', sorted(not_in_si)[:30])

# all si slugs end with .html
print('all si slugs end .html:', all(s.endswith('.html') for s in si_slugs))

# verify id sequential
ids = [p['id'] for p in (pages if isinstance(pages, list) else list(pages.values()))]
print('id sequential 0..N-1:', ids == list(range(len(ids))))

# check each si slug has a root html file
missing = [s for s in si_slugs if s not in root_html]
print('SI slugs missing from root HTML:', missing)

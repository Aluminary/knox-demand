import re, os

sm = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
sitemap = set()
for u in urls:
    p = u.split('knox-demand.pages.dev')[-1].split('?')[0]
    if p in ('', '/'):
        p = 'index.html'
    sitemap.add(p.lstrip('/'))

files = {f for f in os.listdir('content') if f.endswith('.html')}
not_in_sm = sorted(files - sitemap)
print('content files:', len(files), 'sitemap:', len(sitemap), 'not in sitemap:', len(not_in_sm))

redir = {}
for line in open('content/_redirects', encoding='utf-8', errors='ignore'):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    parts = line.split()
    if len(parts) >= 2:
        redir[parts[0].lstrip('/')] = parts[1]

print('redirect entries:', len(redir))
missing_redir = [s for s in not_in_sm if s not in redir]
print('not in sitemap and not redirected:', len(missing_redir))
print(missing_redir[:50])
print('\nsample not in sitemap:', not_in_sm[:10])
print('sample redirected targets:', [(s, redir[s]) for s in not_in_sm[:5] if s in redir])

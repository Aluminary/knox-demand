import re, os

sm = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
sitemap = set()
for u in urls:
    p = u.split('knox-demand.pages.dev')[-1].split('?')[0]
    if p in ('', '/'):
        p = 'index.html'
    sitemap.add(p.lstrip('/'))

redir = {}
for line in open('content/_redirects', encoding='utf-8', errors='ignore'):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    parts = line.split()
    if len(parts) >= 2:
        redir[parts[0].lstrip('/')] = parts[1].lstrip('/')

missing_targets = [(s, t) for s, t in redir.items() if t not in sitemap]
print('redirects:', len(redir), 'targets not in 431 sitemap:', len(missing_targets))
for s, t in missing_targets[:20]:
    print(s, '->', t, 'exists:', os.path.exists('content/' + t))
# chains: target itself a redirect
chains = [(s, t, redir.get(t)) for s, t in redir.items() if t in redir]
print('redirect chains:', len(chains))
for c in chains[:10]: print(c)

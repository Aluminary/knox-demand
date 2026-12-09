import os, re, html
s = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
locs = re.findall(r'<loc>([^<]+)</loc>', s)
pages = [u.split('/')[-1] for u in locs]
guides = [p for p in pages if p.startswith('page')]
print('total', len(pages), 'page*', len(guides))
print('non-page:', [p for p in pages if not p.startswith('page')])
print('page list:')
print(', '.join(guides))
print()
srcs = set()
for line in open('content/_redirects', encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#'):
        srcs.add(line.split()[0].lstrip('/'))
print('redirects excluded:', len(srcs))
print('html files in content:', len([f for f in os.listdir('content') if f.endswith('.html')]))
print('html not in sitemap:', len([f for f in os.listdir('content') if f.endswith('.html') and ('/'+f) not in set(u.split('/')[-1] for u in locs)]))
EOF_marker = None
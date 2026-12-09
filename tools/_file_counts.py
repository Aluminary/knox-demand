import os, re, html
redirects = set()
for line in open('content/_redirects', encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#'):
        redirects.add(line.split()[0].lstrip('/'))
htmls = {f for f in os.listdir('content') if f.endswith('.html')}
s = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
live = set(u.split('/')[-1] for u in re.findall(r'<loc>([^<]+)</loc>', s))
print('html:', len(htmls), 'redirects:', len(redirects), 'sitemap:', len(live))
print('html not in sitemap and not in redirects:', len([f for f in htmls if f not in live and f not in redirects]))
print([f for f in sorted(htmls) if f not in live and f not in redirects][:30])
print('html in redirects:', len([f for f in htmls if f in redirects]))
print('sitemap not html:', len([f for f in live if f and f not in htmls]))
import json, os

d = json.load(open('content/search-index.json'))
pages = d['pages'] if isinstance(d, dict) and 'pages' in d else d
slugs = [p.get('slug') for p in pages]
print('si pages', len(pages), 'unique', len(set(slugs)))
files = set(f for f in os.listdir('content') if f.endswith('.html'))
print('content html', len(files))
print('content not in si', len(files - set(slugs)))
print('si not in content', len(set(slugs) - files))
print('sample content not si', sorted(files - set(slugs))[:20])
print('sample si not content', sorted(set(slugs) - files)[:20])
print('root page html', len([f for f in os.listdir('.') if f.startswith('page') and f.endswith('.html')]))
print('root index/glossary/about', [f for f in ['index.html','about.html','glossary.html'] if os.path.exists(f)])
# sitemap xml
import re
t = open('content/sitemap.xml', encoding='utf-8-sig', errors='replace').read()
locs = re.findall(r'<loc>\s*([^<]+?)\s*</loc>', t)
print('content sitemap locs', len(locs))
print('sitemap host', set(u.split('/')[2] for u in locs))
sm = set(u.rstrip('/').split('/')[-1] for u in locs)
print('sitemap .html slugs', len([s for s in sm if s.endswith('.html')]))
print('sitemap unique', len(sm))
print('si not in sitemap', len(set(slugs) - sm))
print('sitemap not si', len(sm - set(slugs)))
print('sample si not sm', sorted(set(slugs) - sm)[:10])
print('sample sm not si', sorted(sm - set(slugs))[:10])
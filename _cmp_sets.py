import json, os
files = set(f for f in os.listdir('content') if f.endswith('.html'))
si = json.load(open('content/search-index.json', encoding='utf-8'))['pages']
si_slugs = {p.get('slug') for p in si}
sitemap = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
import re
sm = set(re.findall(r'<loc>([^<]+)</loc>', sitemap))
sm_slugs = {u.rstrip('/').split('/')[-1] for u in sm}
print('content html:', len(files))
print('search-index:', len(si_slugs), 'sitemap:', len(sm_slugs))
print('content not in si:', len(files - si_slugs))
print('si not in content:', len(si_slugs - files))
print('sitemap not in si:', len(sm_slugs - si_slugs))
print('si not in sitemap:', len(si_slugs - sm_slugs))
print('content not in sitemap:', len(files - sm_slugs))
print('--- sample content not in si:')
print('\n'.join(sorted(files - si_slugs)[:30]))
print('--- sample si not in content:')
print('\n'.join(sorted(si_slugs - files)[:30]))

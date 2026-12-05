import re
t = open('content/sitemap.xml', encoding='utf-8-sig', errors='replace').read()
locs = re.findall(r'<loc>\s*([^<]+?)\s*</loc>', t)
print('locs', len(locs))
for u in locs:
    if any(x in u for x in ['about','glossary','search','page08','page500','page501','dummy','live_','index.html']):
        print(u)
print('host', set(u.split('/')[2] for u in locs))
print('unique', len(set(locs)))
print('last 5', locs[-5:])
import json, urllib.request, re, os

UA = {'User-Agent':'Mozilla/5.0'}
def get(u):
    req=urllib.request.Request(u, headers=UA)
    return urllib.request.urlopen(req, timeout=30).read()

# live search index
raw = get('https://5cd66aa1.knox-demand.pages.dev/search-index.json')
d = json.loads(raw)
pages = d.get('pages', [])
live_slugs = {p.get('slug') for p in pages}
print('live search-index bytes:', len(raw), 'pages:', len(pages))
print('live si sample:', pages[0]['slug'], '|', pages[0]['title'][:60])

local = json.load(open('content/search-index.json', encoding='utf-8'))['pages']
local_slugs = {p.get('slug') for p in local}
print('local si pages:', len(local_slugs))
print('live != local:', len(live_slugs ^ local_slugs))
print('live - local:', list(live_slugs - local_slugs)[:10])
print('local - live:', list(local_slugs - live_slugs)[:10])

# sitemap
sm = re.findall(r'<loc>([^<]+)</loc>', get('https://5cd66aa1.knox-demand.pages.dev/sitemap.xml').decode('utf-8','ignore'))
print('\nlive sitemap locs:', len(sm))
print('sitemap root:', sm[:3])
print('live si not in sitemap:', len(live_slugs - {u.split('/')[-1] for u in sm}))
print('sitemap not in live si:', len({u.split('/')[-1] for u in sm} - live_slugs))

# live robots
try:
    print('\nrobots:', get('https://5cd66aa1.knox-demand.pages.dev/robots.txt').decode()[:500])
except Exception as e:
    print('robots err', e)

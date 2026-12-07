import json, urllib.request, urllib.error, re, os, html

BASE='https://5cd66aa1.knox-demand.pages.dev'
UA={'User-Agent':'Mozilla/5.0'}

def get(path):
    req=urllib.request.Request(BASE+'/'+path, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.headers.get('Content-Type',''), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Content-Type','') if e.headers else '', e.read()

st, ct, body = get('sitemap.xml')
print('sitemap.xml:', st, ct, len(body))
print(body[:300])

st, ct, body = get('robots.txt')
print('\nrobots.txt:', st, ct, len(body))
print(body[:200])

live = json.loads(get('search-index.json')[2])
live_slugs = {p.get('slug') for p in live['pages']}
content = {f for f in os.listdir('content') if f.endswith('.html')}
print('\ncontent:', len(content), 'live SI:', len(live_slugs))
print('content not in live SI:', len(content - live_slugs))
print(sorted(content - live_slugs))
print('live SI not in content:', len(live_slugs - content))
print(sorted(live_slugs - content)[:20])

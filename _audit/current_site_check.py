import json, urllib.request, re, collections

BASE = 'https://e70725fe.knox-demand.pages.dev'
req = urllib.request.Request(BASE + '/search-index.json', headers={'User-Agent': 'Mozilla/5.0'})
d = json.load(urllib.request.urlopen(req, timeout=30))
pages = d.get('pages', [])
print('pages:', len(pages))
print('first:', pages[0]['slug'] if pages else None)
print('last:', pages[-1]['slug'] if pages else None)

def get(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'ignore')

def meta(html):
    t = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    dsc = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    return (t.group(1).strip() if t else ''), (dsc.group(1).strip() if dsc else '')

titles = collections.Counter()
desc_missing = 0
n = 0
for p in pages[:120]:
    try:
        html = get(p['slug'])
    except Exception as e:
        continue
    n += 1
    t, dsc = meta(html)
    titles[t] += 1
    if not dsc:
        desc_missing += 1
print('sampled:', n, 'desc missing:', desc_missing)
print('dup sample:', titles.most_common(5))
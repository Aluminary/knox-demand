import re, urllib.request, ssl, json
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
        return r.read().decode('utf-8', 'replace')

for slug in ['page100_appliances-appliance-repairs-near-me.html', 'page23_hvac-furnace-repair.html', 'index.html']:
    t = get(slug)
    hrefs = re.findall(r'href=["\']([^"\']+)["\']', t, re.I)
    print('='*80)
    print(slug, 'len', len(t), 'hrefs', len(hrefs))
    print(hrefs[:40])
    print('...')
    print(hrefs[-20:])
    print('nav-related:', 'related' in t.lower(), 'recommend' in t.lower())
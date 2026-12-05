try:
    import requests
    print('requests', requests.__version__)
except Exception as e:
    print('no requests', e)

import urllib.request, re, json

def fetch(path):
    url = 'https://5cd66aa1.knox-demand.pages.dev/' + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; seo-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except Exception as e:
        return None, {'error': repr(e)}, b''

for p in ['page23_hvac-furnace-repair.html', 'page08-electrical.html', 'about.html', 'glossary.html', 'search.html', 'search-index.json']:
    st, hd, body = fetch(p)
    print('====', p, st, len(body) if body else 0, hd.get('content-type'), '| x-robots', hd.get('x-robots-tag'))
    if body:
        txt = body.decode('utf-8', 'replace')
        m = re.search(r'<title>(.*?)</title>', txt, re.S)
        print('  title:', (m.group(1).strip()[:120] if m else None))
        print('  meta tag:', [l[:180] for l in txt.splitlines() if 'description' in l.lower()][:2])
        print('  h1:', [re.sub(r'<[^>]+>', '', x).strip()[:100] for x in re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)][:2])
        print('  ld:', [json.loads(x).get('@type') if x.strip().startswith('{') else 'BAD' for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)][:6])
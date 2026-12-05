import requests, re, json

for p in ['page01-afford.html', 'page23_hvac-furnace-repair.html']:
    u = 'https://knox-demand.pages.dev/' + p
    r = requests.get(u, headers={'User-Agent':'Mozilla/5.0'}, timeout=20, allow_redirects=True)
    t = r.text
    print('=' * 20, p, r.status_code, len(t))
    print('x-robots:', r.headers.get('x-robots-tag'))
    print('meta desc:', re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', t, re.I)[:1])
    print('h1:', [re.sub(r'<[^>]+>', '', x).strip()[:100] for x in re.findall(r'<h1[^>]*>(.*?)</h1>', t, re.S|re.I)[:2]])
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)[:2]:
        try:
            d = json.loads(m)
            print('ld:', d.get('@type'), str(d)[:300])
        except Exception as e:
            print('ld parse err', e, m[:200])
import json, re, urllib.request
for slug in ['page11-lawn.html', 'page19-bed-bug-bites.html', 'page01-afford.html']:
    url = 'https://5cd66aa1.knox-demand.pages.dev/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    print('=====', slug, '=====')
    for i, b in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)):
        try:
            o = json.loads(b)
            print(i, json.dumps(o, ensure_ascii=False)[:900])
        except Exception as e:
            print(i, 'INVALID', e, b[:300])
    print()

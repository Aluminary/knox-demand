import json, re, urllib.request, ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

base = 'https://5cd66aa1.knox-demand.pages.dev'
d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())
slugs = [p['slug'] for p in items]

# Test: fetch first 5 pages, both with and without .html
for s in slugs[:5]:
    for variant in (s, s[:-5]):  # strip .html
        url = base + '/' + variant
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
            r = urllib.request.urlopen(req, timeout=15, context=ctx)
            print(s, '->', r.status, r.headers.get('content-type'), '| url:', r.geturl())
        except Exception as e:
            print(s, '-> ERR', e)

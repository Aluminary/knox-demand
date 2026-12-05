import os, urllib.request, ssl, hashlib
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
        return r.read()

for slug in ['index.html', 'page01-afford.html', 'page02-preapproval.html', 'page03-leaky-faucet.html', 'page04-hvac-filter.html', 'page15-checklist.html', 'page18-winterize.html', 'page19-bed-bug-bites.html', 'page20-toddler-bed.html', 'page21-mattress.html']:
    if not os.path.exists(slug):
        print(slug, 'missing local')
        continue
    lb = open(slug, 'rb').read()
    try:
        body = get(slug)
        print(slug, 'local', len(lb), 'live', len(body), 'same', lb == body, 'live_sha', hashlib.sha256(body).hexdigest()[:8], 'local_sha', hashlib.sha256(lb).hexdigest()[:8])
    except Exception as e:
        print(slug, 'ERR', e)
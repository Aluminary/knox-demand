import json, urllib.request, ssl, re, random, os

base = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
ctx = ssl.create_default_context()

def get(path, timeout=30):
    req = urllib.request.Request(base + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.status, r.read()
    except Exception as e:
        return 'ERR', str(e).encode()

pages = json.load(open('search-index.json'))['pages']
in_idx = set(p['slug'] for p in pages)
local_pages = sorted(f for f in os.listdir('.') if re.match(r'^page\d{3}[_-]', f))
missing_local = [f for f in local_pages if f not in in_idx]
print('local pageNNN', len(local_pages), 'not in si', len(missing_local))
print('sample missing:', missing_local[:20])
random.seed(7)
for f in random.sample(missing_local, min(10, len(missing_local))):
    code, body = get(f)
    txt = body.decode('utf-8', 'replace')
    t = re.search(r'<title>(.*?)</title>', txt, re.S)
    print('='*70)
    print(f, 'http', code, 'len', len(body))
    print(' title:', t.group(1)[:120] if t else None)
    print(' is homepage-ish:', len(body) < 8000 and 'Every Homeowner Question' in txt[:2000])
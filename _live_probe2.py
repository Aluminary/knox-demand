import urllib.request, re, json, ssl

base = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
ctx = ssl.create_default_context()

def get(path, timeout=30):
    url = base + '/' + path.lstrip('/')
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.status, r.headers.get('content-type'), r.read()
    except Exception as e:
        return 'ERR', str(e), b''

for p in ['index.html', 'nonexistent-page-xyz.html', 'page9999-nonexistent.html', 'sitemap.xml', 'robots.txt']:
    code, ct, body = get(p)
    txt = body.decode('utf-8', 'replace')
    print('='*70)
    print(p, code, ct, len(body))
    if 'html' in str(ct):
        t = re.search(r'<title>(.*?)</title>', txt, re.S)
        print(' title:', t.group(1)[:150] if t else None)
        print(' has main content:', '<main' in txt or 'id="content"' in txt)
    else:
        print(txt[:300])
print('--- live index title/emoji:')
code, ct, body = get('index.html')
txt = body.decode('utf-8', 'replace')
print('len', len(txt))
print('emoji:', set(ch for ch in txt if ord(ch) > 0x1F000))
print('script tags:', len(re.findall(r'<script', txt)))
print('last 1500 chars:', txt[-1500:])
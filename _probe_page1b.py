import urllib.request, re, json

def fetch(path):
    url = 'https://5cd66aa1.knox-demand.pages.dev/' + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; seo-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except Exception as e:
        return None, {'error': repr(e)}, b''

st, hd, body = fetch('page01-afford.html')
txt = body.decode('utf-8', 'replace')
print('exact meta lines:')
for line in txt.splitlines():
    if 'description' in line.lower():
        print(repr(line[:400]))
print('\nall ld types:')
for i, m in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)):
    try:
        d = json.loads(m)
        print(i, d.get('@type'), 'keys:', list(d.keys())[:8])
    except Exception as e:
        print(i, 'PARSE ERR', str(e)[:120])
print('\nhead tags:')
print(txt[:1200])
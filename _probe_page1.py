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
print('status', st, 'len', len(body))
print('x-robots', hd.get('x-robots-tag'))
print('--- head ---')
print(txt[:3000])
print('--- H2/H1 counts ---')
print('h1', len(re.findall(r'<h1', txt, re.I)), 'h2', len(re.findall(r'<h2', txt, re.I)))
print('--- jsonld blocks ---')
for i, m in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)):
    try:
        d = json.loads(m)
        print(i, d.get('@type'), str(d)[:160])
    except Exception as e:
        print(i, 'PARSE ERR', str(e)[:100], m[:200])
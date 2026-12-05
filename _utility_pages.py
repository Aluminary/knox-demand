import urllib.request, ssl, re, json
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(path):
    req = urllib.request.Request(BASE + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            body = r.read()
            t = re.search(rb'<title[^>]*>(.*?)</title>', body, re.S | re.I)
            title = re.sub(rb'\s+', b' ', t.group(1)).decode('utf-8', 'replace').strip() if t else ''
            return r.status, r.headers.get('content-type'), len(body), title
    except Exception as e:
        return 'ERR', str(e), 0, ''

for p in ['search.html', 'contact.html', 'contact', 'privacy.html', 'terms.html', 'about.html', 'glossary.html', 'home.html', 'page22-home-repair-basics.html', 'page23-home-repair-tools.html']:
    print(p, get(p))

print('\n--- search.html hrefs/title ---')
code, ct, n, t = get('search.html')
req = urllib.request.Request(BASE + '/search.html', headers={'User-Agent': UA})
with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
    body = r.read().decode('utf-8', 'replace')
print('len', len(body))
print('title', t[:120])
print('h1', re.findall(r'<h1[^>]*>(.*?)</h1>', body, re.S | re.I)[:2])
print('hrefs', re.findall(r'href=["\']([^"\']+)["\']', body, re.I)[:30])
print('schema blocks', body.count('application/ld+json'))
print('has main content', '<main' in body)
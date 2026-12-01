import urllib.request, urllib.error, re, json, html as h

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
extra = ['about', 'glossary', 'search', 'page08-electrical',
         'page500-story-home-journey.html', 'page501-story-home-fixes-planting.html']

def fetch(slug):
    url = BASE + '/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode('utf-8', errors='replace')
            code = r.status
            ct = r.headers.get('Content-Type','')
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='replace') if hasattr(e,'read') else ''
        code = e.code
        ct = ''
    except Exception as e:
        return (slug, 0, '', '', '', 'ERR:'+str(e)[:40])
    title = re.search(r'<title>(.*?)</title>', body, re.S)
    title = h.unescape(title.group(1)).strip() if title else ''
    meta = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', body, re.I)
    meta = meta.group(1).strip() if meta else ''
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    h1 = h.unescape(re.sub(r'<[^>]+>','',h1.group(1))).strip() if h1 else ''
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', body, re.S)
    schema = 'Y' if ld else 'N'
    return (slug, code, title[:60], h1[:40], meta[:45], schema)

for s in extra:
    slug, code, t, h, m, sch = fetch(s)
    print(f"{s:55} HTTP {code} | title={t} | h1={h} | meta={m} | schema={sch}")

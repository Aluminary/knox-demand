import urllib.request, urllib.error, re, json

BASE='https://5cd66aa1.knox-demand.pages.dev'
UA={'User-Agent':'Mozilla/5.0'}

def get(path):
    req=urllib.request.Request(BASE+'/'+path, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.headers.get('Content-Type',''), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Content-Type','') if e.headers else '', e.read()

for p in ['sitemap.xml','robots.txt','feed.xml','site.webmanifest']:
    st, ct, body = get(p)
    print(f'{p}: {st} {ct} {len(body)} bytes')
    print('  ', body[:160])

# check live page19 head for canonical/OG
st, ct, body = get('page19-bed-bug-bites.html')
h = body.decode('utf-8','ignore')
print('\npage19 canonical:', re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I))
print('page19 og:url:', re.findall(r'<meta[^>]+property=["\']og:url["\'][^>]*>', h, re.I))
print('page19 robots:', re.findall(r'<meta[^>]+name=["\']robots["\'][^>]*>', h, re.I))
print('page19 schema blocks:', len(re.findall(r'application/ld\+json', h, re.I)))

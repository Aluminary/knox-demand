import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

base = 'https://5cd66aa1.knox-demand.pages.dev'
slugs = ['page01-afford.html', 'page12-pests.html', 'index.html']

for s in slugs:
    url = base + '/' + s[:-5]
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    r = urllib.request.urlopen(req, timeout=20, context=ctx)
    html = r.read().decode('utf-8', errors='replace')
    # find canonical
    cans = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', html, re.I)
    print(s, 'canonical count:', len(cans), cans[:1])
    # find meta description
    mds = re.findall(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    print(s, 'meta description count:', len(mds), mds[:1])
    # find og:description
    ogs = re.findall(r'<meta[^>]+property=["\']og:description["\'][^>]*>', html, re.I)
    print(s, 'og:description count:', len(ogs), ogs[:1])
    # schema count
    lbs = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>', html, re.I)
    print(s, 'schema script count:', len(lbs))
    open('probe_live.html', 'w').write(html)
    print('---')

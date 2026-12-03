import json, re, ssl, urllib.request, csv

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

base = 'https://5cd66aa1.knox-demand.pages.dev'

def fetch(slug):
    url = base + '/' + slug[:-5]
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    r = urllib.request.urlopen(req, timeout=20, context=ctx)
    return r.status, r.read().decode('utf-8', errors='replace')

# Check canonical + meta description across all pages
rows = list(csv.DictReader(open('audit_results.csv')))
no_canon = []
no_og = []
for r in rows:
    try:
        status, html = fetch(r['slug'])
        # canonical
        m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']*)["\']', html, re.I)
        canon = m.group(1) if m else None
        if not canon:
            no_canon.append(r['slug'])
        # og:type
        m = re.search(r'<meta[^>]+property=["\']og:type["\'][^>]+content=["\']([^"\']*)["\']', html, re.I)
        if not m:
            no_og.append(r['slug'])
    except Exception as e:
        no_canon.append((r['slug'], 'ERR '+str(e)))

print('no canonical:', len(no_canon), no_canon[:20])
print('no og:type:', len(no_og), no_og[:20])

# Show head of one page
status, html = fetch('page01-afford.html')
head = html[:2000]
print('=== HEAD of page01-afford ===')
print(head)

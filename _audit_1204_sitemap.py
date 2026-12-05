import urllib.request
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
for p in ['sitemap_index.xml', 'sitemap.xml.gz', 'sitemap-index.xml', 'robots.txt.bak', 'feed.xml', 'sitemap/0.xml']:
    try:
        req = urllib.request.Request(BASE + '/' + p, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=15)
        b = r.read(400)
        print('%-18s %s %-30s %r' % (p, r.status, r.headers.get('Content-Type'), b[:100]))
    except Exception as e:
        print('%-18s %s' % (p, e))

print('\n--- current sitemap.xml is homepage? ---')
req = urllib.request.Request(BASE + '/sitemap.xml', headers={'User-Agent': 'Mozilla/5.0'})
b = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')
print('len', len(b), 'has <url> tags:', '<url>' in b, 'has html:', '<!DOCTYPE html>' in b)
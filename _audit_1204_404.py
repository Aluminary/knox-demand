import urllib.request, os
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
print('=== nonexistent URL probe ===')
for p in ['this-page-does-not-exist-12345.html', 'nope/nothing.html', '/sitemap.xml']:
    try:
        req = urllib.request.Request(BASE + p, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=20)
        body = r.read(200)
        print('%-40s %s %s html_start=%r' % (p, r.status, r.headers.get('Content-Type'), b'<!DOCTYPE html>' in body))
    except Exception as e:
        print('%-40s %s' % (p, e))

print('\n=== repo config files that could cause the fallback ===')
for f in ['_redirects', 'netlify.toml', 'vercel.json', '_headers', '404.html', 'cloudflare.toml']:
    print('%-16s exists=%s' % (f, os.path.exists(f)))
print('\n_root files:'); print([f for f in os.listdir('.') if f.lower() in ('_redirects','_headers','404.html','netlify.toml','vercel.json')])
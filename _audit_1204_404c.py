import urllib.request, time, urllib.error
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
time.sleep(15)
for p in ['this-page-does-not-exist-12345.html', 'nope/nothing.html']:
    try:
        req = urllib.request.Request(BASE + p, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=20)
        print('%-40s %s %s' % (p, r.status, r.headers.get('Content-Type')))
    except urllib.error.HTTPError as e:
        print('%-40s HTTP %s' % (p, e.code))
    except Exception as e:
        print('%-40s %s: %s' % (p, type(e).__name__, e))
    time.sleep(5)
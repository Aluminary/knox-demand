import urllib.request, time
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
time.sleep(2)
for p in ['this-page-does-not-exist-12345.html', 'nope/nothing.html', 'page9999-nonexistent.html']:
    for attempt in range(2):
        try:
            req = urllib.request.Request(BASE + p, headers={'User-Agent': 'Mozilla/5.0'})
            r = urllib.request.urlopen(req, timeout=20)
            body = r.read(300)
            print('%-40s %s %s html=%s' % (p, r.status, r.headers.get('Content-Type'), b'<!DOCTYPE html>' in body))
            break
        except urllib.error.HTTPError as e:
            print('%-40s HTTP %s' % (p, e.code))
            break
        except Exception as e:
            print('%-40s attempt%d %s' % (p, attempt, e))
            time.sleep(3)
    time.sleep(2)
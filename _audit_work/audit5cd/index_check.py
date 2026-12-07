import json, os, hashlib
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
root = r'C:\Users\Nathans first comput\knox'
live = json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))
local = json.load(open(os.path.join(root, 'search-index.json'), encoding='utf-8'))
print('live entries:', len(live['pages']), 'local entries:', len(local['pages']))
print('live hash:', hashlib.sha256(open(os.path.join(HERE, 'live_si.json'), 'rb').read()).hexdigest()[:16])
print('local hash:', hashlib.sha256(open(os.path.join(root, 'search-index.json'), 'rb').read()).hexdigest()[:16])
print('identical JSON:', live == local)

pages = live['pages']
print('index descriptions present:', sum(1 for p in pages if (p.get('description') or '').strip()))
print('index descriptions 150-160:', sum(1 for p in pages if 150 <= len(p.get('description') or '') <= 160))
print('index descriptions <150:', sum(1 for p in pages if len(p.get('description') or '') < 150))
print('index missing description:', sum(1 for p in pages if not (p.get('description') or '').strip()))
print('index titles duplicate groups:', len([t for t, n in Counter(p.get('title') for p in pages).items() if n > 1]))
print('index title <50:', sum(1 for p in pages if len(p.get('title') or '') < 50))
print('index title 50-60:', sum(1 for p in pages if 50 <= len(p.get('title') or '') <= 60))
print('index title >60:', sum(1 for p in pages if len(p.get('title') or '') > 60))

# compare index titles to live page titles
rows = {json.loads(l)['slug']: json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()}
mismatch = []
for p in pages:
    r = rows.get(p['slug'])
    if not r:
        mismatch.append((p['slug'], 'NO-LIVE-PAGE', p.get('title')))
    elif r.get('title') != p.get('title'):
        mismatch.append((p['slug'], 'TITLE-DIFF', p.get('title'), r.get('title')))
print('index vs live title mismatches:', len(mismatch))
for m in mismatch[:10]:
    print(' ', m)

# sitemap/robots
for path in ['/robots.txt', '/sitemap.xml']:
    try:
        r = requests.get(BASE + path, timeout=20, allow_redirects=True)
        ct = r.headers.get('content-type', '')
        print(f'\n{path}: {r.status_code} {len(r.text)} bytes ct={ct} final={r.url}')
        print(r.text[:400].replace('\n', ' '))
    except Exception as e:
        print(path, 'ERR', e)
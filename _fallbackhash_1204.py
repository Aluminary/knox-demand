import os, json, re, urllib.request, hashlib
from concurrent.futures import ThreadPoolExecutor
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
root = os.path.dirname(os.path.abspath(__file__)); os.chdir(root)
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}
files = sorted(f for f in os.listdir(root) if f.endswith('.html') and not f.startswith('_'))
unmatched = [f for f in files if f not in si]

def get(f):
    try:
        req = urllib.request.Request(f'{BASE}/{f}', headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            h = r.read().decode('utf-8', 'replace')
            return f, hashlib.md5(h.encode()).hexdigest()[:12], len(h)
    except Exception as e:
        return f, 'ERR', 0

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, unmatched))
from collections import Counter
print('unmatched', len(res), 'unique body hashes', len({r[1] for r in res}))
print('top hashes', Counter(r[1] for r in res).most_common(5))
print('search.html', [r for r in res if r[0] == 'search.html'])
print('sample', res[:5])
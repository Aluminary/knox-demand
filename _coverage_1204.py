import os, json, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
root = os.path.dirname(os.path.abspath(__file__))
os.chdir(root)
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}
files = sorted(f for f in os.listdir(root) if f.endswith('.html') and not f.startswith('_'))
unmatched = [f for f in files if f not in si]
print('root html files:', len(files), 'SI:', len(si), 'unmatched:', len(unmatched))
print('sample unmatched:', unmatched[:20])

def get(f):
    try:
        req = urllib.request.Request(f'{BASE}/{f}', headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            h = r.read().decode('utf-8', errors='replace')
            import re
            t = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
            return f, r.status, (t.group(1).strip() if t else '')
    except Exception as e:
        return f, 0, str(e)

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, unmatched))
from collections import Counter
print('status:', Counter(r[1] for r in res))
same = [r for r in res if r[2].startswith('Knox Demand | Every Homeowner Question')]
print('homepage fallback:', len(same))
print('distinct fallback titles:', len({r[2] for r in res}))
for r in res[:10]:
    print(r[0], r[1], r[2][:100])
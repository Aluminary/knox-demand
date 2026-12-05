import os, json, re, urllib.request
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
            h = r.read().decode('utf-8', errors='replace')
            t = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
            h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)
            return f, r.status, (t.group(1).strip() if t else ''), (len(h1), ' '.join(h1[0].split())[:120] if h1 else '')
    except Exception as e:
        return f, 0, str(e), ''

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, unmatched))
print('non-homepage unmatched:')
for r in res:
    if not r[2].startswith('Knox Demand | Every Homeowner Question'):
        print(r)
print('total unmatched:', len(res))
print('search.html exists:', 'search.html' in files, 'in SI:', 'search.html' in si)
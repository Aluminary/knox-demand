import json, re, html as htmlmod
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

si = json.load(open('search-index.json', encoding='utf-8'))['pages']
pages = [p['slug'] for p in si]
BASE = 'https://5cd66aa1.knox-demand.pages.dev/'

def body_len(slug):
    try:
        r = requests.get(BASE + slug, headers={'User-Agent':'Mozilla/5.0'}, timeout=20)
        t = r.text
        t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)
        t = re.sub(r'<[^>]+>', ' ', t)
        t = htmlmod.unescape(t)
        t = re.sub(r'\s+', ' ', t).strip()
        return len(t)
    except Exception:
        return None

lens = {}
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = {ex.submit(body_len, p): p for p in pages}
    for f in as_completed(futs):
        p = futs[f]
        try:
            lens[p] = f.result()
        except Exception:
            lens[p] = None

vals = [v for v in lens.values() if v is not None]
vals_sorted = sorted(vals)
print('fetched', len(vals), 'of', len(pages))
print('min', min(vals), 'max', max(vals), 'median', vals_sorted[len(vals)//2])
print('under 500:', sum(1 for v in vals if v < 500))
print('608-799:', sum(1 for v in vals if 608 <= v <= 799))
print('under 800:', sum(1 for v in vals if v < 800))
print('under 1000:', sum(1 for v in vals if v < 1000))
print('>= 1200:', sum(1 for v in vals if v >= 1200))
print('sample', vals_sorted[:5], vals_sorted[-5:])
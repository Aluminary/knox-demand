import json, re, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
si = json.load(open('_live_si.json'))['pages']
slugs = [e['slug'] for e in si]

class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.skip=0; self.parts=[]
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript'): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ('script','style','noscript') and self.skip: self.skip -= 1
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)

def norm(h):
    p = T(); p.feed(h)
    return re.sub(r'\s+', ' ', ' '.join(p.parts)).strip().lower()

def get(f):
    try:
        req = urllib.request.Request(f'{BASE}/{f}', headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            h = r.read().decode('utf-8', 'replace')
            return f, len(h), hashlib.md5(norm(h).encode()).hexdigest()[:16]
    except Exception as e:
        return f, 0, 'ERR'

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, slugs))
from collections import Counter
hashes = [r[2] for r in res]
c = Counter(hashes)
dups = {h: n for h, n in c.items() if n > 1}
print('pages', len(res), 'unique bodies', len(c))
print('exact duplicate pages', sum(n for h, n in dups.items() if n > 1), 'groups', len(dups))
print('max group', max(c.values()))
print('errors', sum(1 for r in res if r[2] == 'ERR'))
json.dump(res, open('_body_hashes_1204.json', 'w'))
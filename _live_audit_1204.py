import json, re, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
OUT = '_live_audit_1204_fresh.json'

def get(path):
    url = BASE + '/' + path.lstrip('/')
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html'})
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode('utf-8', errors='replace')
            return {'url': path, 'status': r.status, 'final': r.geturl(), 'html': body}
    except urllib.error.HTTPError as e:
        return {'url': path, 'status': e.code, 'final': e.geturl(), 'html': ''}
    except Exception as e:
        return {'url': path, 'status': 0, 'final': '', 'html': '', 'error': str(e)}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.in_h1 = False
        self.title = ''; self.h1s = []; self._h1 = ''
        self.meta_desc = None; self.meta_desc_raw = None
        self.ld = []
        self._ld = None; self._ldbuf = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title': self.in_title = True
        elif tag == 'h1': self.in_h1 = True; self._h1 = ''
        elif tag == 'meta' and a.get('name', '').lower() == 'description':
            self.meta_desc = a.get('content')
            self.meta_desc_raw = str(a)
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._ld = []; self._ldbuf = []
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        elif tag == 'h1':
            self.in_h1 = False; self.h1s.append(' '.join(self._h1.split()))
        elif tag == 'script' and self._ld is not None:
            raw = ''.join(self._ldbuf)
            try:
                self.ld.append(json.loads(raw))
            except Exception:
                self.ld.append({'__invalid_json__': raw[:200]})
            self._ld = None
    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_h1: self._h1 += data
        if self._ld is not None: self._ldbuf.append(data)

def analyze(html):
    p = P(); p.feed(html)
    url_bugs = []
    for m in re.finditer(r'https://https://|\.knox-demand\.pages\.dev\.knox-demand\.pages\.dev', html):
        url_bugs.append(html[max(0, m.start()-60):m.end()+60].replace('\n', ' ')[:240])
    return {
        'title': ' '.join(p.title.split()),
        'h1_count': len(p.h1s),
        'h1': p.h1s[0] if p.h1s else None,
        'meta_desc': p.meta_desc,
        'meta_desc_raw': p.meta_desc_raw,
        'ld_types': [d.get('@type') for d in p.ld if isinstance(d, dict)],
        'ld_count': len(p.ld),
        'ld_invalid': sum(1 for d in p.ld if isinstance(d, dict) and '__invalid_json__' in d),
        'url_bugs': url_bugs,
    }

import os
si_path = '_live_si.json'
if not os.path.exists(si_path):
    os.system('curl -sS -L --max-time 60 -A "Mozilla/5.0" %s/search-index.json -o %s' % (BASE, si_path))
si = json.load(open(si_path, encoding='utf-8'))['pages']
si_slugs = [e['slug'] for e in si]
extra = ['about.html', 'glossary.html', 'search.html']
paths = list(dict.fromkeys(si_slugs + extra))
print('slugs:', len(si_slugs), 'unique:', len(set(si_slugs)), 'audit paths:', len(paths))

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, paths))

rows = []
for r in res:
    a = analyze(r['html']) if r['html'] else {}
    row = dict(r)
    row.update(a)
    row['in_si'] = r['url'] in si_slugs
    rows.append(row)

with open(OUT, 'w') as f:
    json.dump(rows, f, indent=1)

from collections import Counter
print('total:', len(rows))
print('status:', Counter(r['status'] for r in rows))
print('no title:', sum(1 for r in rows if not r.get('title')))
print('meta missing/empty:', sum(1 for r in rows if not r.get('meta_desc')))
print('h1 != 1:', sum(1 for r in rows if r.get('h1_count') != 1))
print('ld types:', Counter(tuple(r.get('ld_types') or []) for r in rows).most_common(10))
print('url bugs:', sum(1 for r in rows if r.get('url_bugs')))
print('not in SI:', sum(1 for r in rows if not r['in_si']))
print('SI count:', len(si_slugs))
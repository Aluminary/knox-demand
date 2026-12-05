import os, re, json, collections
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.title = ''
        self.h1s = []
        self.buf = []
        self.desc = None
        self.ld = []
        self._ld = None
        self._ldbuf = []
        self.meta_open = False
        self.meta_name = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'h1':
            self.in_h1 = True
            self.buf = []
        elif tag == 'meta':
            name = (a.get('name') or '').lower()
            if name == 'description':
                self.desc = a.get('content')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._ld = True
            self._ldbuf = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.in_h1 = False
            self.h1s.append(' '.join(''.join(self.buf).split()))
        elif tag == 'script' and self._ld:
            self._ld = False
            self.ld.append(''.join(self._ldbuf))

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.buf.append(data)
        if self._ld:
            self._ldbuf.append(data)

def parse(path):
    raw = open(path, encoding='utf-8', errors='ignore').read()
    p = P()
    try:
        p.feed(raw)
        p.close()
    except Exception:
        pass
    title = ' '.join(p.title.split())
    h1s = [' '.join(h.split()) for h in p.h1s]
    types = []
    bad = 0
    for b in p.ld:
        s = b.strip()
        if not s:
            continue
        try:
            o = json.loads(s)
        except Exception:
            bad += 1
            continue
        if isinstance(o, dict):
            t = o.get('@type')
            if isinstance(t, list):
                types += t
            elif t:
                types.append(t)
        elif isinstance(o, list):
            for x in o:
                if isinstance(x, dict) and x.get('@type'):
                    types.append(x['@type'])
    # detect malformed description: raw has name="description" but not <meta
    mal_desc = bool(re.search(r'\bname=["\']description["\']', raw)) and '<meta' not in raw.split('name="description"')[0][-200:]
    return {
        'title': title,
        'desc': p.desc or '',
        'h1s': h1s,
        'ld_blocks': len(p.ld),
        'ld_bad_json': bad,
        'types': sorted(set(types)),
        'mal_desc': mal_desc,
        'len': len(raw),
    }

def main():
    files = sorted(f for f in os.listdir('.') if f.endswith('.html') and os.path.isfile(f))
    idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
    indexed = {p['slug'] for p in idx}
    rows = []
    for f in files:
        d = parse(f)
        d['file'] = f
        d['indexed'] = f in indexed
        rows.append(d)
    print('files:', len(rows), 'indexed:', sum(1 for r in rows if r['indexed']))
    print('missing title:', sum(1 for r in rows if not r['title']))
    print('title len <10 or >70:', sum(1 for r in rows if r['title'] and not (10 <= len(r['title']) <= 70)))
    print('missing desc:', sum(1 for r in rows if not r['desc']))
    print('malformed desc (name= without <meta):', sum(1 for r in rows if r['mal_desc']))
    print('desc len <50 or >160:', sum(1 for r in rows if r['desc'] and not (50 <= len(r['desc']) <= 160)))
    print('missing H1:', sum(1 for r in rows if not r['h1s']))
    print('multi H1:', sum(1 for r in rows if len(r['h1s']) > 1))
    print('no JSON-LD:', sum(1 for r in rows if r['ld_blocks'] == 0))
    print('bad JSON-LD:', sum(1 for r in rows if r['ld_bad_json']))
    print('\nJSON-LD type counts (pages with type):')
    c = collections.Counter(t for r in rows for t in r['types'])
    for k, v in c.most_common(20):
        print(f'  {k}: {v}')
    print('\nnot indexed:', sum(1 for r in rows if not r['indexed']))
    for r in rows:
        if not r['indexed']:
            print('  UNINDEXED', r['file'], 'title=', r['title'][:70], 'desc=', bool(r['desc']), 'ld=', r['ld_blocks'], r['types'][:3])
    # duplicates
    tc = collections.Counter(r['title'] for r in rows if r['title'])
    dups = [(t, n) for t, n in tc.items() if n > 1]
    print('\nduplicate titles:', len(dups))
    for t, n in dups[:20]:
        print('  ', n, t[:90])

if __name__ == '__main__':
    main()

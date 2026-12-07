import re, sys, json, html
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = ''
        self.meta_desc = None
        self.h1 = []
        self._in_h1 = False
        self._h1buf = []
        self.ld = []
        self._in_ld = False
        self._ldbuf = []
        self.ld_count = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'meta' and (a.get('name','').lower() == 'description'):
            self.meta_desc = a.get('content')
        elif tag == 'h1':
            self._in_h1 = True
            self._h1buf = []
        elif tag == 'script' and 'ld+json' in (a.get('type') or '').lower():
            self._in_ld = True
            self._ldbuf = []
            self.ld_count += 1
    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self._in_h1 = False
            self.h1.append(' '.join(''.join(self._h1buf).split()))
        elif tag == 'script' and self._in_ld:
            self._in_ld = False
            txt = ''.join(self._ldbuf).strip()
            try:
                obj = json.loads(txt)
                self.ld.append(obj)
            except Exception:
                self.ld.append({'__invalid__': txt[:300]})
    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self._in_h1:
            self._h1buf.append(data)
        if self._in_ld:
            self._ldbuf.append(data)

def summarize(path):
    h = open(path, encoding='utf-8', errors='replace').read()
    p = P()
    p.feed(h)
    out = {'bytes': len(h), 'title': p.title.strip(), 'meta_desc': p.meta_desc, 'h1': p.h1[:3], 'ld_count': p.ld_count, 'ld': p.ld}
    return out

if __name__ == '__main__':
    for path in sys.argv[1:]:
        try:
            o = summarize(path)
        except Exception as e:
            print(path, 'ERR', e); continue
        print('='*80)
        print(path, 'bytes=', o['bytes'], 'ld_blocks=', o['ld_count'])
        print('TITLE:', o['title'])
        md = o['meta_desc']
        print('META:', (md[:160] + ('...' if md and len(md) > 160 else '')) if md else 'MISSING')
        print('H1:', o['h1'] if o['h1'] else 'MISSING')
        for i, obj in enumerate(o['ld']):
            if isinstance(obj, dict) and obj.get('__invalid__'):
                print(f'  LD[{i}] INVALID JSON: {obj["__invalid__"][:200]}')
                continue
            t = obj.get('@type') if isinstance(obj, dict) else None
            url = obj.get('url') or (obj.get('mainEntityOfPage') or {}).get('@id') if isinstance(obj, dict) else None
            extra = ''
            if isinstance(obj, dict) and obj.get('@type') == 'FAQPage':
                main = obj.get('mainEntity') or []
                extra = f' q={len(main) if isinstance(main, list) else 0}'
            if isinstance(obj, dict) and obj.get('@type') == 'Article':
                extra = f" img={bool(obj.get('image'))} date={bool(obj.get('datePublished'))} dateMod={bool(obj.get('dateModified'))}"
            print(f'  LD[{i}] {t} url={url}{extra}')
import json, os, re, csv, sys
import urllib.request, urllib.error
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
TIMEOUT = 25
WORKERS = 12


class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = ''
        self.in_h1 = False
        self.h1 = []
        self.h1_count = 0
        self.meta_desc = None
        self.ld = []
        self._ld = None
        self.canonical = None
        self.og_desc = None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title':
            self.in_title = True
        elif tag == 'h1':
            self.h1_count += 1
            self.h1 = []
            self.in_h1 = True
        elif tag == 'meta':
            n = a.get('name', '').lower()
            if n == 'description' and self.meta_desc is None:
                self.meta_desc = a.get('content', '')
            elif n == 'og:description':
                self.og_desc = a.get('content', '')
        elif tag == 'link' and a.get('rel', '').lower() == 'canonical':
            self.canonical = a.get('href', '')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._ld = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self._h1_text = ' '.join(''.join(self.h1).split())
            self.in_h1 = False
        elif tag == 'script' and self._ld is not None:
            self.ld.append(''.join(self._ld))
            self._ld = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.h1.append(data)
        if self._ld is not None:
            self._ld.append(data)


def parse(html):
    p = Extractor()
    try:
        p.feed(html)
        p.close()
    except Exception:
        pass
    types, ok, bad, bad_url = [], 0, 0, 0
    for b in p.ld:
        s = b.strip()
        if not s:
            continue
        try:
            o = json.loads(s)
        except Exception:
            bad += 1
            continue
        ok += 1
        items = o if isinstance(o, list) else [o]
        for it in items:
            if isinstance(it, dict):
                t = it.get('@type')
                if isinstance(t, list):
                    types.extend(t)
                elif t:
                    types.append(t)
        blob = json.dumps(o, ensure_ascii=False)
        if 'https://https://' in blob or '.pages.dev.knox-demand' in blob:
            bad_url += 1
    h1text = ''
    return {
        'title': ' '.join(p.title.split()),
        'meta_desc': ' '.join(p.meta_desc.split()) if p.meta_desc else '',
        'h1_count': p.h1_count,
        'h1': getattr(p, '_h1_text', ''),
        'ld_ok': ok,
        'ld_bad': bad,
        'ld_types': sorted(set(types)),
        'ld_bad_url': bad_url,
        'canonical': p.canonical or '',
        'og_desc': p.og_desc or '',
    }


def fetch(slug):
    url = BASE + '/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEOCheck/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            body = r.read()
            return {'slug': slug, 'status': r.status, 'final': r.geturl(),
                    'xrobots': r.headers.get('X-Robots-Tag', ''),
                    'html': body.decode('utf-8', 'ignore'), 'error': ''}
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b''
        return {'slug': slug, 'status': e.code, 'final': e.geturl(),
                'xrobots': e.headers.get('X-Robots-Tag', '') if e.headers else '',
                'html': body.decode('utf-8', 'ignore'), 'error': ''}
    except Exception as e:
        return {'slug': slug, 'status': 0, 'final': url, 'xrobots': '',
                'html': '', 'error': repr(e)}


def main():
    idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
    slugs = [p['slug'] for p in idx]
    print('crawling', len(slugs), 'slugs...', flush=True)
    rows = []
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(fetch, s): s for s in slugs}
        done = 0
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            if done % 100 == 0:
                print('  ', done, '/', len(slugs), flush=True)
            rows.append(r)
    for r in rows:
        r.update(parse(r.get('html', '')))
    out = '_audit_work/live_crawl.csv'
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['slug', 'status', 'final', 'xrobots', 'title_len', 'title', 'meta_len', 'meta',
                   'h1_count', 'h1', 'ld_ok', 'ld_bad', 'ld_types', 'ld_bad_url', 'canonical',
                   'og_desc_len', 'error'])
        for r in rows:
            w.writerow([r['slug'], r['status'], r['final'], r['xrobots'], len(r['title']), r['title'],
                       len(r['meta_desc']), r['meta_desc'], r['h1_count'], r['h1'], r['ld_ok'],
                       r['ld_bad'], ';'.join(r['ld_types']), r['ld_bad_url'], r['canonical'],
                       len(r['og_desc']), r['error']])
    print('\n=== SUMMARY ===')
    print('pages:', len(rows))
    print('non-200:', sum(1 for r in rows if r['status'] != 200))
    print('no title:', sum(1 for r in rows if r['status'] == 200 and not r['title']))
    print('meta missing:', sum(1 for r in rows if r['status'] == 200 and not r['meta_desc']))
    print('h1 missing:', sum(1 for r in rows if r['status'] == 200 and r['h1_count'] == 0))
    print('multi h1:', sum(1 for r in rows if r['h1_count'] > 1))
    print('no ld:', sum(1 for r in rows if r['status'] == 200 and r['ld_ok'] == 0 and r['ld_bad'] == 0))
    print('ld invalid:', sum(1 for r in rows if r['ld_bad'] > 0))
    print('ld bad url:', sum(1 for r in rows if r['ld_bad_url'] > 0))
    print('xrobots noindex:', sum(1 for r in rows if 'noindex' in (r['xrobots'] or '').lower()))
    print('xrobots values:', {r['xrobots'] for r in rows if r['xrobots']})
    print('errors:', sum(1 for r in rows if r['error']))
    print('wrote', out)


if __name__ == '__main__':
    main()

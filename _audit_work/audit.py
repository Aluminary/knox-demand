import json, os, re, sys, csv, time
import urllib.request, urllib.error
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
TIMEOUT = 20
WORKERS = 8


class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.title = ''
        self.h1s = []
        self._h1 = []
        self.meta_desc = None
        self.ld = []
        self._ld = None
        self.canonical = None
        self.robots_meta = None
        self.og_title = None
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title':
            self.in_title = True
        elif tag == 'h1':
            self.h1_count += 1
            self._h1 = []
        elif tag == 'meta':
            n = a.get('name', '').lower()
            if n == 'description' and self.meta_desc is None:
                self.meta_desc = a.get('content', '')
            elif n == 'robots':
                self.robots_meta = a.get('content', '')
            elif n == 'og:title':
                self.og_title = a.get('content', '')
        elif tag == 'link' and a.get('rel', '').lower() == 'canonical':
            self.canonical = a.get('href', '')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._ld = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.h1s.append(' '.join(''.join(self._h1).split()))
            self._h1 = None
        elif tag == 'script' and self._ld is not None:
            self.ld.append(''.join(self._ld))
            self._ld = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self._h1 is not None and self.h1_count:
            self._h1.append(data)
        if self._ld is not None:
            self._ld.append(data)


def parse(html):
    p = Extractor()
    try:
        p.feed(html)
        p.close()
    except Exception:
        pass
    title = ' '.join(p.title.split())
    ld_types, ld_ok, ld_bad, ld_url = [], 0, 0, 0
    for block in p.ld:
        s = block.strip()
        if not s:
            continue
        try:
            obj = json.loads(s)
        except Exception:
            ld_bad += 1
            continue
        ld_ok += 1
        items = obj if isinstance(obj, list) else [obj]
        for it in items:
            if not isinstance(it, dict):
                continue
            t = it.get('@type')
            if isinstance(t, list):
                ld_types.extend(t)
            elif t:
                ld_types.append(t)
        blob = json.dumps(obj, ensure_ascii=False)
        if 'https://https://' in blob or '.pages.dev.knox-demand' in blob:
            ld_url += 1
    return {
        'title': title,
        'meta_desc': ' '.join(p.meta_desc.split()) if p.meta_desc else '',
        'h1': p.h1s[0] if p.h1s else '',
        'h1_count': p.h1_count,
        'ld_ok': ld_ok,
        'ld_bad': ld_bad,
        'ld_types': sorted(set(ld_types)),
        'ld_bad_url': ld_url,
        'canonical': p.canonical or '',
        'robots_meta': p.robots_meta or '',
        'og_title': p.og_title or '',
    }


def fetch(slug):
    url = BASE + '/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEOCheck/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            body = r.read()
            return {
                'slug': slug, 'url': url, 'status': r.status, 'final': r.geturl(),
                'ctype': r.headers.get('Content-Type', ''),
                'xrobots': r.headers.get('X-Robots-Tag', ''),
                'html': body.decode('utf-8', 'ignore'),
            }
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b''
        return {'slug': slug, 'url': url, 'status': e.code, 'final': e.geturl(),
                'ctype': e.headers.get('Content-Type', '') if e.headers else '',
                'xrobots': e.headers.get('X-Robots-Tag', '') if e.headers else '',
                'html': body.decode('utf-8', 'ignore')}
    except Exception as e:
        return {'slug': slug, 'url': url, 'status': 0, 'final': url, 'ctype': '',
                'xrobots': '', 'html': '', 'error': repr(e)}


def main():
    root_slugs = sorted(f for f in os.listdir('.') if f.endswith('.html') and os.path.isfile(f))
    try:
        idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
    except Exception as e:
        print('local index load failed:', e)
        idx = []
    idx_slugs = [p['slug'] for p in idx]
    slugs = sorted(set(root_slugs) | set(idx_slugs))
    print('root html:', len(root_slugs), 'index:', len(idx_slugs), 'union:', len(slugs), flush=True)

    rows = []
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(fetch, s): s for s in slugs}
        done = 0
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            if done % 100 == 0:
                print('fetched', done, '/', len(slugs), flush=True)
            rows.append(r)

    for r in rows:
        r.update(parse(r.get('html', '')))

    # live index
    try:
        with urllib.request.urlopen(BASE + '/search-index.json', timeout=TIMEOUT) as resp:
            live_idx = json.loads(resp.read().decode('utf-8'))['pages']
        live_slugs = {p['slug'] for p in live_idx}
    except Exception as e:
        live_idx, live_slugs = [], set()
        print('live index fetch failed:', e)

    with open('_audit_work/audit_final.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['slug', 'status', 'ctype', 'xrobots', 'title_len', 'title', 'meta_len', 'meta',
                   'h1_count', 'h1', 'ld_ok', 'ld_bad', 'ld_types', 'ld_bad_url', 'canonical',
                   'robots_meta', 'final', 'in_local_index', 'in_live_index', 'error'])
        for r in rows:
            s = r['slug']
            w.writerow([s, r.get('status'), r.get('ctype', ''), r.get('xrobots', ''),
                        len(r.get('title', '')), r.get('title', ''), len(r.get('meta_desc', '')),
                        r.get('meta_desc', ''), r.get('h1_count', 0), r.get('h1', ''),
                        r.get('ld_ok', 0), r.get('ld_bad', 0), ';'.join(r.get('ld_types', [])),
                        r.get('ld_bad_url', 0), r.get('canonical', ''), r.get('robots_meta', ''),
                        r.get('final', ''), 'yes' if s in idx_slugs else 'no',
                        'yes' if s in live_slugs else 'no', r.get('error', '')])

    print('\n=== SUMMARY ===')
    print('pages:', len(rows))
    print('non-200:', sum(1 for r in rows if r.get('status') != 200))
    print('no title:', sum(1 for r in rows if r.get('status') == 200 and not r.get('title')))
    print('title len<10 or >70:', sum(1 for r in rows if r.get('status') == 200 and r.get('title') and not (10 <= len(r['title']) <= 70)))
    print('no meta:', sum(1 for r in rows if r.get('status') == 200 and not r.get('meta_desc')))
    print('meta len<50 or >160:', sum(1 for r in rows if r.get('status') == 200 and r.get('meta_desc') and not (50 <= len(r['meta_desc']) <= 160)))
    print('no h1:', sum(1 for r in rows if r.get('status') == 200 and r.get('h1_count', 0) == 0))
    print('multi h1:', sum(1 for r in rows if r.get('h1_count', 0) > 1))
    print('no ld:', sum(1 for r in rows if r.get('status') == 200 and r.get('ld_ok', 0) == 0 and not r.get('ld_bad')))
    print('ld invalid json:', sum(1 for r in rows if r.get('ld_bad', 0) > 0))
    print('ld bad url:', sum(1 for r in rows if r.get('ld_bad_url', 0) > 0))
    print('xrobots noindex:', sum(1 for r in rows if 'noindex' in (r.get('xrobots') or '').lower()))
    print('no canonical:', sum(1 for r in rows if r.get('status') == 200 and not r.get('canonical')))
    print('not in local index:', sum(1 for r in rows if r.get('status') == 200 and r['slug'] not in idx_slugs))
    print('index entries not served (local):', len(set(idx_slugs) - set(root_slugs)))
    print('live index entries:', len(live_slugs))
    print('live index missing from live crawl:', len(live_slugs - {r['slug'] for r in rows if r.get('status') == 200}))
    print('xrobots values:', {r.get('xrobots') for r in rows if r.get('xrobots')})

    # duplicates / soft 404s
    from collections import Counter
    titles = Counter(r.get('title') for r in rows if r.get('status') == 200 and r.get('title'))
    dups = [(t, c) for t, c in titles.items() if c > 1]
    print('\nduplicate titles:', len(dups))
    for t, c in sorted(dups, key=lambda x: -x[1])[:15]:
        print('  ', c, '|', t[:110])
    home = [r for r in rows if r.get('h1') and 'Every Homeowner Question' in r.get('h1', '')]
    print('homepage-shaped pages:', len(home))
    if home:
        print('  sample:', [r['slug'] for r in home[:10]])


if __name__ == '__main__':
    main()

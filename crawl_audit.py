import json, os, re, sys, csv
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
TIMEOUT = 20
WORKERS = 12

class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.in_li = False
        self.title = ''
        self.h1 = []
        self.h1_buf = []
        self.meta_desc = None
        self.ld_blocks = []
        self._ld = None
        self._ld_buf = []
        self._in_script = False
        self.h1_count = 0
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html' and 'lang' in a:
            self.lang = a['lang']
        if tag == 'title':
            self.in_title = True
        elif tag == 'h1':
            self.h1_count += 1
            self.in_h1 = True
            self.h1_buf = []
        elif tag == 'meta' and a.get('name', '').lower() == 'description' and self.meta_desc is None:
            self.meta_desc = a.get('content', '')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._in_script = True
            self._ld_buf = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.in_h1 = False
            self.h1.append(' '.join(''.join(self.h1_buf).split()))
        elif tag == 'script' and self._in_script:
            self._in_script = False
            self.ld_blocks.append(''.join(self._ld_buf))

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.h1_buf.append(data)
        if self._in_script:
            self._ld_buf.append(data)

def parse_html(html):
    p = Extractor()
    try:
        p.feed(html)
        p.close()
    except Exception:
        pass
    title = ' '.join(p.title.split())
    h1s = [' '.join(h.split()) for h in p.h1]
    ld = []
    invalid = 0
    types = []
    bad_url_blocks = 0
    for block in p.ld_blocks:
        s = block.strip()
        if not s:
            continue
        try:
            obj = json.loads(s)
        except Exception:
            invalid += 1
            continue
        ld.append(obj)
        if 'https://https://' in json.dumps(obj) or '.knox-demand.pages.dev.knox-demand' in json.dumps(obj):
            bad_url_blocks += 1
        if isinstance(obj, dict):
            t = obj.get('@type')
            if isinstance(t, list):
                types.extend(t)
            elif t:
                types.append(t)
        elif isinstance(obj, list):
            for o in obj:
                if isinstance(o, dict) and o.get('@type'):
                    types.append(o['@type'])
    return {
        'title': title,
        'meta_desc': p.meta_desc or '',
        'h1s': h1s,
        'h1_count': p.h1_count,
        'ld_valid': len(ld),
        'ld_invalid_json': invalid,
        'ld_bad_url_blocks': bad_url_blocks,
        'ld_types': sorted(set(types)),
    }

def fetch(path):
    url = BASE + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEO-Audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            final = r.geturl()
            status = r.status
            ctype = r.headers.get('Content-Type', '')
            body = r.read()
    except urllib.error.HTTPError as e:
        return {'path': path, 'url': url, 'status': e.code, 'final': url, 'ctype': '', 'html': '', 'error': str(e)}
    except Exception as e:
        return {'path': path, 'url': url, 'status': 0, 'final': url, 'ctype': '', 'html': '', 'error': repr(e)}
    text = body.decode('utf-8', 'ignore')
    info = parse_html(text)
    info.update({'path': path, 'url': url, 'status': status, 'final': final, 'ctype': ctype, 'html': text})
    return info

def main():
    idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
    indexed = {p['slug'] for p in idx}
    root = sorted(f for f in os.listdir('.') if f.endswith('.html') and os.path.isfile(f))
    all_slugs = root  # everything in root is served
    print('root html files:', len(root), 'indexed:', len(indexed), 'union:', len(set(all_slugs) | indexed))
    paths = sorted(set(all_slugs) | indexed)
    rows = []
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(fetch, '/' + s): s for s in paths}
        if limit:
            items = list(futs.items())[:limit]
            futs = dict(items)
        done = 0
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            if done % 100 == 0:
                print('fetched', done, '/', len(paths), flush=True)
            rows.append(r)

    # enrich from search index
    by_slug = {p['slug']: p for p in idx}
    for r in rows:
        s = r['path'].lstrip('/')
        p = by_slug.get(s)
        r['indexed'] = bool(p)
        r['idx_title'] = p.get('title', '') if p else ''
        r['idx_desc'] = p.get('description', '') if p else ''

    def status_mark(r):
        if r['status'] != 200:
            return f"HTTP {r['status']}"
        if not r['html']:
            return 'HTTP 200 (empty)'
        return '200'

    def title_mark(r):
        if r['status'] != 200:
            return '-'
        t = r['title']
        if not t:
            return 'MISSING'
        if len(t) < 10 or len(t) > 70:
            return f"{t} [{len(t)}]"
        return t

    def meta_mark(r):
        if r['status'] != 200:
            return '-'
        m = r['meta_desc']
        if not m:
            return 'MISSING'
        if len(m) < 50 or len(m) > 160:
            return f"{m[:60]}... [{len(m)}]"
        return m

    def h1_mark(r):
        if r['status'] != 200:
            return '-'
        if r['h1_count'] == 0:
            return 'MISSING'
        if r['h1_count'] > 1:
            return f"{r['h1s'][0]} (+{r['h1_count']-1})"
        return r['h1s'][0]

    def schema_mark(r):
        if r['status'] != 200:
            return '-'
        if r['ld_invalid_json']:
            return f"INVALID JSON x{r['ld_invalid_json']}"
        if r['ld_valid'] == 0:
            return 'MISSING'
        return ', '.join(r['ld_types'][:4])

    out = []
    for r in rows:
        out.append({
            'page': r['path'],
            'status': r['status'],
            'http': r['status'],
            'final': r['final'],
            'title': r['title'],
            'meta': r['meta_desc'],
            'h1': r['h1s'][0] if r['h1s'] else '',
            'h1_count': r['h1_count'],
            'schema_blocks': r['ld_valid'],
            'schema_invalid': r['ld_invalid_json'],
            'schema_bad_url': r['ld_bad_url_blocks'],
            'schema_types': '|'.join(r['ld_types']),
            'indexed': r['indexed'],
            'idx_title': r['idx_title'],
            'idx_desc': r['idx_desc'],
            'error': r.get('error', ''),
        })

    with open('audit_live.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    # summary
    total = len(out)
    non200 = [r for r in out if r['status'] != 200]
    no_title = [r for r in out if r['status'] == 200 and not r['title']]
    no_meta = [r for r in out if r['status'] == 200 and not r['meta']]
    no_h1 = [r for r in out if r['status'] == 200 and r['h1_count'] == 0]
    multi_h1 = [r for r in out if r['status'] == 200 and r['h1_count'] > 1]
    no_schema = [r for r in out if r['status'] == 200 and r['schema_blocks'] == 0 and not r['schema_invalid']]
    bad_json = [r for r in out if r['schema_invalid']]
    bad_url = [r for r in out if str(r['schema_bad_url']) not in ('0', '')]
    not_indexed = [r for r in out if not r['indexed']]
    title_bad_len = [r for r in out if r['status'] == 200 and r['title'] and not (10 <= len(r['title']) <= 70)]
    meta_bad_len = [r for r in out if r['status'] == 200 and r['meta'] and not (50 <= len(r['meta']) <= 160)]

    print('\n=== SUMMARY ===')
    print('pages crawled:', total)
    print('HTTP 200:', sum(1 for r in out if r['status'] == 200))
    print('non-200:', len(non200))
    print('missing title:', len(no_title))
    print('missing meta:', len(no_meta))
    print('missing H1:', len(no_h1))
    print('multiple H1:', len(multi_h1))
    print('no JSON-LD:', len(no_schema))
    print('invalid JSON-LD:', len(bad_json))
    print('JSON-LD malformed URL:', len(bad_url))
    print('title len out of 10-70:', len(title_bad_len))
    print('meta len out of 50-160:', len(meta_bad_len))
    print('not in search-index:', len(not_indexed))
    print('indexed missing from root:', len(indexed - set(root)))

    if non200:
        print('\nNON-200:')
        for r in sorted(non200, key=lambda x: -x['status'])[:50]:
            print(' ', r['status'], r['page'], r.get('error', ''))
    if no_title:
        print('\nMISSING TITLE:', len(no_title), [r['page'] for r in no_title[:20]])
    if no_meta:
        print('\nMISSING META:', len(no_meta), [r['page'] for r in no_meta[:20]])
    if no_h1:
        print('\nMISSING H1:', len(no_h1), [r['page'] for r in no_h1[:20]])
    if multi_h1:
        print('\nMULTI H1:', len(multi_h1), [(r['page'], r['h1_count']) for r in multi_h1[:20]])
    if no_schema:
        print('\nNO SCHEMA:', len(no_schema), [r['page'] for r in no_schema[:30]])
    if bad_json:
        print('\nBAD JSON-LD:', len(bad_json), [r['page'] for r in bad_json[:20]])
    if bad_url:
        print('\nJSON-LD WITH MALFORMED URL:', len(bad_url), [r['page'] for r in bad_url[:30]])
    if not_indexed:
        print('\nNOT INDEXED (sample):', len(not_indexed), sorted(r['page'] for r in not_indexed)[:20])

if __name__ == '__main__':
    main()

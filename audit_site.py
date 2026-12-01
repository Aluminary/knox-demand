import csv
import json, re, sys, io, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
INDEX = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/Nathans first comput/knox/search-index.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'C:/Users/Nathans first comput/knox/audit_output.csv'
TIMEOUT = 15

def fetch(slug):
    url = BASE + '/' + slug
    req = Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urlopen(req, timeout=TIMEOUT) as r:
            body = r.read()
            code = r.status
        ct = r.headers.get('Content-Type', '')
    except HTTPError as e:
        body = e.read() if hasattr(e, 'read') else b''
        code = e.code
        ct = ''
    except Exception as e:
        return (slug, 0, '', '', '', 'ERR:' + str(e))
    # decode
    try:
        text = body.decode('utf-8', errors='replace')
    except Exception:
        text = ''
    # title
    m = re.search(r'<title>(.*?)</title>', text, re.S)
    title = m.group(1).strip() if m else ''
    # meta description
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', text, re.I)
    meta = m.group(1).strip() if m else ''
    # h1
    m = re.search(r'<h1[^>]*>(.*?)</h1>', text, re.S)
    h1 = m.group(1).strip() if m else ''
    # json-ld
    ld_blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', text, re.S)
    schema = ''
    if ld_blocks:
        try:
            first = ld_blocks[0].strip()
            schema = first[:200]
        except Exception:
            schema = ''
    return (slug, code, title, h1, meta, schema)

def main():
    d = json.load(open(INDEX))
    pages = d['pages']
    slugs = [x.get('slug') for x in pages if x.get('slug')]
    print('total slugs:', len(slugs), flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(fetch, s): s for s in slugs}
        for i, f in enumerate(as_completed(futs)):
            slug = futs[f]
            try:
                res = f.result()
            except Exception as e:
                res = (slug, 0, '', '', '', 'ERR:' + str(e))
            results.append(res)
            if (i + 1) % 100 == 0:
                print('  ...', i + 1, flush=True)
    # summary
    ok = [r for r in results if r[1] == 200]
    bad = [r for r in results if r[1] != 200]
    print('\n=== SUMMARY ===')
    print('200:', len(ok), ' non-200:', len(bad), ' total:', len(results))
    print('\nnon-200 pages:')
    for r in sorted(bad, key=lambda x: x[1]):
        print(' ', r[1], r[0])
    # write csv (csv.writer quotes fields containing commas)
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['slug', 'http', 'title', 'h1', 'meta', 'schema'])
        w.writerows(results)
    print('wrote', OUT)
    # print first 30 rows
    print('\n=== FIRST 30 ===')
    for r in results[:30]:
        print('|', r[0], '|', r[1], '|', r[2][:40], '|', r[3][:30], '|', r[4][:40], '|', 'Y' if r[5] else 'N')

if __name__ == '__main__':
    main()

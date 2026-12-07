import json, os, re, sys, time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from htmlscan import scan_html

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
INDEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live_si.json')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live_results.jsonl')
EXTRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extra_results.json')

slugs = [p['slug'] for p in json.load(open(INDEX, encoding='utf-8'))['pages']]

HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; KnoxSEOAudit/1.0)'}
S = requests.Session()
S.headers.update(HEADERS)


def fetch(url):
    try:
        r = S.get(url, timeout=25, allow_redirects=True)
        return r
    except Exception as e:
        return e


def check(slug):
    url = BASE + '/' + slug[:-5] if slug.lower().endswith('.html') else BASE + '/' + slug
    r = fetch(url)
    if isinstance(r, Exception):
        return {'slug': slug, 'url': url, 'error': str(r)}
    try:
        text = r.text
    except Exception:
        text = ''
    d = scan_html(text)
    return {
        'slug': slug,
        'url': url,
        'final_url': r.url,
        'status': r.status_code,
        'bytes': len(text),
        'ctype': r.headers.get('content-type', ''),
        'title': d['title'],
        'title_count': d['title_count'],
        'meta_desc': d['meta_desc'],
        'meta_desc_count': d['meta_desc_count'],
        'h1': d['h1'][:3],
        'h1_count': d['h1_count'],
        'ld_count': d['ld_count'],
        'ld_types': d['ld_types'],
        'ld_invalid': d['ld_invalid'],
        'ld_bad_url': d['ld_bad_url'],
        'faq_q': d['faq_q'],
        'article_img': d['article_img'],
        'article_date': d['article_date'],
        'breadcrumb': d['breadcrumb'],
        'links': d['links'],
    }


def main():
    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(check, s): s for s in slugs}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                results.append(fut.result())
            except Exception as e:
                results.append({'slug': futs[fut], 'error': str(e)})
            if i % 100 == 0:
                print(f'{i}/{len(slugs)} {time.time()-t0:.0f}s', flush=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        for r in sorted(results, key=lambda x: x['slug']):
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('wrote', OUT, len(results), 'in', round(time.time() - t0, 1), 's')

    # Extra local pages not in the search index: sample test on live
    root = r'C:\Users\Nathans first comput\knox'
    idx = set(slugs)
    import os as _os
    allhtml = [f for f in _os.listdir(root) if f.lower().endswith('.html') and not f.startswith('_')]
    pagefiles = [f for f in allhtml if f == 'index.html' or re.match(r'^page\d+.*\.html$', f, re.I)]
    extras = sorted(set(pagefiles) - idx)
    sample = extras[:12] + extras[-12:]
    ext_res = []
    for s in sample:
        r = fetch(BASE + '/' + s[:-5] if s.lower().endswith('.html') else BASE + '/' + s)
        if isinstance(r, Exception):
            ext_res.append({'slug': s, 'error': str(r)})
            continue
        d = scan_html(r.text)
        ext_res.append({'slug': s, 'status': r.status_code, 'final_url': r.url, 'bytes': len(r.text),
                        'title': d['title'], 'h1': d['h1'][:1], 'ld_types': d['ld_types']})
        print('EXTRA', s, r.status_code, len(r.text), d['title'][:70], flush=True)
    json.dump(ext_res, open(EXTRA, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('wrote', EXTRA)


if __name__ == '__main__':
    main()
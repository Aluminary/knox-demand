import json, os, re, csv, hashlib, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse
import urllib.request
from bs4 import BeautifulSoup

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
OUT = os.path.join(os.getcwd(), '_cron_audit_20261206')

def norm_slug(s):
    s = s.strip()
    if s == 'index.html':
        return '/'
    if s.endswith('.html'):
        return '/' + s[:-5]
    return '/' + s

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/json;q=0.9,*/*;q=0.8'})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return {
                'status': r.status,
                'final_url': r.geturl(),
                'headers': {k.lower(): v for k, v in r.headers.items()},
                'body': body,
                'ms': int((time.time() - t0) * 1000),
                'error': None,
            }
    except urllib.error.HTTPError as e:
        body = e.read() if e.fp else b''
        return {
            'status': e.code,
            'final_url': url,
            'headers': {k.lower(): v for k, v in e.headers.items()} if e.headers else {},
            'body': body,
            'ms': int((time.time() - t0) * 1000),
            'error': None,
        }
    except Exception as e:
        return {'status': 0, 'final_url': url, 'headers': {}, 'body': b'', 'ms': int((time.time() - t0) * 1000), 'error': repr(e)}

def clean_text(s):
    if not s:
        return ''
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def parse(body):
    html = body.decode('utf-8', 'replace')
    soup = BeautifulSoup(html, 'html.parser')
    title = clean_text(soup.title.get_text(' ', strip=True)) if soup.title else ''
    desc = ''
    desc_name = ''
    desc_og = ''
    for tag in soup.find_all('meta'):
        n = (tag.get('name') or tag.get('property') or '').lower()
        if n in ('description', 'og:description') and tag.get('content'):
            val = clean_text(tag.get('content'))
            if n == 'description':
                desc_name = val
            else:
                desc_og = val
            if not desc:
                desc = val
    h1s = [clean_text(h.get_text(' ', strip=True)) for h in soup.find_all('h1')]
    h1s = [h for h in h1s if h]
    canonical = ''
    link = soup.find('link', rel=re.compile('canonical', re.I))
    if link and link.get('href'):
        canonical = link.get('href')
    ld_blocks = soup.find_all('script', attrs={'type': re.compile('ld\\+json', re.I)})
    ld_types, ld_errors = [], []
    for b in ld_blocks:
        raw = b.string or b.get_text() or ''
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
            if isinstance(obj, dict):
                ld_types.append(obj.get('@type') or 'Unknown')
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict):
                        ld_types.append(o.get('@type') or 'Unknown')
        except Exception as e:
            ld_errors.append(str(e))
    # canonical may be relative
    return {
        'title': title,
        'desc': desc,
        'desc_name': desc_name,
        'desc_og': desc_og,
        'h1': h1s,
        'h1_count': len(h1s),
        'canonical': canonical,
        'ld_types': ld_types,
        'ld_count': len(ld_blocks),
        'ld_valid': len(ld_errors) == 0,
        'ld_errors': ld_errors,
    }

def main():
    d = json.load(open('search-index.json', encoding='utf-8'))
    slugs = [p['slug'] for p in d['pages']]
    core = ['about.html', 'browse.html', 'glossary.html', 'privacy.html', 'search.html',
            'page08-electrical.html', 'page500-story-home-journey.html', 'page501-story-home-fixes-planting.html']
    seen = set()
    urls = []
    for s in slugs + core:
        u = norm_slug(s)
        if u not in seen:
            seen.add(u)
            urls.append((s, u))
    print('URLs to crawl:', len(urls), file=sys.stderr)

    # homepage hash for soft-404 detection
    hp = fetch(BASE + '/')
    home_md5 = hashlib.md5(hp['body']).hexdigest() if hp['body'] else ''
    print('homepage status', hp['status'], 'md5', home_md5[:8], file=sys.stderr)

    results = []
    def worker(item):
        slug, url = item
        r = fetch(BASE + url)
        rec = {'slug': slug, 'path': url, 'url': BASE + url, 'http': r['status'],
               'final_url': r['final_url'], 'ms': r['ms'], 'error': r['error'],
               'x_robots': r['headers'].get('x-robots-tag', ''),
               'content_type': r['headers'].get('content-type', '')}
        if r['body']:
            rec['md5'] = hashlib.md5(r['body']).hexdigest()
            rec['size'] = len(r['body'])
            p = parse(r['body'])
            rec.update({k: p[k] for k in ('title', 'desc', 'desc_name', 'desc_og', 'h1', 'h1_count', 'canonical', 'ld_types', 'ld_count', 'ld_valid', 'ld_errors')})
            rec['soft_404'] = (rec['md5'] == home_md5)
        else:
            rec.update({'title': '', 'desc': '', 'desc_name': '', 'desc_og': '', 'h1': [], 'h1_count': 0, 'canonical': '',
                       'ld_types': [], 'ld_count': 0, 'ld_valid': False, 'ld_errors': [], 'md5': '', 'size': 0, 'soft_404': False})
        return rec

    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(worker, u): u for u in urls}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:
                slug, url = futs[f]
                results.append({'slug': slug, 'path': url, 'url': BASE + url, 'http': 0, 'error': repr(e)})
            if i % 100 == 0:
                print('progress', i, file=sys.stderr)

    results.sort(key=lambda r: r['path'])
    with open(OUT + '.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    with open(OUT + '.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['slug', 'path', 'url', 'http', 'title', 'h1', 'meta_name_len', 'meta_name', 'meta_og_len', 'meta_og', 'schema_types', 'schema_count', 'schema_valid', 'canonical', 'x_robots', 'soft_404', 'status', 'issues'])
        for r in results:
            issues = []
            if r['http'] != 200:
                issues.append(f"HTTP {r['http']}")
            if not r.get('title'):
                issues.append('missing title')
            elif len(r['title']) > 60:
                issues.append(f"title {len(r['title'])}>60")
            if not r.get('desc_name'):
                issues.append('missing meta description')
            elif len(r.get('desc_name', '')) > 160:
                issues.append(f"meta {len(r['desc_name'])}>160")
            if r.get('h1_count', 0) == 0:
                issues.append('missing H1')
            if r.get('h1_count', 0) > 1:
                issues.append(f"multiple H1 ({r['h1_count']})")
            if not r.get('ld_count'):
                issues.append('no JSON-LD')
            elif not r.get('ld_valid'):
                issues.append('invalid JSON-LD')
            if not r.get('canonical'):
                issues.append('missing canonical')
            if r.get('x_robots'):
                issues.append('x-robots: ' + r['x_robots'])
            if r.get('soft_404'):
                issues.append('soft 404 (homepage body)')
            status = 'OK' if not issues else '; '.join(issues)
            w.writerow([r['slug'], r['path'], r['url'], r['http'], r.get('title', ''), ' | '.join(r.get('h1', [])[:1]), len(r.get('desc_name', '')), r.get('desc_name', ''), len(r.get('desc_og', '')), r.get('desc_og', ''), ','.join(r.get('ld_types', [])), r.get('ld_count', 0), r.get('ld_valid', False), r.get('canonical', ''), r.get('x_robots', ''), r.get('soft_404', False), status, ' '.join(issues)])

    print('done', len(results), file=sys.stderr)

if __name__ == '__main__':
    main()

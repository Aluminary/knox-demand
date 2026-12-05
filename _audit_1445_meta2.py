import json, re, time, html as htmlmod
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (compatible; seo-audit/1.0)'
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
pages = list(dict.fromkeys([p['slug'] for p in si] + [
    'about.html', 'glossary.html', 'search.html', 'page08-electrical.html',
    'page500-story-home-journey.html.html', 'page501-story-home-fixes-planting.html.html',
]))

def fetch(path):
    try:
        r = requests.get(BASE + '/' + path.lstrip('/'), headers={'User-Agent': UA}, timeout=25, allow_redirects=True)
        return path, r.status_code, r.text, r.headers
    except Exception as e:
        return path, None, '', {}

def counts(h):
    desc_valid = len(re.findall(r'<meta\b[^>]*\bname\s*=\s*["\']description["\'][^>]*>', h, re.I | re.S))
    stray = len(re.findall(r'(?<!<meta\b)\bname\s*=\s*["\']description["\']', h, re.I))
    titles = len(re.findall(r'<title\b[^>]*>', h, re.I))
    robots = re.findall(r'<meta\b[^>]*\bname\s*=\s*["\']robots["\'][^>]*>', h, re.I)
    canon = len(re.findall(r'<link\b[^>]*\brel\s*=\s*["\']canonical["\'][^>]*>', h, re.I))
    return desc_valid, stray, titles, robots, canon

out = {}
t0 = time.time()
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = {ex.submit(fetch, p): p for p in pages}
    for i, f in enumerate(as_completed(futs), 1):
        p, code, body, hdr = f.result()
        dv, stray, tt, robots, canon = counts(body)
        out[p] = {'code': code, 'desc_valid': dv, 'stray_desc': stray, 'title_tags': tt,
                  'robots_meta': robots, 'canonical_tags': canon,
                  'x_robots': hdr.get('x-robots-tag', '')}
        if i % 100 == 0:
            print('...', i, '/', len(pages), flush=True)
print('done', round(time.time() - t0, 1), 's')

print('\ndesc_valid distribution:', dict(sorted(__import__('collections').Counter(v['desc_valid'] for v in out.values()).items())))
print('stray_desc distribution:', dict(sorted(__import__('collections').Counter(v['stray_desc'] for v in out.values()).items())))
print('title_tags distribution:', dict(sorted(__import__('collections').Counter(v['title_tags'] for v in out.values()).items())))
print('canonical tags distribution:', dict(sorted(__import__('collections').Counter(v['canonical_tags'] for v in out.values()).items())))
print('pages with desc_valid != 1:', [(p, v['desc_valid'], v['stray_desc']) for p, v in out.items() if v['desc_valid'] != 1 or v['stray_desc'] > 1])
print('pages with title_tags != 1:', [(p, v['title_tags']) for p, v in out.items() if v['title_tags'] != 1])
print('meta robots noindex:', [(p, v['robots_meta']) for p, v in out.items() if any('noindex' in x.lower() for x in v['robots_meta'])])
print('meta robots present:', [(p, v['robots_meta']) for p, v in out.items() if v['robots_meta']][:10])
print('xrobots values:', dict(sorted(__import__('collections').Counter(v['x_robots'] for v in out.values()).items())))
import csv, collections, json, os, urllib.request, urllib.error

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
by_slug = {r['slug']: r for r in rows}

print('=== DUPLICATE META ===')
metas = collections.defaultdict(list)
for r in rows:
    if r['meta']:
        metas[r['meta']].append(r['slug'])
dups = {m: s for m, s in metas.items() if len(s) > 1}
print('groups:', len(dups), 'pages involved:', sum(len(v) for v in dups.values()))
for m, s in sorted(dups.items(), key=lambda x: -len(x[1]))[:8]:
    print(f'  {len(s)} | {m[:110]}')
    print('    ', s[:5])

print('\n=== MISSING META (15) ===')
for r in rows:
    if not r['meta']:
        print(f"{r['slug']} | 200 | {r['title'][:70]} | H1: {r['h1'][:60]} | Schema: {r['ld_types'] or 'none'} | Status: FAIL meta")

print('\n=== BAD SCHEMA URL (17) ===')
for r in rows:
    if r['ld_bad_url'] not in ('0', '0.0', ''):
        print(f"{r['slug']} | {r['ld_types']} | bad_url={r['ld_bad_url']} | Status: WARN schema URL")

print('\n=== SEARCH-INDEX COVERAGE ===')
req = urllib.request.Request(BASE + '/search-index.json', headers={'User-Agent': 'Mozilla/5.0'})
si = json.loads(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
si_slugs = {p['slug'] for p in si['pages']}
print('live search-index:', len(si_slugs), 'crawled:', len(rows))
print('crawled not indexed:', len(set(by_slug) - si_slugs))
print('indexed not crawled:', len(si_slugs - set(by_slug)))

# repo files
repo = set()
for fn in os.listdir('content'):
    if fn.endswith('.html'):
        repo.add(fn)
print('\nrepo content html:', len(repo))
not_indexed = sorted(repo - si_slugs)
print('repo files not in live index:', len(not_indexed))
for s in not_indexed:
    url = BASE + '/' + s
    try:
        req2 = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req2, timeout=20) as resp:
            code = resp.status
            final = resp.geturl()
            body = resp.read(2000).decode('utf-8', 'ignore')
            import re
            t = re.search(r'<title>(.*?)</title>', body, re.S)
            t = ' '.join(t.group(1).split()) if t else ''
    except urllib.error.HTTPError as e:
        code, final, t = e.code, e.geturl(), ''
    except Exception as e:
        code, final, t = 0, str(e), ''
    print(f'  {s} | HTTP {code} | final {final.replace(BASE, "")} | title: {t[:70]}')

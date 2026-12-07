import json, csv, os, collections, subprocess, hashlib

OUT = '_cron_audit_20261206.json'
rows = json.load(open(OUT, encoding='utf-8'))
print('total', len(rows))
print('http', collections.Counter(r['http'] for r in rows))
print('x_robots', collections.Counter(r.get('x_robots', '') for r in rows))
print('soft404', sum(1 for r in rows if r.get('soft_404')))
print('missing title', sum(1 for r in rows if not r.get('title')))
print('missing meta', sum(1 for r in rows if not r.get('desc')))
print('missing h1', sum(1 for r in rows if r.get('h1_count', 0) == 0))
print('multi h1', sum(1 for r in rows if r.get('h1_count', 0) > 1))
print('no ld', sum(1 for r in rows if r.get('ld_count', 0) == 0))
print('invalid ld', sum(1 for r in rows if r.get('ld_count', 0) > 0 and not r.get('ld_valid')))
print('missing canonical', sum(1 for r in rows if not r.get('canonical')))
print('title >60', sum(1 for r in rows if len(r.get('title', '')) > 60))
print('meta >160', sum(1 for r in rows if len(r.get('desc', '')) > 160))

print('\n-- non-200 --')
for r in rows:
    if r['http'] != 200:
        print(r['http'], r['path'], r.get('error'), r.get('size'))

print('\n-- soft 404 --')
for r in rows:
    if r.get('soft_404'):
        print(r['path'], r['http'], repr(r.get('title', '')[:60]), r.get('size'))

print('\n-- missing meta --')
for r in rows:
    if not r.get('desc'):
        print(r['path'], r['http'], repr(r.get('title', '')[:70]))

print('\n-- missing h1 --')
for r in rows:
    if r.get('h1_count', 0) == 0:
        print(r['path'], r['http'], repr(r.get('title', '')[:70]))

print('\n-- no ld --')
for r in rows:
    if r.get('ld_count', 0) == 0:
        print(r['path'], r['http'], repr(r.get('title', '')[:70]))

print('\n-- invalid ld --')
for r in rows:
    if r.get('ld_count', 0) > 0 and not r.get('ld_valid'):
        print(r['path'], r.get('ld_errors'))

print('\n-- missing canonical --')
for r in rows:
    if not r.get('canonical'):
        print(r['path'], r['http'], repr(r.get('title', '')[:70]))

print('\n-- duplicate titles (groups >1) --')
groups = collections.defaultdict(list)
for r in rows:
    if r.get('title'):
        groups[r['title']].append(r['path'])
dups = {k: v for k, v in groups.items() if len(v) > 1}
print('dup groups', len(dups), 'pages', sum(len(v) for v in dups.values()))
for k, v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:20]:
    print(len(v), repr(k[:90]), v[:6])

print('\n-- title length distribution --')
lens = [len(r.get('title', '')) for r in rows if r.get('title')]
print('min', min(lens), 'max', max(lens), 'avg', round(sum(lens)/len(lens), 1))
print('over 60:', [(r['path'], len(r['title'])) for r in rows if len(r.get('title','')) > 60][:30])

print('\n-- core pages --')
for r in rows:
    if r['slug'] in ('about.html','browse.html','glossary.html','privacy.html','search.html','page08-electrical.html','page500-story-home-journey.html','page501-story-home-fixes-planting.html'):
        print(r['slug'], r['http'], r.get('soft_404'), repr(r.get('title', '')[:70]), r.get('size'))

# deployed search index compare
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
out = subprocess.run(['curl', '-s', '-A', UA, 'https://5cd66aa1.knox-demand.pages.dev/search-index.json'], capture_output=True, text=True)
local = open('search-index.json', encoding='utf-8').read()
print('\ndeployed si identical to local:', out.stdout == local, 'chars', len(out.stdout), len(local))
if out.stdout != local:
    dj = json.loads(out.stdout)
    print('deployed pages', len(dj['pages']), 'local pages', len(json.loads(local)['pages']))
    ds = {p['slug'] for p in dj['pages']}
    ls = {p['slug'] for p in json.loads(local)['pages']}
    print('only deployed', list(ds - ls)[:20], len(ds - ls))
    print('only local', list(ls - ds)[:20], len(ls - ds))

import json, csv, collections, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
crawl_slugs = [r['slug'] for r in rows]
print('crawl rows:', len(crawl_slugs), 'unique:', len(set(crawl_slugs)))

# live search-index
req = urllib.request.Request(BASE + '/search-index.json', headers={'User-Agent': 'Mozilla/5.0'})
live_si = json.loads(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
si_slugs = [p['slug'] for p in live_si.get('pages', [])]
print('live search-index pages:', len(si_slugs), 'unique:', len(set(si_slugs)))
print('crawl - si:', len(set(crawl_slugs) - set(si_slugs)), sorted(set(crawl_slugs) - set(si_slugs))[:10])
print('si - crawl:', len(set(si_slugs) - set(crawl_slugs)), sorted(set(si_slugs) - set(crawl_slugs))[:10])

# duplicate titles / h1s
titles = collections.Counter(r['title'] for r in rows)
dups_t = [(t, c) for t, c in titles.items() if c > 1]
print('\nduplicate titles:', len(dups_t))
for t, c in sorted(dups_t, key=lambda x: -x[1])[:10]:
    print(' ', c, t[:100])
h1s = collections.Counter(r['h1'] for r in rows)
dups_h = [(t, c) for t, c in h1s.items() if c > 1 and t]
print('duplicate h1s:', len(dups_h))
for t, c in sorted(dups_h, key=lambda x: -x[1])[:10]:
    print(' ', c, t[:100])
metas = collections.Counter(r['meta'] for r in rows if r['meta'])
dups_m = [(t, c) for t, c in metas.items() if c > 1]
print('duplicate metas:', len(dups_m))
for t, c in sorted(dups_m, key=lambda x: -x[1])[:10]:
    print(' ', c, t[:100])

print('\ncanonical non-empty:', sum(1 for r in rows if r['canonical'].strip()))
print('og:description missing:', sum(1 for r in rows if not r['og_desc_len'] or r['og_desc_len'] == '0'))
print('x-robots values:', collections.Counter(r['xrobots'] for r in rows))
print('status:', collections.Counter(r['status'] for r in rows))
print('ld blocks per page:', collections.Counter(r['ld_ok'] for r in rows))
print('ld types per page (top):')
c = collections.Counter(r['ld_types'] for r in rows)
for k, v in c.most_common(10):
    print(' ', v, k)

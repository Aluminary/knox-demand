import json, re, html as htmlmod
from collections import Counter

d = json.load(open('_audit_live_1204.json'))
print('total:', len(d))

# schema type distribution
tc = Counter()
for x in d:
    for t in x['schema_types']:
        tc[t] += 1
print('\nschema @type counts (top 20):')
for t, n in tc.most_common(20):
    print('  %-28s %d' % (t, n))
print('pages with any schema:', sum(1 for x in d if x['schema_count'] > 0))
print('pages with 0 schema:', sum(1 for x in d if x['schema_count'] == 0))

print('\n--- NO_META pages ---')
for x in d:
    if 'NO_META' in x['issues']:
        print(' ', x['page'], '| title=', x['title'][:70] if x['title'] else None)

print('\n--- NO_H1 pages ---')
for x in d:
    if 'NO_H1' in x['issues']:
        print(' ', x['page'], repr(x['title']))

print('\n--- title/meta/h1 stats ---')
lens = [x['title_len'] for x in d if x['title_len']]
print('title len: min %d max %d avg %.0f' % (min(lens), max(lens), sum(lens)/len(lens)))
ml = [x['meta_len'] for x in d if x['meta_len']]
print('meta len: min %d max %d avg %.0f' % (min(ml), max(ml), sum(ml)/len(ml)) if ml else 'meta: none')
print('titles <50:', sum(1 for x in d if x['title_len'] and x['title_len'] < 50))
print('titles >60:', sum(1 for x in d if x['title_len'] and x['title_len'] > 60))
print('metas <150:', sum(1 for x in d if x['meta_len'] and x['meta_len'] < 150))
print('metas >160:', sum(1 for x in d if x['meta_len'] and x['meta_len'] > 160))
print('multi h1:', sum(1 for x in d if x['h1_count'] > 1))
print('zero h1:', sum(1 for x in d if x['h1_count'] == 0))
print('bad jsonld:', sum(1 for x in d if x['schema_bad']))
print('bad jsonld pages:', [x['page'] for x in d if x['schema_bad']][:10])

# inspect actual homepage + about.html raw head
import urllib.request
def head(path, n=3500):
    req = urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev/' + path.lstrip('/'),
                                 headers={'User-Agent': 'Mozilla/5.0'})
    b = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
    return b[:n]

print('\n=================== index.html head ===================')
print(head('index.html'))
print('\n=================== about.html head ===================')
print(head('about.html'))
import csv, json
from collections import Counter

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
home_title = 'Knox Demand | Every Homeowner Question, Answered'

non = [r for r in rows if r['slug'] not in idxslugs]
print('non-indexed pages:', len(non))
print('  with homepage title:', sum(1 for r in non if r['title'] == home_title))
print('  with own title:', sum(1 for r in non if r['title'] != home_title))
print('\nnon-indexed with own title (first 30):')
for r in [x for x in non if x['title'] != home_title][:30]:
    print(' ', r['slug'], '|', r['title'][:70], '| h1=', r['h1'][:50])

print('\nin index but homepage title:', sum(1 for r in rows if r['slug'] in idxslugs and r['title'] == home_title and r['slug'] != 'index.html'))

# do all indexed pages have matching live title vs index title?
mismatch = []
for p in idx:
    r = next((x for x in rows if x['slug'] == p['slug']), None)
    if not r:
        mismatch.append((p['slug'], 'NOT SERVED', ''))
    elif r['title'] != p.get('title', ''):
        mismatch.append((p['slug'], r['title'][:60], p.get('title', '')[:60]))
print('\nindexed pages where live title != index title:', len(mismatch))
for m in mismatch[:10]:
    print(' ', m)

# H1 coverage for indexed pages
no_h1 = [r['slug'] for r in rows if r['slug'] in idxslugs and r['h1_count'] == '0']
print('\nindexed pages without H1:', len(no_h1), no_h1[:10])

# meta lengths distribution
ml = [int(r['meta_len']) for r in rows if r['slug'] in idxslugs and r['meta_len']]
print('\nindexed pages with meta:', len(ml), 'min', min(ml) if ml else 0, 'max', max(ml) if ml else 0)

# ld block counts on indexed pages
import collections
ld = collections.Counter(int(r['ld_ok']) for r in rows if r['slug'] in idxslugs)
print('ld_ok block counts (indexed):', ld.most_common())

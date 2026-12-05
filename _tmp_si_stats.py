import json, collections, os, re
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
print('entries:', len(si))
print('unique slugs:', len(set(p['slug'] for p in si)))
print('empty desc:', sum(1 for p in si if not (p.get('description') or '').strip()))
print('empty title:', sum(1 for p in si if not (p.get('title') or '').strip()))
titles = collections.Counter(p.get('title') for p in si)
print('unique titles:', len(titles))
print('top titles:', titles.most_common(8))
print('pages in top 5:', sum(c for t, c in titles.most_common(5)))
# duplicate title groups with >1
dups = [(t, c) for t, c in titles.most_common() if c > 1]
print('duplicate title groups:', len(dups))
print('pages in dup groups:', sum(c for _, c in dups))
print('largest dup:', dups[:3])
# check slug file existence
missing = [p['slug'] for p in si if not os.path.exists(p['slug'])]
print('missing local files:', len(missing), missing[:5])
# descriptions length distribution
lens = [len(p.get('description') or '') for p in si]
print('desc len: 0=', sum(1 for x in lens if x == 0), '<120=', sum(1 for x in lens if 0 < x < 120), '>=120=', sum(1 for x in lens if x >= 120))
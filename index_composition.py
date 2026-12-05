import json, re, collections

idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
print('index entries:', len(idx))
hyphen = [p for p in idx if re.match(r'^page\d{2}-', p['slug'])]
underscore = [p for p in idx if re.match(r'^page\d{3}_', p['slug'])]
other = [p for p in idx if p not in hyphen and p not in underscore]
print('hyphen (pageNN-):', len(hyphen))
print('underscore (pageNNN_):', len(underscore))
print('other:', len(other), [p['slug'] for p in other][:10])
print('\nhyphen unique titles:', len({p['title'] for p in hyphen}), 'of', len(hyphen))
print('underscore unique titles:', len({p['title'] for p in underscore}), 'of', len(underscore))
print('other unique titles:', len({p['title'] for p in other}), 'of', len(other))

# duplicate groups by type
for name, group in [('HYPHEN', hyphen), ('UNDERSCORE', underscore)]:
    tc = collections.Counter(p['title'] for p in group)
    dups = {t: n for t, n in tc.items() if n > 1}
    print(f'\n{name}: groups={len(dups)} pages_in_dups={sum(dups.values())} unique={len(tc)}')
    for t, n in sorted(dups.items(), key=lambda x: -x[1])[:10]:
        print(f'  {n:3d}  {t[:100]}')

# index description emptiness
empty_desc = [p for p in idx if not (p.get('description') or '').strip()]
empty_title = [p for p in idx if not (p.get('title') or '').strip()]
print('\nindex empty title:', len(empty_title), 'empty description:', len(empty_desc))
for p in idx[:5]:
    print(p['slug'], '|', len(p.get('title') or ''), '|', len(p.get('description') or ''), '|', p['title'][:60])

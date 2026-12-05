import csv, json, re
rows = list(csv.DictReader(open('_audit_full_1204.csv')))

print('total rows:', len(rows))
nom = [r['page'] for r in rows if r['meta_present'] == 'False']
print('\nno meta description (%d):' % len(nom), nom)
print('\nno H1:', [r['page'] for r in rows if r['h1'] == ''])
print('\nno schema:', [r['page'] for r in rows if r['schema_blocks'] == '0'])
print('\nno canonical:', sum(1 for r in rows if r['canonical'] == 'False'), 'of', len(rows))
print('\nnot in SI:', [r['page'] for r in rows if r['in_search_index'] == 'False'])
print('\nhomepage duplicates:', sum(1 for r in rows if r['homepage_duplicate'] == 'True'))
print('broken jsonld:', sum(1 for r in rows if r['broken_jsonld_url'] == 'True'))
print('\nreal broken (non-dup) pages:')
for r in rows:
    if r['broken_jsonld_url'] == 'True' and r['homepage_duplicate'] != 'True':
        print('  ', r['page'], '|', r['title'][:60])

# how many distinct slugs among duplicates
dups = [r['page'] for r in rows if r['homepage_duplicate'] == 'True']
print('\ndup examples:', dups[:5], '...', dups[-3:])

# SI description coverage
si = json.load(open('search-index.json'))
print('\nSI entries:', len(si['pages']))
print('SI entries missing description:', sum(1 for p in si['pages'] if not p.get('description')))
print('SI sample keys:', list(si['pages'][0].keys()))
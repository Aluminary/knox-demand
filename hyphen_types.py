import csv, json, re

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
by_slug = {r['page'].lstrip('/'): r for r in rows}
idx = {p['slug']: p for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}
slugs = [f'page{i:02d}-' for i in range(1, 22)]
print('slug | type | meta | h1 | badurl | idx_title_match')
for i in range(1, 23):
    # find slug starting with pageNN-
    matches = [s for s in idx if re.match(rf'^page{i:02d}-', s)]
    for s in matches:
        r = by_slug.get(s)
        if not r:
            print(s, 'NOT LIVE')
            continue
        p = idx[s]
        print(f"{s:38s} {r['schema_types']:40s} meta={'Y' if r['meta'] else 'N'} h1={'Y' if r['h1'] else 'N'} badurl={r['schema_bad_url']} title_match={r['title'].strip()==p.get('title','').strip()}")
# any hyphen live not in index
print('\nLive hyphen not in index:')
for r in rows:
    s = r['page'].lstrip('/')
    if re.match(r'^page\d{2}-', s) and s not in idx:
        print(r['page'], r['status'], r['title'][:80], '| indexed=', r['indexed'])

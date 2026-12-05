import csv, json, re

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
by_slug = {r['page'].lstrip('/'): r for r in rows}
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
hyphen = [p for p in idx if re.match(r'^page\d{2}-', p['slug'])]
print('HYPHEN INDEX ENTRIES:', len(hyphen))
for p in sorted(hyphen, key=lambda x: x['slug']):
    r = by_slug.get(p['slug'])
    if not r:
        print(p['slug'], 'NOT LIVE')
        continue
    print(f"{p['slug']:38s} http={r['status']} meta={'Y' if r['meta'] else 'N'} h1={'Y' if r['h1'] else 'N'} schema={r['schema_blocks']} badurl={r['schema_bad_url']} idxdesc={'Y' if (p.get('description') or '').strip() else 'N'}")
    print(f"    TITLE: {r['title'][:110]}")
    print(f"    H1   : {r['h1'][:110]}")
    print(f"    META : {r['meta'][:150]}")
    print(f"    IDX  : {(p.get('description') or '')[:150]}")

print('\nHYPHEN LIVE NOT INDEXED:')
for r in rows:
    s = r['page'].lstrip('/')
    if re.match(r'^page\d{2}-', s) and s not in {p['slug'] for p in hyphen}:
        print(r['page'], r['status'], r['title'][:100], '| indexed=', r['indexed'], '| meta=', bool(r['meta']), '| badurl=', r['schema_bad_url'])

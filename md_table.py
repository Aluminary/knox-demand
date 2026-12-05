import csv, json, re

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
by_slug = {r['page'].lstrip('/'): r for r in rows}
idx = {p['slug']: p for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}

def clean(slug):
    return '/' + slug[:-5] if slug.endswith('.html') else '/' + slug

print('PAGE | HTTP | TITLE | H1 | META | SCHEMA | STATUS')
for i in range(1, 23):
    matches = [s for s in idx if re.match(rf'^page{i:02d}-', s)]
    for s in sorted(matches):
        r = by_slug.get(s)
        if not r:
            continue
        p = idx[s]
        title = r['title']
        if len(title) > 78:
            title = title[:75] + '...'
        title = title.replace('|', '\\|')
        meta = 'MISSING' if not r['meta'] else f"OK {len(r['meta'])}"
        types = r['schema_types'].replace('|', '+')
        url_ok = str(r['schema_bad_url']) in ('0', '')
        schema = f"{types} {'URL ok' if url_ok else 'URL BAD'}"
        status = []
        if not r['meta']:
            status.append('missing meta')
        if not url_ok:
            status.append('bad schema URL')
        if r['page'] == '/page08-electrical.html':
            status.append('SOFT 404 homepage; not indexed')
        if not status:
            status.append('OK')
        if r['title'].strip() != p.get('title', '').strip():
            status.append('index title stale')
        print(f"| {clean(s)} | {r['status']} | {title} | {'Yes' if r['h1'] else 'No'} | {meta} | {schema} | {'; '.join(status)} |")

print('\npage08:')
r = by_slug['page08-electrical.html']
print(f"| /page08-electrical | {r['status']} | {r['title'][:78].replace('|', chr(92)+'|')} | Homepage H1 | OK {len(r['meta'])} (homepage) | {r['schema_types']} URL BAD | SOFT 404 homepage; not indexed |")

print('\nCATEGORY SUMMARY')
cats = [
    ('Real pageNN- indexed', 21),
    ('Real pageNN- soft-404 (page08)', 1),
    ('Filler pageNNN_ indexed', 514),
    ('Filler pageNN_ indexed', 156),
    ('Filler pageNNN_ soft-404', 392),
    ('Filler pageNN_ soft-404', 77),
    ('Utility/debug soft-404', 9),
    ('Search page (no H1)', 1),
    ('Homepage index.html', 1),
]
for k, v in cats:
    print(f'{v:4d}  {k}')
print('TOTAL', sum(v for _, v in cats))

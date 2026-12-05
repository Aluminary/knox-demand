import csv, json

def md_table(pages):
    lines = ['| Page | HTTP | Title | H1 | Meta | Schema | Status |', '|---|---|---|---|---|---|---|']
    for p in pages:
        lines.append('| ' + ' | '.join(str(x) for x in p) + ' |')
    return '\n'.join(lines)

rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
by = {r['slug']: r for r in rows}

missing_meta = [r for r in rows if not r['meta']]
bad_url = [r for r in rows if r['ld_bad_url'] not in ('0', '0.0', '')]
union = {r['slug'] for r in missing_meta} | {r['slug'] for r in bad_url}
print('missing meta:', len(missing_meta), 'bad url:', len(bad_url), 'union:', len(union))

out = []
for slug in sorted(union, key=lambda s: (s == 'index.html', s)):
    r = by[slug]
    meta = 'MISSING' if not r['meta'] else 'ok'
    schema = r['ld_types'] or 'none'
    warns = []
    if not r['meta']: warns.append('missing meta')
    if r['ld_bad_url'] not in ('0', '0.0', ''): warns.append('bad schema URL')
    status = 'WARN ' + ' + '.join(warns)
    out.append([slug, r['status'], r['title'][:90], r['h1'][:90], meta, schema, status])
print(md_table(out))

# production exceptions
print('\n\n=== PRODUCTION EXCEPTIONS ===')
prod = list(csv.DictReader(open('_audit_work/prod_crawl.csv', encoding='utf-8')))
pby = {r['slug']: r for r in prod}
p_missing_meta = [r for r in prod if not r['meta']]
p_multi = [r for r in prod if r['h1_count'] not in ('0', '1')]
p_bad = [r for r in prod if r['ld_bad_url'] not in ('0', '0.0', '')]
p_noncanon = [r for r in prod if not r['canonical'].strip()]
print('prod missing meta:', len(p_missing_meta), 'multi h1:', len(p_multi), 'bad url:', len(p_bad), 'no canonical:', len(p_noncanon))
out2 = []
for r in prod:
    warns = []
    if not r['meta']: warns.append('missing meta')
    if r['h1_count'] not in ('0', '1'): warns.append('multi H1')
    if r['ld_bad_url'] not in ('0', '0.0', ''): warns.append('bad schema URL')
    if not r['canonical'].strip(): warns.append('no canonical')
    if warns:
        out2.append([r['slug'], r['status'], r['title'][:90], r['h1'][:90], 'ok' if r['meta'] else 'MISSING', r['ld_types'] or 'none', 'WARN ' + ' + '.join(warns)])
print(md_table(out2))

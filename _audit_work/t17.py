import csv, json

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
home = 'Knox Demand | Every Homeowner Question, Answered'

def flags(r):
    f = []
    if r['meta_len'] == '0': f.append('NO META')
    if r['h1_count'] == '0': f.append('NO H1')
    if r['ld_bad_url'] not in ('0', ''): f.append('BAD LD URL')
    if r['ld_bad'] not in ('0', ''): f.append('INVALID LD')
    if r['slug'] not in idxslugs: f.append('NOT IN INDEX')
    if r['title'] == home and r['slug'] not in idxslugs: f.append('SOFT 404')
    return ' | '.join(f) if f else 'OK'

exc = [r for r in rows if r['slug'] in idxslugs and flags(r) != 'OK']
print('INDEXED WITH ISSUES:', len(exc))
for r in sorted(exc, key=lambda x: x['slug']):
    print(f"{r['slug']} | {r['status']} | {r['title'][:70]} | {r['h1'][:60]} | meta={r['meta_len']} | {r['ld_types']} | {flags(r)}")

print('\nsearch.html:', [ (r['slug'], r['status'], flags(r)) for r in rows if r['slug']=='search.html'])

print('\nCLEAN SAMPLE:')
for slug in ['index.html','page01-afford.html','page02-preapproval.html','page04-hvac-filter.html','page16-pipe.html','page21-mattress.html']:
    r = next((x for x in rows if x['slug']==slug), None)
    if r: print(f"{slug} | {r['status']} | {r['title'][:70]} | {r['h1'][:60]} | meta={r['meta_len']} | {r['ld_types']} | {flags(r)}")

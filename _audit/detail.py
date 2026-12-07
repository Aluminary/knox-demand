import json, re, collections
res = json.load(open('_audit/audit_results.json'))
ok = {r['slug']: r for r in res if r.get('status') == 200}
print('crawled:', len(ok))
print('sample titles:')
for s in ['index.html','page01-afford.html','page03-leaky-faucet.html','page04-hvac-filter.html','page100_appliances-appliance-repairs-near-me.html','page99_repair-service-repair-services.html']:
    r = ok.get(s)
    if r: print(' ', s, '|', r['title'][:70], '|', r['h1'][:60], '|', len(r['desc']))
print()
print('schema type combos top:', collections.Counter(tuple(r['schema_types']) for r in ok.values()).most_common(8))
print()
print('FAQPage slugs:', [s for s,r in ok.items() if 'FAQPage' in r['schema_types']][:25])
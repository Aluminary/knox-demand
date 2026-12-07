import json, collections

res = json.load(open('_audit/seo_audit_current.json'))
ok = [r for r in res if r.get('status') == 200]
def L(s): return len(s or '')

print('pages:', len(ok))
print('title len min/med/max:', min(L(r['title']) for r in ok), sorted(L(r['title']) for r in ok)[len(ok)//2], max(L(r['title']) for r in ok))
print('title <50:', sum(1 for r in ok if L(r['title']) < 50), '50-60:', sum(1 for r in ok if 50 <= L(r['title']) <= 60), '>60:', sum(1 for r in ok if L(r['title']) > 60))
print('desc missing:', sum(1 for r in ok if not r['desc']), 'desc <150:', sum(1 for r in ok if L(r['desc']) < 150), 'desc 150-160:', sum(1 for r in ok if 150 <= L(r['desc']) <= 160))
print('h1 missing:', sum(1 for r in ok if not r['h1']), 'schema missing:', sum(1 for r in ok if not r['schema_types']), 'invalid:', sum(1 for r in ok if r.get('invalid')))
print('breadcrumb:', sum(1 for r in ok if 'BreadcrumbList' in r['schema_types']))
print('malformed schema:', sum(1 for r in ok if r.get('malformed_schema')))
print('empty FAQ:', [r['slug'] for r in ok if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0])
print('schema types:', collections.Counter(t for r in ok for t in r['schema_types']))
print('title==h1:', sum(1 for r in ok if r['title'] == r['h1']))
print('dup groups:', sum(1 for c in collections.Counter(r['title'] for r in ok).values() if c > 1))
print('\nrows:')
for r in sorted(ok, key=lambda x: x['slug']):
    print(f"| {r['slug']} | {r['status']} | {r['title']} | {r['h1']} | {'Y (' + str(len(r['desc'])) + ')' if r['desc'] else 'MISSING'} | {'+'.join(r['schema_types'])} |")
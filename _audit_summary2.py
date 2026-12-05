import json, re, collections

R = json.load(open('_audit_live_692.json'))
print('results', len(R))
print('fallback candidates:')
for r in R:
    if r.get('title') == 'Knox Demand | Every Homeowner Question, Answered' and r['slug'] != 'index.html':
        print(' ', r['slug'], r.get('status'), r.get('size'), r.get('final'))
print('missing meta:', sum(1 for r in R if not r.get('meta')))
print('missing h1:', sum(1 for r in R if not r.get('h1')))
print('multiple h1:', sum(1 for r in R if r.get('h1_count', 0) != 1))
print('ld blocks dist:', collections.Counter(r.get('ld_blocks') for r in R))
print('ld valid dist:', collections.Counter(r.get('ld_valid') for r in R))
print('ld invalid total:', sum(r.get('ld_invalid', 0) for r in R))
print('schema types:')
c = collections.Counter()
for r in R:
    for t in r.get('ld_types', []):
        c[t] += 1
for k, v in c.most_common(30):
    print(f'{v:4d} {k}')
print('title lengths: min/max', min(len(r['title']) for r in R), max(len(r['title']) for r in R))
print('meta lengths: min/max', min((len(r['meta']) for r in R if r['meta']), default=0), max((len(r['meta']) for r in R if r['meta']), default=0))
print('meta <50:', sum(1 for r in R if 0 < len(r['meta']) < 50))
print('meta >160:', sum(1 for r in R if len(r['meta']) > 160))
print('title <50:', sum(1 for r in R if len(r['title']) < 50))
print('title >60:', sum(1 for r in R if len(r['title']) > 60))
print('title mismatch si:', sum(1 for r in R if r['title'] != r.get('si_title')))
print('meta mismatch si:', sum(1 for r in R if r.get('meta') != r.get('si_desc')))
print('missing ld types org:', sum(1 for r in R if 'Organization' not in r.get('ld_types', [])))
print('missing breadcrumb:', sum(1 for r in R if 'BreadcrumbList' not in r.get('ld_types', [])))
print('missing faq:', sum(1 for r in R if 'FAQPage' not in r.get('ld_types', [])))
print('pages with all three:', sum(1 for r in R if {'Organization','BreadcrumbList','FAQPage'} <= set(r.get('ld_types', []))))
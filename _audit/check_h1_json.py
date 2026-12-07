import json
res = json.load(open('_audit/seo_audit_full.json'))
for s in ['page01-afford.html', 'page04-hvac-filter.html', 'index.html']:
    r = next(x for x in res if x['slug'] == s)
    print(s, 'H1=', repr(r['h1']), 'TITLE=', repr(r['title']))
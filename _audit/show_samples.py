import json, re, urllib.request, collections, sys

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
res = json.load(open('_audit/audit_results.json'))

def show(slug):
    r = next((x for x in res if x['slug'] == slug), None)
    if not r:
        print(slug, 'NOT IN RESULTS'); return
    print('---', slug, r.get('status'))
    print('title:', r.get('title'))
    print('desc:', r.get('desc'))
    print('h1:', r.get('h1'))
    print('schema:', r.get('schema_types'), 'blocks:', r.get('schema_blocks'))
    print('og:', list(r.get('og', {}).keys())[:8])

for s in ['page01-afford.html', 'page99_repair-service-repair-services.html', 'index.html', 'page02-preapproval.html']:
    show(s)

# description lengths for missing ones
print('\nmissing desc slugs:', [r['slug'] for r in res if r.get('status')==200 and not r.get('desc')])
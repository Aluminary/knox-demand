import json

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())
print('canonical present:', sum(1 for r in rows if r.get('canonical')))
print('og_url present:', sum(1 for r in rows if r.get('og_url')))
print('noindex header:', sum(1 for r in rows if r.get('noindex_header')))
print('meta OK:', sum(1 for r in rows if r.get('meta_status') == 'OK'))
print('meta malformed:', sum(1 for r in rows if r.get('meta_status') == 'MALFORMED_TAG'))
print('meta short:', sum(1 for r in rows if r.get('meta_short')))
print('h1 0:', sum(1 for r in rows if r.get('h1_count') == 0))
print('schema count 0:', sum(1 for r in rows if r.get('schema_count', 0) == 0))
print('bad host:', sum(1 for r in rows if r.get('bad_jsonld_host')))
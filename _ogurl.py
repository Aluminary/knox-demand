import json

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
for p, r in D.items():
    if r.get('og_url'):
        print(p, '->', r['og_url'], '| canonical:', r.get('canonical'))
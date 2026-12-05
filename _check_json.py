import json
d = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
print('count', len(d))
for p in ['page01-afford.html', 'page23_hvac-furnace-repair.html']:
    print('====', p)
    print(json.dumps(d.get(p), indent=1)[:1200])
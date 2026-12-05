import json, re, collections
rows = json.load(open('_audit_2026-12-04_1445.json', encoding='utf-8'))
print('pages:', len(rows))
multi_desc = []
multi_title = []
robots_meta = []
for p, r in rows.items():
    h = r.get('_body') or ''
# JSON doesn't store body; re-fetch not needed. Use CSV + reparse? We didn't save body.
# Instead, re-fetch a sample? Use the CSV only for counts; do a quick header/meta check via HTTP for all is redundant.
print('keys sample:', list(rows['page03-leaky-faucet.html'])[:20])
print('meta status:', collections.Counter(r['meta_status'] for r in rows.values()))
print('schema types:', collections.Counter(tuple(r['schema_types']) for r in rows.values()))
print('schema count:', collections.Counter(r['schema_count'] for r in rows.values()))
print('h1 count:', collections.Counter(r['h1_count'] for r in rows.values()))
print('xrobots:', collections.Counter(r['x_robots'] for r in rows.values()))
print('canonical empty:', sum(1 for r in rows.values() if not r['canonical']))
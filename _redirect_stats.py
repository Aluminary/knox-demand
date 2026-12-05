import json
from collections import Counter

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())
redirs = Counter()
for r in rows:
    h = r.get('redirects') or []
    redirs[h[0][0] if h else None] += 1
print('first redirect code counts:', redirs)
print('pages with redirects:', sum(1 for r in rows if r.get('redirects')))
print('final 200:', sum(1 for r in rows if r.get('http') == 200))
print('final urls with .html:', sum(1 for r in rows if (r.get('final_url') or '').endswith('.html')))
print('sample final:', [(r['page'], r.get('final_url')) for r in rows[:5]])
print('no final:', [r['page'] for r in rows if not r.get('final_url')][:10])
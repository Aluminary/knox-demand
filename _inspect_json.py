import json, collections
rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
print('n', len(rows))
print('http', collections.Counter(r.get('http') for r in rows))
print('errors', collections.Counter(r.get('error') for r in rows).most_common(5))
for r in rows[:3]:
    print({k: r.get(k) for k in ('path', 'http', 'error', 'size', 'x_robots', 'title')})

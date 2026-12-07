import json, collections
rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
si_slugs = {p['slug'] for p in si}
indexed = [r for r in rows if r['slug'] in si_slugs]
print('indexed rows', len(indexed))
groups = collections.defaultdict(list)
for r in indexed:
    groups[r['title']].append(r['path'])
dups = {k: v for k, v in groups.items() if len(v) > 1}
print('dup groups', len(dups), 'pages in dups', sum(len(v) for v in dups.values()))
print('unique title pages', len(indexed) - sum(len(v) for v in dups.values()))
print('total groups', len(groups))
print('largest', sorted(((len(v), k) for k, v in dups.items()), reverse=True)[:5])

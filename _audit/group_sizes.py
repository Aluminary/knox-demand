import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
titles = collections.Counter(r['title'] for r in ok)
dups = {t for t, c in titles.items() if c > 1}
sizes = sorted([c for t, c in titles.items() if c > 1], reverse=True)
print('groups:', len(sizes), 'pages:', sum(sizes))
print('size distribution:', collections.Counter(sizes))
print('top 10:', sizes[:10])
print('sum top10:', sum(sizes[:10]), 'remaining:', sum(sizes[10:]), 'groups remaining:', len(sizes) - 10)
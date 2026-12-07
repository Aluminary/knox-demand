import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
graph = json.load(open('_audit/link_graph.json'))
index_slugs = {p['slug'] for p in json.load(open('search-index.json'))['pages']}

linked_any = set().union(*[set(v) for v in graph.values()]) if graph else set()
linked = sorted(index_slugs & linked_any)
print('linked pages:', len(linked))
print(linked)
print('orphans:', len(index_slugs - linked_any))

ok = [r for r in res if r.get('status') == 200]
print('\nmissing meta:')
for r in ok:
    if not r['desc']:
        print(f"  {r['slug']} | {r['title'][:70]} | {r['h1'][:60]} | schema={r['schema_types']}")

print('\norphan sample (first 10):', sorted(index_slugs - linked_any)[:10])

# duplicate H1s
h1c = collections.Counter(r['h1'] for r in ok)
print('\nduplicate H1 groups:', sum(1 for c in h1c.values() if c > 1), 'pages:', sum(c for c in h1c.values() if c > 1))
print('top H1:', h1c.most_common(5))

# title/h1 match
same = sum(1 for r in ok if r['title'] == r['h1'])
print('title == h1:', same, '/', len(ok))

# status of index and a few
print('\nindex row:', [r for r in res if r['slug'] == 'index.html'][0]['status'])
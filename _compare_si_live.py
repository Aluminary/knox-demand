import json, requests

def get_json(url):
    r = requests.get(url, headers={'User-Agent':'Mozilla/5.0'}, timeout=30)
    print(url, r.status_code, len(r.content))
    return r.json()

local = json.load(open('search-index.json', encoding='utf-8'))['pages']
live = get_json('https://5cd66aa1.knox-demand.pages.dev/search-index.json')['pages']
print('local', len(local), 'live', len(local) if False else len(live))
ls = {p['slug'] for p in local}
vs = {p['slug'] for p in live}
print('local unique', len(ls), 'live unique', len(vs))
print('local-only', sorted(ls - vs)[:30], len(ls - vs))
print('live-only', sorted(vs - ls)[:30], len(vs - ls))
print('local nonempty desc', sum(1 for p in local if p.get('description')))
print('live nonempty desc', sum(1 for p in live if p.get('description')))
# compare descriptions by slug
ld = {p['slug']: p for p in live}
diff = []
for p in local:
    q = ld.get(p['slug'])
    if not q:
        continue
    if (p.get('description') or '') != (q.get('description') or ''):
        diff.append((p['slug'], p.get('description'), q.get('description')))
print('description diffs', len(diff))
for x in diff[:10]:
    print(' ', x[0], '| local:', (x[1] or '')[:80], '| live:', (x[2] or '')[:80])
import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
titles = collections.Counter(r['title'] for r in ok)
dups = {t for t, c in titles.items() if c > 1}
dup_pages = {r['slug'] for r in ok if r['title'] in dups}
thin = {r['slug'] for r in ok if r['nbytes'] < 4000}
print('dup pages:', len(dup_pages), 'thin:', len(thin), 'overlap:', len(dup_pages & thin))
print('thin not dup:', len(thin - dup_pages), 'dup not thin:', len(dup_pages - thin))
print('examples thin not dup:', sorted(thin - dup_pages)[:10])
print('examples dup not thin:', sorted(dup_pages - thin)[:10])
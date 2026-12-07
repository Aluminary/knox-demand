import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
titles = collections.Counter(r['title'] for r in ok)
dups = {t for t, c in titles.items() if c > 1}
uniq = [r for r in ok if r['title'] not in dups]
print('unique-title pages:', len(uniq))
for r in uniq:
    print(f"  {r['slug']} | {r['title'][:80]} | {r['nbytes']}B | {r['schema_types']}")
import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
t = 'Home Hvac Repair — Knox Demand Guide'
slugs = [r['slug'] for r in ok if r['title'] == t]
print('count:', len(slugs))
print(slugs[:20])
print('...')
print(slugs[-5:])

# bytes distribution
bs = sorted(r['nbytes'] for r in ok)
print('\nbytes p10/p50/p90:', bs[len(bs)//10], bs[len(bs)//2], bs[len(bs)*9//10])
print('pages < 4000 bytes:', sum(1 for b in bs if b < 4000), '/', len(bs))

# title prefix distribution
pref = collections.Counter(r['title'].split('—')[0].strip()[:40] for r in ok)
print('\ntop title prefixes:', pref.most_common(10))
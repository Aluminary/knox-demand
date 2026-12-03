import json, re
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
# meta description length
lens = sorted([(len(r['meta_desc']), r['slug']) for r in with200 if r.get('meta_desc')])
print("meta desc length distribution:")
print("  <120:", sum(1 for l,s in lens if l<120))
print("  120-149:", sum(1 for l,s in lens if 120<=l<150))
print("  150-160:", sum(1 for l,s in lens if 150<=l<=160))
print("  >160:", sum(1 for l,s in lens if l>160))
print("  missing or empty:", sum(1 for r in with200 if not r.get('meta_desc')))
# title length
tlen = sorted([(len(r['title']), r['slug']) for r in with200])
print("title length distribution:")
print("  <40:", sum(1 for l,s in tlen if l<40))
print("  40-49:", sum(1 for l,s in tlen if 40<=l<50))
print("  50-60:", sum(1 for l,s in tlen if 50<=l<=60))
print("  >60:", sum(1 for l,s in tlen if l>60))
# duplicate meta descriptions
descs = [r['meta_desc'].lower() for r in with200 if r.get('meta_desc')]
dups = {d for d in descs if descs.count(d)>1}
print("duplicate meta descriptions (lowercased):", len(dups))
for d in sorted(dups)[:20]:
    print("   ", d[:100])

import json
res = json.load(open('.audit_scratch/results.json'))
missing = [r for r in res if not r.get('meta_desc')]
print("pages missing meta description:")
for r in missing:
    print(r['slug'], '|', r.get('title'))
    print()

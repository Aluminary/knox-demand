import json
res = json.load(open('.audit_scratch/results.json'))
faqs = [r for r in res if r['schema'] and r['schema'].get('@type')=='FAQPage']
print("FAQ pages:", len(faqs))
# check mainEntity structure
has_q = sum(1 for r in faqs if r['schema'].get('mainEntity') and isinstance(r['schema']['mainEntity'], list))
print("with mainEntity list (questions):", has_q)
for r in faqs[:2]:
    print(json.dumps(r['schema'], indent=1)[:800])
    print('---')

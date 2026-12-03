import json
res = json.load(open('.audit_scratch/results.json'))
idx = [r for r in res if r['slug']=='index.html'][0]
s = idx['schema']
print("HOME schema raw:")
print(json.dumps(s, indent=1))
# count broken double-domain
broken = 0
for r in res:
    if r['status']!=200: continue
    sch = r.get('schema') or {}
    raw = json.dumps(sch)
    if 'https://https://' in raw:
        broken += 1
print()
print("pages with malformed 'https://https://' in schema:", broken)
# FAQ sample
faqs = [r for r in res if r['schema'] and r['schema'].get('@type')=='FAQPage'][:1]
print()
print("FAQ SAMPLE:")
print(json.dumps(faqs[0]['schema'], indent=1)[:1500])

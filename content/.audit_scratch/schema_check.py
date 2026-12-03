import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
# distinct schema types
types = {}
for r in with200:
    s = r.get('schema') or {}
    t = s.get('@type')
    types[t] = types.get(t,0)+1
print("schema @type distribution:", types)
# check required fields
def has_fields(s, fields):
    return all(s.get(f) for f in fields)
counts = {'headline':0,'description':0,'author':0,'mainEntityOfPage':0,'datePublished':0}
for r in with200:
    s = r.get('schema') or {}
    if s.get('@type')==['Article',None] or 'Article' in str(s.get('@type')):
        if s.get('headline'): counts['headline']+=1
        if s.get('description'): counts['description']+=1
        if s.get('author'): counts['author']+=1
        if s.get('mainEntityOfPage'): counts['mainEntityOfPage']+=1
        if s.get('datePublished'): counts['datePublished']+=1
print("article schema field counts:", counts)
# sample one schema
print()
print("SAMPLE schema (afford):")
print(json.dumps(with200[0].get('schema'), indent=1)[:1500])
# sample a category page schema
cat = [r for r in with200 if 'Home Diy' in (r.get('title') or '')][:1]
print()
print("SAMPLE category schema:")
print(json.dumps(cat[0].get('schema'), indent=1)[:1200])

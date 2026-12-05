import re, json
s = open('_p01_live.html', encoding='utf-8', errors='replace').read()
for line in s.splitlines()[:20]:
    if 'description' in line or '<title' in line or 'canonical' in line:
        print(repr(line[:300]))
print('---')
print('count <meta name="description">:', len(re.findall(r'<meta[^>]+name=["\']description', s)))
print('count name=description:', len(re.findall(r'name=["\']description["\']', s)))
d = json.load(open('_audit_live_final.json'))
for p in ['page20-toddler-bed.html', 'search.html']:
    r = [x for x in d if x['path'] == p][0]
    print(p, '::', r['title_len'], r['title'], 'meta', r['meta_len'], 'h1', r['h1_count'], r['schema_types'], 'h1text', r['h1'])
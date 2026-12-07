import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
titles = collections.Counter(r['title'] for r in ok)
dups = {t for t, c in titles.items() if c > 1}
uniq = [r for r in ok if r['title'] not in dups]
tpl = [r for r in ok if r['title'] in dups]

def meta_cell(r):
    if not r['desc']:
        return 'MISSING'
    return f"Y ({len(r['desc'])})"

def schema_cell(r):
    types = r['schema_types']
    if 'BreadcrumbList' in types:
        s = '+Breadcrumb'
    else:
        s = '+'.join(types)
    if r.get('malformed_schema'):
        s += ' [BAD URL]'
    if 'FAQPage' in types and r.get('faq_questions', 0) == 0:
        s += ' [EMPTY]'
    return s

def status_cell(r):
    issues = []
    if not r['desc']:
        issues.append('no meta')
    if r.get('malformed_schema'):
        issues.append('bad schema URL')
    if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0:
        issues.append('empty FAQ')
    if r.get('invalid'):
        issues.append('invalid JSON-LD')
    if not issues:
        return 'OK'
    return '; '.join(issues)

print('UNIQUE PAGES:', len(uniq))
print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in sorted(uniq, key=lambda x: x['slug']):
    print(f"| {r['slug']} | {r['status']} | {r['title']} | {r['h1']} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |")

print('\nTEMPLATE PAGES:', len(tpl))
print('| Page (count) | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
groups = collections.defaultdict(list)
for r in tpl:
    groups[r['title']].append(r)
for t, rs in sorted(groups.items(), key=lambda kv: -len(kv[1]))[:12]:
    print(f"| {len(rs)} pages | 200 | {t} | {rs[0]['h1'][:60]} | missing {sum(1 for x in rs if not x['desc'])}/{len(rs)} | {'+'.join(rs[0]['schema_types'])} | duplicate title/H1 |")

print('\nTop 12 template groups by count (title, count):')
for t, c in titles.most_common(12):
    if c > 1:
        print(c, '|', t)
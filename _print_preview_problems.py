import csv, re

def md_escape(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def clean_status(s, preview=True):
    if not s:
        return 'OK'
    s = re.sub(r'; noindex \(header/meta\)|noindex \(header/meta\)', '', s)
    s = s.strip('; ')
    return s or 'OK'

rows = list(csv.DictReader(open('_audit_5cd66aa1_fresh_202612052345.csv', encoding='utf-8-sig')))
probs = [r for r in rows if clean_status(r['status']) != 'OK']
print('PREVIEW PROBLEM ROWS:', len(probs))
print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in sorted(probs, key=lambda x: x['path']):
    title = md_escape(r['title']) or '—'
    h1 = md_escape(r['h1']) or '—'
    meta = 'missing' if not r['meta'] else f"{r['meta_len']} chars"
    schema = re.sub(r'^(\d+)/\d+ valid', r'OK \1', r['schema'])
    status = clean_status(r['status'])
    print(f"| `{r['path']}` | {r['http']} | {title} | {h1} | {meta} | {schema} | {status} |")
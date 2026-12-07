import csv, re

def md_escape(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def preview_table():
    rows = list(csv.DictReader(open('_audit_5cd66aa1_fresh_202612052345.csv', encoding='utf-8-sig')))
    probs = [r for r in rows if r['status'] and 'noindex (header/meta)' not in r['status'] and r['status'] != 'OK']
    print('PREVIEW PROBLEM ROWS:', len(probs))
    print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
    print('|---|---|---|---|---|---|---|')
    for r in sorted(probs, key=lambda x: x['path']):
        title = md_escape(r['title']) or '—'
        h1 = md_escape(r['h1']) or '—'
        meta = 'missing' if not r['meta'] else f"{r['meta_len']} chars"
        schema = re.sub(r'^(\d+)/\d+ valid', r'OK \1', r['schema'])
        status = re.sub(r'; noindex \(header/meta\)|noindex \(header/meta\)', '', r['status']).strip('; ')
        print(f"| `{r['path']}` | {r['http']} | {title} | {h1} | {meta} | {schema} | {status} |")

def apex_summary():
    rows = list(csv.DictReader(open('_audit_apex_fresh_202612052345.csv', encoding='utf-8-sig')))
    print('\nAPEX: rows', len(rows), 'http200', sum(1 for r in rows if r['http'] == '200'))
    print('non-OK', sum(1 for r in rows if r['status'] != 'OK'))
    for label, cond in [
        ('no meta', lambda r: 'no meta' in r['status']),
        ('title>60', lambda r: '>60' in r['status']),
        ('multi H1', lambda r: 'H1s' in r['status']),
        ('no schema', lambda r: 'no valid JSON-LD' in r['status']),
        ('soft404', lambda r: 'soft 404' in r['status']),
        ('canonical missing', lambda r: not r['canonical']),
        ('not in SI', lambda r: r['in_si'] == 'False'),
    ]:
        ps = [r['path'] for r in rows if cond(r)]
        print(f'{label}: {len(ps)}', ps[:12], '...' if len(ps) > 12 else '')
    print('canonical 3cae537a:', sum(1 for r in rows if '3cae537a' in r['canonical']))
    print('canonical apex:', sum(1 for r in rows if 'knox-demand.pages.dev' in r['canonical'] and '3cae537a' not in r['canonical'] and r['canonical']))

preview_table()
apex_summary()
import csv, sys

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
patterns = sys.argv[1:] or ['page0[1-9]', 'page1[0-7]', 'page100_']
for r in rows:
    p = r['page']
    if any(pat in p for pat in patterns):
        print(p)
        print('  http:', r['status'], '| final:', r['final'])
        print('  title:', r['title'][:120])
        print('  meta :', r['meta'][:160], '| len', len(r['meta']))
        print('  h1   :', r['h1'][:120], '| count', r['h1_count'])
        print('  schema:', r['schema_blocks'], r['schema_types'][:120])
        print('  indexed:', r['indexed'])

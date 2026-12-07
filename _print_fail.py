import csv
rows = list(csv.DictReader(open('audit_report_5cd66aa1.csv', newline='', encoding='utf-8-sig')))
print('FAIL rows:')
for r in rows:
    if r['Status'] == 'FAIL':
        print('PAGE:', r['Page'])
        print('  HTTP:', r['HTTP'])
        print('  TITLE:', r['Title'], f"({len(r['Title'])})")
        print('  H1:', r['H1'])
        print('  META:', r['Meta'])
        print('  SCHEMA:', r['Schema'])
        print('  STATUS:', r['Status'])
        print('  FLAGS:', r['Flags'])
print('\nOK rows:')
for r in rows:
    if r['Status'] == 'OK':
        print(r['Page'], '|', r['Title'], '|', r['H1'], '|', r['Meta'], '|', r['Schema'], '|', r['Flags'])

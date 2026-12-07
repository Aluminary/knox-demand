import csv
rows = list(csv.DictReader(open('audit_report_5cd66aa1.csv', newline='', encoding='utf-8-sig')))
print('rows:', len(rows))
for r in rows:
    if r['Status'] == 'OK':
        print('OK ROW:', r)
print('canonical present:', sum(1 for r in rows if 'no-canonical' not in r['Flags']))
print('status counts:')
import collections
print(collections.Counter(r['Status'] for r in rows))
print('\ntop flags:')
print(collections.Counter(f.strip() for r in rows for f in r['Flags'].split(';') if f.strip()).most_common(20))

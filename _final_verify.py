import csv, os, json, urllib.request

p = 'audit_report_5cd66aa1.csv'
rows = list(csv.DictReader(open(p, newline='', encoding='utf-8-sig')))
print('csv:', p, 'rows:', len(rows))
print('header:', list(rows[0].keys()))
print('FAIL:', sum(1 for r in rows if r['Status'] == 'FAIL'))
print('WARN:', sum(1 for r in rows if r['Status'] == 'WARN'))
print('OK:', sum(1 for r in rows if r['Status'] == 'OK'))
print('NO SI:', sum(1 for r in rows if r['SearchIndex'] == 'NO'))
print('FAIL pages:', [r['Page'] for r in rows if r['Status'] == 'FAIL'])
print('OK pages:', [r['Page'] for r in rows if r['Status'] == 'OK'])
print('md exists:', os.path.exists('SEO_AUDIT_5cd66aa1_2026-12-06.md'), os.path.getsize('SEO_AUDIT_5cd66aa1_2026-12-06.md'))

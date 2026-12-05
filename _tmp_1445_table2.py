import csv, re
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
flagged = [r for r in rows if r['Status'] != 'PASS']

def esc(s):
    return re.sub(r'\s+', ' ', s or '').replace('|', '\\|').strip()

def trunc(s, n):
    s = esc(s)
    return s if len(s) <= n else s[:n-1] + '…'

print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in flagged:
    print('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['Page'], r['HTTP'], trunc(r['Title'], 70), trunc(r['H1'], 60),
        r['Meta'], r['Schema'], r['Status'].replace('ISSUES: ', '')))
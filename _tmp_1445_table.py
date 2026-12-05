import csv, re
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
flagged = [r for r in rows if r['Status'] != 'PASS']
print('flagged:', len(flagged))

def trunc(s, n):
    s = re.sub(r'\s+', ' ', s or '').strip()
    return s if len(s) <= n else s[:n-1] + '…'

print('\n| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in flagged:
    print('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['Page'], r['HTTP'], trunc(r['Title'], 70), trunc(r['H1'], 60),
        r['Meta'], r['Schema'], r['Status'].replace('ISSUES: ', '')))
print('\nCounts:')
print('total', len(rows), 'pass', sum(1 for r in rows if r['Status'] == 'PASS'), 'flagged', len(flagged))
print('meta malformed', sum(1 for r in rows if 'BAD_META_TAG' in r['Issues']))
print('bad host', sum(1 for r in rows if 'BAD_JSONLD_URL' in r['Issues']))
print('no h1', sum(1 for r in rows if 'NO_H1' in r['Issues']))
print('soft404', sum(1 for r in rows if 'SOFT_404' in r['Issues']))
print('http non200', sum(1 for r in rows if r['HTTP'] != '200'))
import csv

rows = list(csv.reader(open('audit_output.csv', encoding='utf-8')))
for r in rows[:5]:
    print('SLUG:', r[0])
    print('  http:', r[1])
    print('  title:', r[2][:80])
    print('  h1:', r[3][:60])
    print('  meta:', r[4][:60])
    print('  schema(LEN):', len(r[5]))
    print('  schema(PREFIX):', r[5][:120])
    print()

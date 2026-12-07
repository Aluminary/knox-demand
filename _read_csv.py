import csv, json, sys
p = sys.argv[1]
with open(p, newline='', encoding='utf-8-sig') as f:
    r = csv.DictReader(f)
    print('fields:', r.fieldnames)
    rows = list(r)
print('rows:', len(rows))
print(json.dumps(rows[:3], indent=1)[:1500])

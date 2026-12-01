import csv
rows = list(csv.reader(open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8')))
print('header:', rows[0])
for r in rows[1:6]:
    print(r[0], '|', r[1], '|', r[2][:45], '|', r[3][:30], '|', r[4][:40])

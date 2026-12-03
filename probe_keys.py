import csv
rows = list(csv.DictReader(open('final_report.tsv')))
print('first row keys:', list(rows[0].keys()))
print('first row:', rows[0])

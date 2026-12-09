import subprocess, csv
d = subprocess.run(['git','diff-tree','--diff-filter=D','--name-only','-r','e7019465'],capture_output=True,text=True).stdout.split()
csvs = {r['retired'] for r in csv.DictReader(open('tools/near_duplicate_merges.csv',encoding='utf-8-sig'))}
extra = [x for x in d if x not in csvs]
missing = [x for x in csvs if x not in d]
print("deleted:", len(d), "csv rows:", len(csvs))
print("not in csv:", extra)
print("csv not deleted:", missing)
import os, csv
print("cwd:", os.getcwd())
print("root exists:", os.path.isdir('/c/Users/Nathans first comput/knox/tools'))
print("list:", [f for f in os.listdir('/c/Users/Nathans first comput/knox/tools') if 'merge' in f])
p = '/c/Users/Nathans first comput/knox/tools/near_duplicate_merges.csv'
print("exists:", os.path.exists(p))
try:
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    print("rows:", len(rows))
except Exception as e:
    print("ERR", e)
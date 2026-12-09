import csv, os, re
os.chdir('content')
rows = list(csv.DictReader(open('../tools/near_duplicate_merges.csv', encoding='utf-8-sig')))
def bw(f):
    t = open(f, encoding='utf-8', errors='ignore').read()
    b = t.split('<body>', 1)[1].split('</body>', 1)[0] if '<body>' in t else ''
    b = re.sub(r'<script.*?</script>', ' ', b, flags=re.S | re.I)
    b = re.sub(r'<style.*?</style>', ' ', b, flags=re.S | re.I)
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r'<[^>]+>', ' ', b)))
thin = [(bw(r['canonical']), r['canonical']) for r in rows if bw(r['canonical']) < 550]
print("canonicals under 550:", len(thin))
for w, f in sorted(thin):
    print(f"  {w:4d} {f}")
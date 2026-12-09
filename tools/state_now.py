import os, re, glob, json

def wc(p):
    t = open(p, encoding='utf-8', errors='ignore').read()
    t = re.sub(r'<script.*?</script>', '', t, flags=re.S | re.I)
    t = re.sub(r'<style.*?</style>', '', t, flags=re.S | re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z0-9']+", t))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
files = [f for f in glob.glob('content/*.html') if re.match(r'page\d+', os.path.basename(f))]
rows = sorted((wc(f), f) for f in files)
thin = [r for r in rows if r[0] < 550]
print("total page files:", len(rows))
print("under 550:", len(thin))
print("550-899:", len([r for r in rows if 550 <= r[0] < 900]))
print("900+:", len([r for r in rows if r[0] >= 900]))
json.dump([{'words': r[0], 'file': os.path.basename(r[1])} for r in thin],
          open('tools/thin55.json', 'w'), indent=0)
for w, f in thin[:70]:
    print(w, os.path.basename(f))
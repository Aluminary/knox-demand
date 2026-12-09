import os, re, glob

root = '/c/Users/Nathans first comput/knox/content'
files = sorted(glob.glob(root + '/*.html'))
rows = []
for p in files:
    try:
        s = open(p, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', t)
    w = len(re.findall(r"[A-Za-z']+", txt))
    rows.append((w, os.path.basename(p)))
rows.sort()
print("TOTAL FILES:", len(rows))
for thresh in (300, 400, 500, 550, 600, 700, 800, 1000):
    print("under", thresh, ":", sum(1 for w, _ in rows if w < thresh))
print("--- bottom 40 ---")
for w, n in rows[:40]:
    print(w, n)

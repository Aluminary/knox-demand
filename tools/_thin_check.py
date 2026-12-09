import os, re, glob

root = '/c/Users/Nathans first comput/knox/content'
thin = []
for p in sorted(glob.glob(root + '/*.html')):
    try:
        s = open(p, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', t)
    w = len(re.findall(r"[A-Za-z']+", txt))
    if w < 550:
        thin.append((w, os.path.basename(p)))
thin.sort()
print("THIN COUNT:", len(thin))
for w, n in thin:
    print(w, n)

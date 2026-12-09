import os, re, sys

root = 'content'
rows = []
for dirpath, dirnames, filenames in os.walk(root):
    for fn in sorted(filenames):
        if not fn.endswith('.html'):
            continue
        p = os.path.join(dirpath, fn)
        try:
            s = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
        txt = re.sub(r'<[^>]+>', ' ', t)
        w = len(re.findall(r"[A-Za-z']+", txt))
        rows.append((w, p))
rows.sort()
print("TOTAL HTML:", len(rows))
for thresh in (300, 400, 500, 550, 600, 700, 800, 1000):
    print("under", thresh, ":", sum(1 for w, _ in rows if w < thresh))
print("--- bottom 50 ---")
for w, n in rows[:50]:
    print(w, n)

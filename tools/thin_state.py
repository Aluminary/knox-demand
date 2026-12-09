import re, glob, os

rows = []
for f in sorted(glob.glob('content/*.html')):
    s = open(f, encoding='utf-8').read()
    if '<article' not in s and 'class="article"' not in s:
        continue
    m = re.search(r'<article.*?</article>', s, re.S) or re.search(r'<main.*?</main>', s, re.S)
    body = m.group(0) if m else s
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', body, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    w = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-]*", t))
    if w < 550:
        rows.append((w, os.path.basename(f)))
for w, n in sorted(rows):
    print(w, n)
print('count', len(rows))
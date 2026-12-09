import re, glob, os, json

rows = []
for f in sorted(glob.glob('content/page*.html')):
    t = open(f, encoding='utf-8', errors='ignore').read()
    m = re.search(r'<main[^>]*>(.*?)</main>', t, re.S)
    body = m.group(1) if m else t
    body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', body)
    txt = re.sub(r'\s+', ' ', txt).strip()
    words = len(txt.split())
    rows.append((words, os.path.basename(f)))

rows.sort()
print('total', len(rows))
print('under550:', sum(1 for w, _ in rows if w < 550))
for w, f in rows[:40]:
    print(w, f)
import os, re, html, json
files = sorted(f for f in os.listdir('content') if f.endswith('.html'))
thin = []
for f in files:
    p = os.path.join('content', f)
    t = open(p, encoding='utf-8', errors='ignore').read()
    txt = re.sub(r'<script.*?</script>', ' ', t, flags=re.S|re.I)
    txt = re.sub(r'<style.*?</style>', ' ', txt, flags=re.S|re.I)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
    w = len(txt.split())
    if w < 550:
        thin.append((w, f))
print("pages:", len(files))
print("thin <550:", len(thin))
for w, f in sorted(thin):
    print(w, f)
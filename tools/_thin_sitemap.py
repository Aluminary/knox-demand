import os, re, html
s = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
locs = re.findall(r'<loc>([^<]+)</loc>', s)
print('sitemap urls:', len(locs))
thin = []
missing = []
for u in locs:
    path = u.split('/')[-1]
    if not path.endswith('.html'):
        continue
    p = os.path.join('content', path)
    if not os.path.exists(p):
        missing.append(path)
        continue
    t = open(p, encoding='utf-8', errors='ignore').read()
    txt = re.sub(r'<script.*?</script>', ' ', t, flags=re.S|re.I)
    txt = re.sub(r'<style.*?</style>', ' ', txt, flags=re.S|re.I)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
    w = len(txt.split())
    if w < 550:
        thin.append((w, path))
print('missing:', len(missing), missing[:10])
print('thin in sitemap:', len(thin))
for w, f in sorted(thin):
    print(w, f)
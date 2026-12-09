import os, re, html
s = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
live = [u.split('/')[-1] for u in re.findall(r'<loc>([^<]+)</loc>', s) if u.split('/')[-1].startswith('page')]
rows = []
for f in sorted(live):
    p = os.path.join('content', f)
    t = open(p, encoding='utf-8', errors='ignore').read()
    txt = re.sub(r'<script.*?</script>', ' ', t, flags=re.S|re.I)
    txt = re.sub(r'<style.*?</style>', ' ', txt, flags=re.S|re.I)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
    rows.append((len(txt.split()), f))
rows.sort()
print('page pages:', len(rows))
print('lowest 25:')
for w, f in rows[:25]:
    print(w, f)
print('under 700:', len([1 for w, f in rows if w < 700]))
print('under 600:', len([1 for w, f in rows if w < 600]))
print('over 1200:', len([1 for w, f in rows if w > 1200]))
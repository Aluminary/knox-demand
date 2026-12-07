import re, urllib.request, difflib, hashlib

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
slugs = ['page23_hvac-furnace-repair.html', 'page36_hvac-furnace-repair.html', 'page27_hvac-ac-repair.html']

def text(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    # strip scripts/styles/tags
    html = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
    txt = re.sub(r'<[^>]+>', ' ', html)
    txt = re.sub(r'\s+', ' ', txt).strip()
    return txt

texts = {}
for s in slugs:
    t = text(s)
    texts[s] = t
    print(s, 'chars:', len(t), 'words:', len(t.split()))
print('\npair similarity 23 vs 36:', difflib.SequenceMatcher(None, texts[slugs[0]], texts[slugs[1]]).ratio())
print('pair similarity 23 vs 27:', difflib.SequenceMatcher(None, texts[slugs[0]], texts[slugs[2]]).ratio())
print('\n23 snippet:', texts[slugs[0]][:500])
print('\n36 snippet:', texts[slugs[1]][:500])
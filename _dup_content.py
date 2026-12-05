import urllib.request, ssl, re, difflib, json
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
        return r.read().decode('utf-8', 'replace')

def text(t):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    return t

pages = ['page23_hvac-furnace-repair.html', 'page25_hvac-boiler-repair.html', 'page27_hvac-ac-repair.html', 'page29_hvac-hvac-maintenance.html']
texts = {}
for p in pages:
    txt = get(p)
    texts[p] = text(txt)
    print(p, 'chars', len(txt), 'words', len(text(txt).split()))
print('\npairwise similarity:')
for i in range(len(pages)):
    for j in range(i+1, len(pages)):
        a, b = texts[pages[i]], texts[pages[j]]
        print(pages[i], pages[j], round(difflib.SequenceMatcher(None, a, b).ratio(), 3))
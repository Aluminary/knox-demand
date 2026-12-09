import os, re
os.chdir('content')
chrome = {"index.html","browse.html","search.html","glossary.html","about.html","contact.html","terms.html","privacy.html","404.html","business.html","sitemap.xml"}
srcs = set()
for l in open('_redirects', encoding='utf-8', errors='ignore'):
    l = l.strip()
    if l and not l.startswith('#'):
        srcs.add(l.split()[0].lstrip('/'))
def bw(h):
    b = h.split('<body>',1)[1].split('</body>',1)[0] if '<body>' in h else ''
    b = re.sub(r'<script.*?</script>',' ',b,flags=re.S|re.I)
    b = re.sub(r'<style.*?</style>',' ',b,flags=re.S|re.I)
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r'<[^>]+>',' ',b)))
rows=[]
for f in sorted(os.listdir('.')):
    if not f.endswith('.html') or f in chrome or f in srcs: continue
    t=open(f,encoding='utf-8',errors='ignore').read()
    m=re.search(r'<title>(.*?)</title>',t,re.S|re.I)
    title=re.sub(r'\s+',' ',m.group(1)).strip() if m else ''
    rows.append((bw(t),f,title))
rows.sort(reverse=True)
for w,f,t in rows[:45]:
    print(f"{w:4d} {f} | {t[:70]}")
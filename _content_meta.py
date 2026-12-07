import re, os, html, json

def meta(path):
    h = open(path, encoding='utf-8', errors='ignore').read()
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    can = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I)
    return title, desc, len(can)

rows=[]
for f in sorted(os.listdir('content')):
    if not f.endswith('.html'): continue
    t,d,c = meta('content/'+f)
    rows.append((f,len(t),len(d),c,t[:50],d[:40]))
print('content html:', len(rows))
print('title 50-60:', sum(1 for r in rows if 50<=r[1]<=60))
print('title <50:', sum(1 for r in rows if r[1]<50))
print('desc 150-160:', sum(1 for r in rows if 150<=r[2]<=160))
print('desc <150:', sum(1 for r in rows if r[2]<150))
print('with canonical:', sum(1 for r in rows if r[3]>0))
print('--- sample:')
for r in rows[:12]: print(r)

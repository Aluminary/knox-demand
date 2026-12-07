import re, os, html, csv

def parse(h):
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    return title, desc

live = {r['slug']: r for r in csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig'))}
eq = []
for f in sorted(os.listdir('content')):
    if not f.endswith('.html'): continue
    lt, ld = parse(open('content/'+f, encoding='utf-8', errors='ignore').read())
    r = live.get(f)
    if r and lt == r['title'] and ld == r['desc']:
        eq.append(f)
print('exact equal:', eq)
for s in ['page19-bed-bug-bites.html','page20-toddler-bed.html','page15-checklist.html','page21-mattress.html','page01-afford.html']:
    lt, ld = parse(open('content/'+s, encoding='utf-8', errors='ignore').read())
    r = live[s]
    print('\n', s)
    print(' content:', len(lt), len(ld), '|', lt)
    print(' live   :', r['tlen'], r['dlen'], '|', r['title'])
    print(' desc equal:', ld == r['desc'], '| title equal:', lt == r['title'])

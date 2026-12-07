import re, os, html, csv, collections

def parse(h):
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    h1=len(re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I))
    can = bool(re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I))
    return title, desc, h1, can

live = {r['slug']: r for r in csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig'))}
rows = []
for f in sorted(os.listdir('content')):
    if not f.endswith('.html'): continue
    h = open('content/'+f, encoding='utf-8', errors='ignore').read()
    lt, ld, lh1, lcan = parse(h)
    r = live.get(f)
    if not r: continue
    rows.append({
        'slug': f,
        'title_eq': lt == r['title'],
        'desc_eq': ld == r['desc'],
        'h1_eq': str(lh1) == r['h1n'],
        'canon_eq': ('yes' if lcan else 'no') == ('yes' if r['canon'] else 'no'),
        'lt': len(lt), 'ld': len(ld), 'rt': int(r['tlen']), 'rd': int(r['dlen']),
    })

print('compared:', len(rows))
print('title equal:', sum(1 for r in rows if r['title_eq']))
print('desc equal:', sum(1 for r in rows if r['desc_eq']))
print('h1 equal:', sum(1 for r in rows if r['h1_eq']))
print('canonical equal:', sum(1 for r in rows if r['canon_eq']))
print('all four equal:', sum(1 for r in rows if r['title_eq'] and r['desc_eq'] and r['h1_eq'] and r['canon_eq']))
print('\nContent metadata ranges:')
print(' content title 50-60:', sum(1 for r in rows if 50 <= r['lt'] <= 60))
print(' content desc 150-160:', sum(1 for r in rows if 150 <= r['ld'] <= 160))
print(' live title 50-60:', sum(1 for r in rows if 50 <= r['rt'] <= 60))
print(' live desc 150-160:', sum(1 for r in rows if 150 <= r['rd'] <= 160))
print('\nPages where live differs from content (title or desc):')
diff = [r for r in rows if not (r['title_eq'] and r['desc_eq'])]
print('count:', len(diff))
for r in diff[:20]:
    print(r['slug'], f"content {r['lt']}/{r['ld']} live {r['rt']}/{r['rd']}")

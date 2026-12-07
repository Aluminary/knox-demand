import re, os, html, json, urllib.request, urllib.error

BASE='https://5cd66aa1.knox-demand.pages.dev'
UA={'User-Agent':'Mozilla/5.0'}

def parse(h):
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    h1=re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I)
    can = bool(re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I))
    return title, desc, len(h1), can

def get(url):
    req=urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode('utf-8','ignore')
    except Exception as e:
        return 0, str(e)

slugs = ['page01-afford.html','page02-preapproval.html','page102_home-repair-home-repair-checklist.html',
         'page190_maintenance-maintenance-providers.html','page98_fabric-fabric-repair-cost.html',
         'page81_contractor-contractor-checklist.html','about.html','search.html','page100_appliances-appliance-repairs-near-me.html']
for s in slugs:
    local = open('content/'+s, encoding='utf-8', errors='ignore').read()
    lt, ld, lh1, lcan = parse(local)
    st, body = get(BASE+'/'+s)
    if st == 200:
        mt, md, mh1, mcan = parse(body)
    else:
        mt=md=mh1=mcan='',0,0,False
    print(f"{s}\n  local {st if False else ''}: L {len(lt)}/{len(ld)} h1={lh1} can={lcan} | {lt[:40]}")
    print(f"  live {st}: M {len(mt)}/{len(md)} h1={mh1} can={mcan} | {mt[:40]}")

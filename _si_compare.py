import json, urllib.request, csv, collections

UA={'User-Agent':'Mozilla/5.0'}
req=urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev/search-index.json', headers=UA)
pages=json.loads(urllib.request.urlopen(req, timeout=30).read())['pages']
live={r['slug']:r for r in csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig'))}
title_match=0; title_diff=[]; desc_missing=0
for p in pages:
    s=p.get('slug'); r=live.get(s)
    if not r: continue
    if p.get('title','').strip()==r.get('title','').strip(): title_match+=1
    else: title_diff.append((s,p.get('title','')[:50],r.get('title','')[:50]))
    if not p.get('description'): desc_missing+=1
print('index entries:', len(pages))
print('title exact match:', title_match)
print('title differ:', len(title_diff))
for x in title_diff[:10]: print(' ', x)
print('missing description:', desc_missing)
print('with description:', len(pages)-desc_missing)

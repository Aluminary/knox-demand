import json, re, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
res = json.load(open('_audit/seo_audit_full.json'))
missing = [r['slug'] for r in res if r.get('status') == 200 and not r.get('desc')]
print('missing:', len(missing))
for slug in missing:
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    valid = len(re.findall(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'][^"\']+["\']', html, re.I))
    bare = len(re.findall(r'name=["\']description["\']', html, re.I))
    print(f'{slug}: valid={valid} bare={bare} len={len(html)}')
import json, urllib.request, re
ROOT = "https://5cd66aa1.knox-demand.pages.dev"
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
miss = [r for r in with200 if not r.get('meta_desc')]
for r in miss:
    try:
        req = urllib.request.Request(ROOT+"/"+r['slug'][:-5], headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as fh:
            body = fh.read().decode('utf-8','replace')
        og = re.search(r'<meta[^>]*property=["\']og:description["\'][^>]*content=["\']([^"\']*)["\']', body, re.I)
        print(r['slug'], '| og_desc:', og.group(1)[:90] if og else "NONE")
    except Exception as e:
        print(r['slug'], 'ERR', e)

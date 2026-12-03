import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
miss = [r for r in with200 if not r.get('meta_desc')]
print("=== missing meta, do they have og:description? ===")
for r in miss:
    # parse og from body stored? we didn't save body. Re-fetch quickly for these 15
    pass
print("re-fetching 15 missing meta pages for og tags...")
import urllib.request
for r in miss:
    try:
        req = urllib.request.Request(ROOT+"/"+r['slug'][:-5], headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as fh:
            body = fh.read().decode('utf-8','replace')
        og = re.search(r'<meta[^>]*property=["\']og:description["\'][^>]*content=["\']([^"\']*)["\']', body, re.I)
        print(r['slug'], '| og_desc:', og.group(1)[:80] if og else "NONE")
    except Exception as e:
        print(r['slug'], 'ERR', e)

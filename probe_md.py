import json, re, csv

rows = list(csv.DictReader(open('audit_results.csv')))
no_md = [r for r in rows if not r['meta_desc']]

# check the raw html of one "no meta desc" page for the meta tag pattern
import urllib.request, ssl
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE

def fetch(slug):
    url = 'https://5cd66aa1.knox-demand.pages.dev/' + slug[:-5]
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    r = urllib.request.urlopen(req, timeout=20, context=ctx)
    return r.read().decode('utf-8','replace')

for r in no_md[:3]:
    slug = r['slug']
    html = fetch(slug)
    # find all meta tags
    metas = re.findall(r'<meta[^>]*>', html)
    print('===', slug, '===')
    for m in metas:
        print('  META:', m[:150])
    print()

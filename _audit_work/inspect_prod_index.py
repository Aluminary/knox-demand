import csv, re
rows = list(csv.DictReader(open('_audit_work/prod_crawl.csv', encoding='utf-8')))
r = rows[0]
print('slug:', r['slug'])
print('title:', repr(r['title']))
print('meta:', repr(r['meta'][:200]))
print('h1:', repr(r['h1'][:200]))
print('h1_count:', r['h1_count'])
print('canonical:', repr(r['canonical']))
print('ld_types:', r['ld_types'])
print('\nraw /index.html head:')
import urllib.request
html = urllib.request.urlopen(urllib.request.Request('https://knox-demand.pages.dev/index.html', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'ignore')
print('title:', re.search(r'<title>(.*?)</title>', html, re.S).group(1)[:200])
print('meta desc:', re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1)[:300])
print('canonical:', re.findall(r'<link[^>]*canonical[^>]*>', html)[:1])
print('h1s:', re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S)[:3])

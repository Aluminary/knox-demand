import requests, re

urls = [
    'https://knox-demand.pages.dev/',
    'https://knox-demand.pages.dev/page01-afford.html',
    'https://5cd66aa1.knox-demand.pages.dev/',
]
for u in urls:
    try:
        r = requests.get(u, headers={'User-Agent':'Mozilla/5.0'}, timeout=20, allow_redirects=True)
        t = r.text
        title = re.search(r'<title>(.*?)</title>', t, re.S)
        h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', t, re.S|re.I)
        print('====', u, r.status_code, len(t), 'x-robots:', r.headers.get('x-robots-tag'))
        print('  title:', (title.group(1).strip()[:100] if title else None))
        print('  h1:', [re.sub(r'<[^>]+>', '', x).strip()[:80] for x in h1[:2]])
    except Exception as e:
        print('ERR', u, e)
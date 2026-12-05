import urllib.request, re

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
pages = ['/page02-preapproval', '/page18-winterize', '/page21-mattress', '/page19-bed-bug-bites', '/page100_appliances-appliance-repairs-near-me']

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode('utf-8', 'ignore')

for p in pages:
    html = get(p)
    links = re.findall(r'href=["\']([^"\']+)["\']', html, flags=re.I)
    internal = [l for l in links if not l.startswith(('#', 'mailto:', 'tel:', 'http'))]
    print(p, 'internal links:', len(internal), internal[:10])

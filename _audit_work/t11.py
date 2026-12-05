import urllib.request, re
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124'
def get(path):
    req = urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev' + path, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            b = r.read().decode('utf-8', 'ignore')
            t = re.search(r'<title[^>]*>(.*?)</title>', b, re.S | re.I)
            return r.status, r.geturl(), len(b), (' '.join(t.group(1).split())[:60] if t else None)
    except Exception as e:
        return None, str(e), 0, None

for p in ['/about.html', '/about', '/glossary.html', '/glossary', '/search.html', '/search', '/page100_appliances-appliance-repairs-near-me.html', '/page100_exterior-exterior-repair-cost.html']:
    print(p, '->', get(p))

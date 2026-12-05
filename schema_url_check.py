import urllib.request, re, json

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
pages = ['/page01-afford', '/page04-hvac-filter', '/page100_appliances-appliance-repairs-near-me',
         '/page15-checklist', '/page100_exterior-exterior-repair-cost', '/search.html', '/about.html']

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode('utf-8', 'ignore')

for path in pages:
    html = get(path)
    blocks = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, flags=re.S|re.I)
    print('=' * 70)
    print(path, 'blocks:', len(blocks))
    for i, b in enumerate(blocks):
        try:
            o = json.loads(b.strip())
        except Exception as e:
            print('  invalid JSON', e)
            continue
        s = json.dumps(o)
        bad = 'https://https://' in s or '.knox-demand.pages.dev.knox-demand' in s
        print(f'  block {i} type={o.get("@type") if isinstance(o, dict) else "list"} malformed_url={bad}')
        if bad:
            # print the offending URLs
            for m in re.finditer(r'https://https?://[^\s"\\]+', s):
                print('    ', m.group(0)[:200])

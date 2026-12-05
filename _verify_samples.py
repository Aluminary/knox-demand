import requests, re, json

for p in ['page01-afford.html', 'page04-hvac-filter.html', 'page06-electrical.html']:
    r = requests.get('https://5cd66aa1.knox-demand.pages.dev/' + p, headers={'User-Agent':'Mozilla/5.0'}, timeout=20)
    txt = r.text
    print('=' * 20, p, r.status_code, len(txt))
    for line in txt.splitlines():
        if 'description' in line.lower() or '<h1' in line.lower() or 'application/ld+json' in line:
            print('  ', line[:400])
    # print first ld block
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)
    if m:
        print('  LD:', m.group(1)[:600].replace('\n', ' '))
import re, os, json

for f in ['page500-story-home-journey.html', 'page160_footwear-footwear-repair-services.html']:
    h = open(os.path.join('content', f), encoding='utf-8').read()
    print('==', f)
    print('canonical', re.search(r'<link rel="canonical" href="([^"]+)"', h).group(1))
    print('og:title', re.search(r'property="og:title" content="([^"]*)"', h).group(1))
    print('og:image', re.search(r'property="og:image" content="([^"]*)"', h).group(1))
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    for i, b in enumerate(blocks):
        try:
            d = json.loads(b)
            print(' jsonld', i, 'ok', d.get('@type') or [x.get('@type') for x in d.get('@graph', [])])
        except Exception as e:
            print(' jsonld', i, 'BAD', e)
    # FAQ count
    print(' faq divs', h.count('class="faq"'))
    # h3 count
    print(' h3', len(re.findall(r'<h3', h)))
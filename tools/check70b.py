import re, os

for f in ['page500-story-home-journey.html', 'page160_footwear-footwear-repair-services.html']:
    h = open(os.path.join('content', f), encoding='utf-8').read()
    print('==', f)
    m = re.search(r'<div class="related">(.*?)</div>\s*<div class="cta">', h, re.S)
    if m:
        print('related block:', re.sub(r'\s+', ' ', m.group(1))[:1200])
    else:
        print('no related block matched')
    tables = re.findall(r'<table>(.*?)</table>', h, re.S)
    print('tables', len(tables))
    for i, t in enumerate(tables):
        rows = re.findall(r'<tr>', t)
        print(' table', i, 'rows', len(rows), 'header', re.findall(r'<th>(.*?)</th>', t)[:2])
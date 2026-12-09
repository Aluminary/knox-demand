import re, glob, os

def words(s):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-]*", t))

for f in sorted(glob.glob('content/*.html')):
    s = open(f, encoding='utf-8').read()
    if '<article' not in s:
        continue
    m = re.search(r'<article.*?</article>', s, re.S) or re.search(r'<main.*?</main>', s, re.S)
    body = m.group(0) if m else s
    w = words(body)
    if w < 600:
        print(w, os.path.basename(f))

print('---target pages---')
for name in ['page35_hvac-thermostat-installation', 'page40_hvac-ac-repair', 'page54_pool-pool-repair',
            'page56_hvac-water-heater-repair', 'page160_footwear-footwear-repair-services',
            'page162_dryer-dryer-repair', 'page242_toilet-toilet-repair', 'page264_mobile-mobile-repair',
            'page284_phone-phone-repair', 'page302_chimney-chimney-repair']:
    for f in glob.glob('content/' + name + '*.html'):
        print(words(open(f, encoding='utf-8').read()), os.path.basename(f))
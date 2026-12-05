import os, re, json
root = 'content'
print('template candidates:')
for dirpath, _, files in os.walk(root):
    for fn in files:
        if 'template' in fn.lower():
            print(os.path.join(dirpath, fn))
print('\ncontent/page01 schema:')
h = open('content/page01-afford.html', encoding='utf-8', errors='ignore').read()
for i, b in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)):
    try:
        o = json.loads(b)
        print(i, o.get('@type'), '| headline:', str(o.get('headline'))[:80], '| url:', o.get('url'))
    except Exception as e:
        print(i, 'INVALID', e, b[:200])
print('\ncontent/page01 meta:')
print(re.search(r'<meta name="description"[^>]*>', h).group(0) if re.search(r'<meta name="description"[^>]*>', h) else 'NONE')

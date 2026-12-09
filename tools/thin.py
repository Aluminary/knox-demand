import os, re, glob, json

content = 'content'
files = sorted(glob.glob(os.path.join(content, 'page*.html')))
thin = []
for f in files:
    try:
        t = open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    m = re.search(r'<body[^>]*>(.*)</body>', t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', body, flags=re.S | re.I)
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    if words < 550:
        thin.append((words, os.path.basename(f)))
print('total pages', len(files), 'thin', len(thin))
for w, n in sorted(thin):
    print(w, n)
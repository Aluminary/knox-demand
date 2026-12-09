import os, re, glob
os.chdir('content')
for f in sorted(glob.glob('page*fabric*.html')):
    t = open(f, encoding='utf-8', errors='ignore').read()
    body = t.split('<div class="answer">', 1)[1].split('<div class="callout">', 1)[0] if '<div class="answer">' in t else ''
    w = len(re.findall(r"[A-Za-z0-9']+", re.sub(r'<[^>]+>', ' ', body)))
    blob = '<li>C</li>' in t
    print(f"{w:4d} {f} blob={blob}")
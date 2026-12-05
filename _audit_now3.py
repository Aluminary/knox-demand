import os, glob, hashlib, re, json

root = [f for f in os.listdir('.') if f.endswith('.html')]
content = [f for f in os.listdir('content') if f.endswith('.html')]
print("root html:", len(root), "content html:", len(content))
print("root page*.html:", len([f for f in root if re.match(r'^page\d+', f)]))
print("root about/glossary:", [f for f in root if f in ('about.html','glossary.html','search.html','index.html')])
print("sample root non-temp:", [f for f in root if not f.startswith('_') and f not in os.listdir('content')][:20])
print("root dup of content:", len([f for f in content if os.path.exists(f)]))

# hash compare root vs content for same basename
same=diff=missing=0
for f in content:
    if os.path.exists(f) and os.path.exists('content/'+f):
        a=hashlib.md5(open(f,'rb').read()).hexdigest()
        b=hashlib.md5(open('content/'+f,'rb').read()).hexdigest()
        if a==b: same+=1
        else: diff+=1
    else: missing+=1
print("root==content hash:", same, "diff:", diff, "missing:", missing)

# parse a sample page
def info(f):
    s=open(f, encoding='utf-8', errors='replace').read()
    t=re.search(r'<title[^>]*>(.*?)</title>', s, re.S|re.I)
    md=re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', s, re.S|re.I)
    h1=re.findall(r'<h1[^>]*>(.*?)</h1>', s, re.S|re.I)
    ld=len(re.findall(r'application/ld\+json', s, re.I))
    return (t.group(1).strip() if t else None, len(md.group(1)) if md else 0, len(h1), len(re.sub('<.*?>','',h1[0]) if h1 else ''), ld)

for f in ['content/page01-afford.html','content/page08-electrical.html','content/about.html','content/glossary.html','index.html','page01-afford.html']:
    if os.path.exists(f):
        print(f, info(f))
    else:
        print(f, "MISSING")
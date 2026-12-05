import os, re, json, hashlib, glob

root = [f for f in os.listdir('.') if f.endswith('.html')]
page_root = set(f for f in root if re.match(r'^page\d+', f))
content = set(f for f in os.listdir('content') if f.endswith('.html'))
print("root page*.html:", len(page_root))
print("content html:", len(content))
print("root pages not in content:", len(page_root - content), sorted(page_root - content)[:10])
print("content not root:", len(content - page_root), sorted(content - page_root)[:10])
print("overlap:", len(page_root & content))

si = json.load(open('search-index.json'))['pages']
si_slugs = set(p['slug'] for p in si)
print("SI:", len(si_slugs))
print("SI - root pages:", len(si_slugs - page_root), sorted(si_slugs - page_root)[:20])
print("root pages - SI:", len(page_root - si_slugs), sorted(page_root - si_slugs)[:20])

# check hashes root vs content same basename
same=diff=0
for f in sorted(page_root & content):
    if hashlib.md5(open(f,'rb').read()).hexdigest()==hashlib.md5(open('content/'+f,'rb').read()).hexdigest(): same+=1
    else: diff+=1
print("overlap same hash:", same, "diff:", diff)

# what's in root page08 vs content page08
for f in ['page08-electrical.html','content/page08-electrical.html']:
    if os.path.exists(f):
        s=open(f,encoding='utf-8',errors='replace').read()
        print(f, len(s), re.search(r'<title[^>]*>(.*?)</title>',s,re.S|re.I).group(1)[:80])
import re, glob, os

UTIL = {"index.html", "browse.html", "search.html", "contact.html", "terms.html", "glossary.html", "404.html"}

def words(s):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-]*", t))

pages = []
for f in sorted(glob.glob('content/*.html')):
    n = os.path.basename(f)
    if n in UTIL:
        continue
    s = open(f, encoding='utf-8').read()
    pages.append((words(s), n))

good = [(w, n) for w, n in pages if w >= 550]
thin = [(w, n) for w, n in pages if w < 550]
print("non-utility pages:", len(pages))
print("550+:", len(good))
print("thin:", len(thin))
for w, n in sorted(thin):
    print(w, n)
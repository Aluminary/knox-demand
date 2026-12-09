import re, glob, os

UTIL = {"index.html", "browse.html", "search.html", "contact.html", "terms.html", "glossary.html", "404.html"}
srcs = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

def words(s):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-]*", t))

guides = []
for f in sorted(glob.glob('content/*.html')):
    if f in ('content/' + x for x in UTIL) or os.path.basename(f) in srcs:
        continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<article.*?</article>', s, re.S) or re.search(r'<main.*?</main>', s, re.S)
    body = m.group(0) if m else s
    guides.append((words(body), os.path.basename(f)))

thin = [w for w, n in guides if w < 550]
print("guide pages:", len(guides))
print("finished 550+:", len(guides) - len(thin))
print("thin:", len(thin))
for w, n in sorted(guides):
    if w < 550:
        print(w, n)
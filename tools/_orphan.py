import re, os, html

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

sm = open("content/sitemap.xml", encoding="utf-8").read()
paths = {u.split("/")[-1] for u in re.findall(r"<loc>([^<]+)</loc>", sm)}

redir = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        redir.add(line.split()[0].lstrip("/"))

pages = {}
for f in sorted(os.listdir("content")):
    if not (f.startswith("page") and f.endswith(".html")):
        continue
    w = full_words("content/" + f)
    pages[f] = w

in_sitemap = [f for f in pages if f in paths]
missing = [(w, f) for f, w in pages.items() if w >= 550 and f not in paths and f not in redir]
print("pages >=550:", len([w for w in pages.values() if w >= 550]))
print("in sitemap:", len(in_sitemap))
print("finished but not in sitemap:", len(missing))
for w, f in sorted(missing, reverse=True):
    print(w, f)
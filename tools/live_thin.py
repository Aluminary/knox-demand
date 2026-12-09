import os, re, json

CONTENT = "content"
sitemap = open("sitemap.xml", encoding="utf-8", errors="ignore").read()
sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
print("sitemap urls:", len(sm_urls))

idx = open("search-index.json", encoding="utf-8", errors="ignore").read()
print("search index entries:", idx.count('"file"'))
try:
    data = json.loads(idx)
    print("index type:", type(data), len(data))
except Exception as e:
    print("index parse fail", e)

names = set()
for u in sm_urls:
    n = u.rstrip("/").split("/")[-1]
    if n.endswith(".html"):
        names.add(n)
print("in sitemap with .html:", len(names))

# thin among sitemap pages
def words(t):
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    return len(re.sub(r"<[^>]+>", " ", t).split())

rows = []
for f in sorted(os.listdir(CONTENT)):
    if not f.endswith(".html") or f in ("index.html", "browse.html", "glossary.html", "search.html", "404.html", "contact.html", "terms.html"):
        continue
    if f not in names:
        continue
    t = open(os.path.join(CONTENT, f), encoding="utf-8").read()
    w = words(t)
    if w < 550:
        rows.append((w, f))
print("thin among sitemap:", len(rows))
for w, f in sorted(rows)[:40]:
    print(w, f)
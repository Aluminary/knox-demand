import re, os, html

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

sm = open("content/sitemap.xml", encoding="utf-8").read()
paths = [u.split("/")[-1] for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
thin = []
for p in paths:
    if not os.path.isfile("content/" + p):
        continue
    w = full_words("content/" + p)
    if w < 550:
        thin.append((w, p))
print("sitemap pages", len(paths), "thin full-text", len(thin))
for w, p in sorted(thin)[:20]:
    print(w, p)

# search index
try:
    si = json.load(open("content/search-index.json", encoding="utf-8"))
    print("search index entries", len(si) if isinstance(si, list) else list(si.keys())[:5])
except Exception as e:
    print("no search index", e)
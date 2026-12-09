import re, os

sm = open("content/sitemap.xml", encoding="utf-8").read()
paths = [u.split("/")[-1] for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
pages = [p for p in paths if p.startswith("page")]
print("page urls in sitemap", len(pages))
print(pages[:8])
print("missing on disk:", [p for p in pages if not os.path.exists("content/" + p)][:5])

# how many sitemap pages are thin
def body_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

thin = [(body_words("content/" + p), p) for p in pages if os.path.exists("content/" + p) and body_words("content/" + p) < 550]
print("thin among sitemap pages:", len(thin))
for w, p in sorted(thin)[:20]:
    print(w, p)
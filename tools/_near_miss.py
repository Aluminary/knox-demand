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
rows = []
for p in paths:
    if not p.startswith("page") or not os.path.isfile("content/" + p):
        continue
    rows.append((full_words("content/" + p), p))

rows.sort()
print("live pages", len(rows))
print("550-700:", sum(1 for w, _ in rows if 550 <= w <= 700))
for w, p in rows:
    if 540 <= w <= 700:
        print(w, p)
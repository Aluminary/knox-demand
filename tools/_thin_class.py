import re, os, html

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

redir = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        redir.add(line.split()[0].lstrip("/"))

thin_live = []
thin_redir = []
for f in sorted(os.listdir("content")):
    if not (f.startswith("page") and f.endswith(".html")):
        continue
    w = full_words("content/" + f)
    if w < 550:
        (thin_redir if f in redir else thin_live).append((w, f))

print("thin redirect sources:", len(thin_redir))
print("thin non-redirect pages:", len(thin_live))
for w, f in sorted(thin_live)[:40]:
    print(w, f)
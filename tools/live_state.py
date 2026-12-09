import os, re, json

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html",
          "contact.html", "terms.html", "privacy.html", "404.html", "business.html",
          "sitemap.xml"}

def body_words(h):
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else ""
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", body)))

live = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in chrome or f in srcs:
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else "(no title)"
    live.append((body_words(h), f, t))

live.sort()
print("live pages:", len(live))
print("under 550:", len([r for r in live if r[0] < 550]))
print("550-899:", len([r for r in live if 550 <= r[0] < 900]))
print("900+:", len([r for r in live if r[0] >= 900]))
for w, f, t in live:
    if w < 550:
        print(f"{w:4d}  {f}  |  {t[:80]}")
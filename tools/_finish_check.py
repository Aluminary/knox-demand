import os, re, sys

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


rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in chrome or f in srcs:
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    w = body_words(h)
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else "(no title)"
    faq = bool(re.search(r"faq|questions|faq-q", h, re.I))
    cta = bool(re.search(r'class="cta"', h))
    rel = bool(re.search(r'class="related"', h))
    date = bool(re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s*2026", h))
    rows.append((w, f, t, faq, cta, rel, date))

rows.sort()
print("LIVE:", len(rows))
print("--- 500-900 words ---")
for w, f, t, faq, cta, rel, date in rows:
    if 500 <= w < 900:
        print(f"{w:4d} {f} | faq={int(faq)} cta={int(cta)} rel={int(rel)} date={int(date)} | {t[:70]}")
print("--- missing faq ---")
for w, f, t, faq, cta, rel, date in rows:
    if not faq:
        print(f"{w:4d} {f} | {t[:70]}")
print("--- missing cta ---")
for w, f, t, faq, cta, rel, date in rows:
    if not cta:
        print(f"{w:4d} {f} | {t[:70]}")
print("--- missing related ---")
for w, f, t, faq, cta, rel, date in rows:
    if not rel:
        print(f"{w:4d} {f} | {t[:70]}")
print("--- missing date ---")
for w, f, t, faq, cta, rel, date in rows:
    if not date:
        print(f"{w:4d} {f} | {t[:70]}")

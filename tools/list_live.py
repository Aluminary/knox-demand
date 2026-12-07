import os, re, sys

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

kw = (sys.argv[1] if len(sys.argv) > 1 else "").lower()
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html",
          "contact.html", "terms.html", "privacy.html"}
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in srcs or f in chrome:
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else "(no title)"
    if kw in t.lower() or kw in f.lower():
        body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else ""
        words = len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", body)))
        print(f"{words:5d}  {f}  |  {t[:90]}")
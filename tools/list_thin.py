import os, re, sys

root = "content"
srcs = {l.split()[0].lstrip("/") for l in open(os.path.join(root, "_redirects"), encoding="utf-8") if l.strip() and not l.startswith("#")}
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html", "404.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]
rows = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", body))
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    if words < 550:
        rows.append((words, f, t.group(1).strip() if t else ""))
for w, f, t in sorted(rows):
    print(f"{w:5d}  {f}")
    print(f"      {t[:120]}")
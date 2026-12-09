import os, re
root = "content"
srcs = {l.split()[0].lstrip('/') for l in open(f"{root}/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")}
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html", "404.html", "business.html"}
rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in srcs or f in chrome:
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else h
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    score = sum(k in h for k in ['class="answer"', 'class="cta"', 'class="faq"', 'Keep reading', 'Before you start'])
    rows.append((words, score, f))
rows.sort()
print("articles:", len(rows))
print("under 900:", len([1 for w, s, f in rows if w < 900]))
for w, s, f in rows[:40]:
    print(f"{w:5d} score{s} {f}")
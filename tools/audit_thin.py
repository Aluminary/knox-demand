import os, re

root = "content"
srcs = {l.split()[0].lstrip('/') for l in open(f"{root}/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")}
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]

thin = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", body))
    if words < 550:
        thin.append((words, f))

print("article pages:", len(live))
print("under 550 words:", len(thin))
for w, f in sorted(thin)[:12]:
    print(f"{w:5d}  {f}")
print("...")
for w, f in sorted(thin)[-5:]:
    print(f"{w:5d}  {f}")
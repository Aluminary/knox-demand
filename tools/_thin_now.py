"""Audit thin pages in content/ (body word count < 550)."""
import os, re, json

ROOT = "content"
NEEDLE = "<h2>Frequently asked questions</h2>"


def body_words(t):
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())


rows = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html"):
        continue
    p = os.path.join(ROOT, f)
    t = open(p, encoding="utf-8").read()
    if "<!DOCTYPE html>" not in t[:200]:
        continue
    w = body_words(t)
    if w < 550:
        m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
        rows.append((w, f, (m.group(1).strip() if m else "")[:70]))

rows.sort()
print(f"thin (<550): {len(rows)}")
for w, f, title in rows:
    print(f"{w:5d}  {f:60s} {title}")
import os, re

ROOT = "content"

def body_words(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

def title(f):
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html"):
        continue
    if any(k in f for k in ("refrigerator", "handyman", "local-home-repairs", "help-help")):
        print(body_words(os.path.join(ROOT, f)), f, "|", title(f)[:90])
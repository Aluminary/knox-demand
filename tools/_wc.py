import os, re, sys

ROOT = "content"

def counts(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    def words(s):
        s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
        s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
        s = re.sub(r"<[^>]+>", " ", s)
        return len(re.sub(r"\s+", " ", s).split())
    total = words(t)
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    return words(body), total

for f in sys.argv[1:]:
    b, tot = counts(os.path.join(ROOT, f))
    print(f"{f}: body={b} total={tot}")
import re, os, sys

def words_of(f):
    raw = open(os.path.join("content", f), encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S)
    return len(re.sub(r"<[^>]+>", " ", txt).split())

prefix = sys.argv[1]
rows = []
for f in sorted(os.listdir("content")):
    if f.startswith(prefix) and f.endswith(".html"):
        raw = open(os.path.join("content", f), encoding="utf-8", errors="ignore").read()
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        title = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
        can = "CANON" if 'rel="canonical"' in raw else "no-can"
        print(f"{f:55} {words_of(f):5}  {can}  {title[:70]}")
        rows.append((words_of(f), f))

print("\n-- redirects --")
for l in open("content/_redirects", encoding="utf-8"):
    if l.strip().startswith(prefix) or f"/{prefix}" in l:
        print(l.strip())
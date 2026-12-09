import json, os, re, sys

CONTENT = "content"

def words(path):
    try:
        t = open(path, encoding="utf-8").read()
    except OSError:
        return 0
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(t.split())

rows = []
for f in sorted(os.listdir(CONTENT)):
    if not f.endswith(".html"):
        continue
    if f in ("index.html", "browse.html", "glossary.html"):
        continue
    w = words(os.path.join(CONTENT, f))
    if 100 <= w < 550:
        rows.append((w, f))

rows.sort()
print("thin:", len(rows))
for w, f in rows[:60]:
    print(w, f)
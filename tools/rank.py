import re, os

def words_of(f):
    raw = open(os.path.join("content", f), encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S)
    return len(re.sub(r"<[^>]+>", " ", txt).split())

rows = []
for f in sorted(os.listdir("content")):
    if f.endswith(".html") and f not in ("index.html", "browse.html", "glossary.html", "search.html", "404.html", "contact.html", "terms.html"):
        if not os.path.exists("content/" + f):
            continue
        try:
            rows.append((words_of(f), f))
        except Exception:
            pass

for w, f in sorted(rows, reverse=True)[:35]:
    print(f"{w:5}  {f}")
print("total:", len(rows), "over 550:", sum(1 for w, _ in rows if w >= 550))
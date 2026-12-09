import json, os, re, html

si = json.load(open("content/search-index.json", encoding="utf-8"))
pages = si["pages"]
print("count", si["count"], "pages", len(pages))
if pages:
    print("sample", pages[0] if not isinstance(pages[0], dict) else list(pages[0].keys()))
    print(pages[0] if isinstance(pages[0], str) else str(pages[0])[:400])

def full_words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(re.sub(r"\s+", " ", txt)).strip()
    return len(txt.split())

idx = set()
for p in pages:
    if isinstance(p, dict):
        idx.add(p.get("file") or p.get("page") or "")
    else:
        idx.add(p)
print("index page files", len(idx))

thin = []
for f in sorted(os.listdir("content")):
    if f.startswith("page") and f.endswith(".html"):
        w = full_words("content/" + f)
        if w < 550:
            thin.append((w, f))
print("thin total", len(thin))
print("thin in index", len([x for x in thin if x[1] in idx]))
print("thin not in index", len([x for x in thin if x[1] not in idx]))
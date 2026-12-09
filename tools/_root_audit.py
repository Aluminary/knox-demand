import os, re, json

ROOT = "content"
files = sorted([f for f in os.listdir(ROOT) if f.endswith(".html")])
print("root html:", len(files))

def body_words(t):
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    for tag in ("header", "nav", "footer"):
        body = re.sub(rf"<{tag}.*?</{tag}>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

rows = []
for f in files:
    t = open(os.path.join(ROOT, f), encoding="utf-8").read()
    if "<!DOCTYPE html>" not in t[:300]:
        continue
    noindex = "noindex" in t.lower()[:3000]
    rows.append((body_words(t), f, noindex))

rows.sort()
print("root html with body:", len(rows))
print("thin<550:", len([1 for r in rows if r[0] < 550]))
print("noindex:", len([1 for r in rows if r[2]]))

print("\nfirst 5 root thin:")
for w, f, ni in rows[:5]:
    print(w, f, "noindex" if ni else "")

# check whether one is linked from browse or search index
s = open(os.path.join(ROOT, "search-index.json"), encoding="utf-8").read()
for probe in ["page180_help-help-repair-checklist.html", "page182_help-help-repair-checklist.html"]:
    print(probe, "in search-index:", probe in s)

b = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
print("browse links page180:", "page180" in b)
print("browse links page182:", "page182" in b)
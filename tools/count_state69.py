import os
import re

root = "content"
rows = []
for fn in sorted(os.listdir(root)):
    if not fn.endswith(".html"):
        continue
    s = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<script.*?</script>", "", s, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", "", body, flags=re.S | re.I)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    h1 = re.sub("<[^>]+>", "", m.group(1)).strip() if m else ""
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    words = len(re.findall(r"[A-Za-z0-9][A-Za-z'’\-]*", text))
    rows.append((words, fn, h1[:70]))

rows.sort()
thin = [r for r in rows if r[0] < 550]
print("total html:", len(rows))
print("under 550:", len(thin))
print("550+:", len(rows) - len(thin))
print("\n--- under 550 (first 60) ---")
for w, fn, h1 in thin[:60]:
    print(w, fn, "|", h1)
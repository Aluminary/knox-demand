import re, os

root = "content"
rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html"):
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    if not t:
        continue
    body = h.split("<body>", 1)[1] if "<body>" in h else ""
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    low = f.lower()
    if ("toilet" in low or "sink" in low) and words >= 700:
        rows.append((words, f, t.group(1)))

for w, f, t in sorted(rows, reverse=True):
    print(f"{w:5d}  {f:70s} {t[:95]}")
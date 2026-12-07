import re, os, sys

root = "content"
prefixes = sys.argv[1:]
for f in sorted(os.listdir(root)):
    if not f.endswith(".html"):
        continue
    if not any(f.startswith(p) for p in prefixes):
        continue
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    words = len(re.sub(r"<[^>]+>", " ", h.split("<body>", 1)[1]).split()) if "<body>" in h else 0
    print(f"{words:5d}  {f:70s} {t.group(1)[:70] if t else 'NO TITLE'}")
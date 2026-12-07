import os, re, sys

root = os.getcwd()
files = sys.argv[1:]
for fn in files:
    p = fn if os.path.isabs(fn) or os.sep in fn else os.path.join(root, fn)
    h = open(p, encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    print("=== " + fn)
    print("WORDS", len(text.split()))
    print("TITLE", re.search(r"<title>(.*?)</title>", h, re.S).group(1))
    print("DESC", re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
    print("H1", re.sub(r"<[^>]+>", " ", re.search(r"<h1>(.*?)</h1>", body, re.S).group(1)))
    for m in re.finditer(r"<h2>(.*?)</h2>", body, re.S):
        print("  H2:", re.sub(r"<[^>]+>", " ", m.group(1)).strip())
    print("IMGS", re.findall(r'<img src="([^"]+)"', h))
    print("RELS", re.findall(r'<li><a href="([^"]+)">', body))
    print("PREVIEW:", re.sub(r"\s+", " ", text)[:2200])
    print()
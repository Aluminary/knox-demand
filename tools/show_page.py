import re, os, sys

files = sys.argv[1:]
for f in files:
    h = open(f, encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    t = re.sub(r"<[^>]+>", " ", body)
    print("=" * 30, f, "words:", len(t.split()))
    print("H1:", re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1)[:110])
    print("H2s:", re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)[:14])
    # print first paragraph of body
    ps = re.findall(r"<p>(.*?)</p>", body, re.S)
    print("PARAS:", len(ps), "| first:", re.sub(r"<[^>]+>", " ", ps[0])[:300] if ps else "none")
    print()
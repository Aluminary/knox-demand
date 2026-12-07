import os, re, html, sys

files = sys.argv[1:]
for f in files:
    h = open(f, encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    print("=" * 20, f)
    print("TITLE:", t)
    b = h.split("<body>", 1)[1].split("</body>", 1)[0]
    b = re.sub(r"<script.*?</script>", "", b, flags=re.S)
    b = re.sub(r"<style.*?</style>", "", b, flags=re.S)
    b = re.sub(r"<[^>]+>", " ", b)
    b = html.unescape(re.sub(r"\s+", " ", b))
    print("WORDS:", len(b.split()))
    print(b[:2200])
    print()
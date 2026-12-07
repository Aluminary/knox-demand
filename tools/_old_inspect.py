import re, sys

for f in sys.argv[1:]:
    h = open("content/" + f, encoding="utf-8").read()
    b = h.split("<body>", 1)[1].split("</body>", 1)[0]
    t = re.sub(r"<[^>]+>", " ", b)
    print("=====", f, "words", len(t.split()))
    print("H2:", re.findall(r"<h2>(.*?)</h2>", h))
    print("RELATED:", re.findall(r'<li><a href="([^"]+)">', b))
    print("TR:", h.count("<tr>"))
    print("IMG:", re.findall(r'<img src="([^"]+)"', h))
    print("HAS _redirects entry:", any(f == l.split()[0].lstrip("/") for l in open("content/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")))
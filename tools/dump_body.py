import re, sys

for f in sys.argv[1:]:
    h = open(f, encoding="utf-8").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    print("=====", f, "words:", len(text.split()))
    print(text[:3000])
    print()
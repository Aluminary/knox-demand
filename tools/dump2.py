import re, sys

for f in sys.argv[1:]:
    h = open(f, encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    print("=" * 40, f)
    print(re.sub(r"[ \t]+", " ", re.sub(r"<[^>]+>", "\n", body)))
    print()
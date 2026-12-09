import re, os, sys
from bs4 import BeautifulSoup

root = "content"
for f in sys.argv[1:]:
    p = f if os.path.isabs(f) else os.path.join(root, f)
    print("=" * 30, f)
    raw = open(p, encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    for tag in s(["script", "style"]):
        tag.decompose()
    text = s.get_text("\n", strip=True)
    print(text)
    print("[END len]", len(text))

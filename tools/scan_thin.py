import os, re, json, sys
from bs4 import BeautifulSoup

root = sys.argv[1] if len(sys.argv) > 1 else "/c/Users/Nathans first comput/knox/content"
files = sorted(f for f in os.listdir(root) if f.endswith(".html"))
thin = []
for f in files:
    raw = open(os.path.join(root, f), encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    words = len(s.get_text(" ", strip=True).split())
    if words < 550:
        thin.append((words, f, len(raw)))
thin.sort()
print("total html:", len(files))
print("thin <550:", len(thin))
for w, f, n in thin[:60]:
    print(w, f, n)
print("...")
print("400-550:", sum(1 for w, _, _ in thin if w >= 400))
print("250-400:", sum(1 for w, _, _ in thin if 250 <= w < 400))
print("<250:", sum(1 for w, _, _ in thin if w < 250))

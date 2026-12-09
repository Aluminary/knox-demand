import re

browse = open("content/browse.html", encoding="utf-8").read()
links = re.findall(r'class="card" href="([^"]+)"', browse)
print("cards", len(links))
print("non-page", [l for l in links if not l.startswith("page")])
print("first", links[:5])
print("last", links[-5:])
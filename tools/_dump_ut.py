import re

for f in ["search.html", "terms.html", "contact.html"]:
    t = open(os.path.join("content", f), encoding="utf-8").read() if False else open("content/" + f, encoding="utf-8").read()
    print("=" * 30, f, "len", len(t))
    print(t[:1800])
    print("\n...[tail]...\n")
    print(t[-1200:])
    print()
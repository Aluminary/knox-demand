import re, glob, os

for f in sorted(glob.glob("content/page59*.html") + glob.glob("content/page282*.html")):
    t = open(f, encoding="utf-8").read()
    print("=" * 70)
    print(f, len(t))
    print(t[:1500])
    print("...TAIL...")
    print(t[-900:])
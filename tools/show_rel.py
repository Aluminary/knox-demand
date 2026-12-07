import re, os, sys

for f in sys.argv[1:]:
    h = open(f, encoding="utf-8", errors="ignore").read()
    print("=" * 30, f)
    print("IMG:", re.search(r'<img src="([^"]+)"', h).group(1) if re.search(r'<img src="([^"]+)"', h) else "none")
    rel = re.search(r'<div class="related">(.*?)</div>', h, re.S)
    if rel:
        items = re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', rel.group(1))
        print("RELATED:", len(items))
        for u, t in items:
            print("   ", t, "->", u)
    else:
        print("RELATED: none")
    print("IMG EXISTS:", os.path.exists("content/" + re.search(r'<img src="([^"]+)"', h).group(1)) if re.search(r'<img src="([^"]+)"', h) else False)
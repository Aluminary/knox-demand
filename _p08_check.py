import re, os
for f in ["page08-electrical.html", "page19-bed-bug-bites.html", "page20-toddler-bed.html"]:
    if os.path.exists(f):
        h = open(f, encoding="utf-8", errors="ignore").read()
        t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
        d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
        print(f, "| title:", t.group(1).strip()[:90] if t else None, "| desc:", (d.group(1).strip()[:80] if d else None))
    else:
        print(f, "MISSING")
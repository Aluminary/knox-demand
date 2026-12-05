import re, os, json

base = r"C:\Users\Nathans first comput\knox"
for f in ["content/page01-afford.html", "content/page19-bed-bug-bites.html", "content/page06-electrical.html", "index.html", "_home_5cd66aa1.html"]:
    p = os.path.join(base, f)
    if not os.path.exists(p):
        print(f, "MISSING")
        continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    m = re.search(r'<meta name="description" content="(.*?)"', txt, re.S | re.I)
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S | re.I)
    print("\n=====", f, "bytes", len(txt))
    print("title:", (t.group(1).strip()[:120] if t else "NONE"))
    print("meta:", (m.group(1)[:200] if m else "NONE"))
    print("ld blocks:", len(ld))
    for x in ld[:1]:
        print("  ld:", x[:300].replace("\n", " "))
    print("doubled host:", "https://https://" in txt)
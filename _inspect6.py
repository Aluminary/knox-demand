import re, os

base = r"C:\Users\Nathans first comput\knox"
for f in ["page01-afford.html", "page06-electrical.html", "page19-bed-bug-bites.html", "index.html"]:
    p = os.path.join(base, f)
    if not os.path.exists(p):
        print(f, "MISSING")
        continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    m = re.search(r'<meta name="description" content="(.*?)"', txt, re.S | re.I)
    print("\n=====", f, "bytes", len(txt))
    print("title:", (t.group(1).strip()[:160] if t else "NONE"))
    print("meta:", (m.group(1)[:160] if m else "NONE"))
    print("doubled host:", "https://https://" in txt)
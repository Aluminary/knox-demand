import os, re, sys

root = "content"
for f in sys.argv[1:]:
    p = os.path.join(root, f)
    if not os.path.exists(p):
        print("MISSING", f)
        continue
    t = open(p, encoding="utf-8", errors="ignore").read()
    b = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    b = re.sub(r"<[^>]+>", " ", b)
    w = len(re.findall(r"[A-Za-z0-9']+", b))
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    print(f"{w:5d}  {f}")
    print("      ", (m.group(1).strip() if m else "")[:110])
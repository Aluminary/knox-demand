import os, re, sys

root = "content"
for f in sys.argv[1:]:
    t = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    print("=====", f)
    for h in re.findall(r"<h[12][^>]*>(.*?)</h[12]>", t, re.S | re.I):
        h = re.sub(r"<[^>]+>", "", h).strip()
        if h:
            print("  ", h[:110])
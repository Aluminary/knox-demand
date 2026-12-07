import os, re

for f in sorted(os.listdir(".")):
    if not f.endswith(".html"):
        continue
    h = open(f, encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    if re.search(r"diy|do it yourself|basics", title, re.I):
        print(f"{len(h):6d}  {f}\n        {title[:140]}")
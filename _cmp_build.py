import re, os, sys, hashlib

def sig(path):
    h = open(path, encoding="utf-8", errors="replace").read()
    title = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    desc = re.search(r'name="description"\s+content="(.*?)"', h, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    def clean(s):
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()
    return {
        "file": os.path.basename(path),
        "len": len(h),
        "title": clean(title.group(1) if title else ""),
        "desc": clean(desc.group(1) if desc else ""),
        "h1": clean(h1.group(1) if h1 else ""),
        "canon": len(re.findall(r'rel=["\']canonical', h, re.I)),
        "anchors": len(re.findall(r"<a[\s>]", h, re.I)),
        "imgs": len(re.findall(r"<img[\s>]", h, re.I)),
        "sha": hashlib.md5(h.encode()).hexdigest()[:12],
    }

for p in sys.argv[1:]:
    print(json.dumps(sig(p)) if False else sig(p))

import json
print(json.dumps([sig(p) for p in sys.argv[1:]], indent=1))
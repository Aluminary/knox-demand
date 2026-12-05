import re, os

for f in ["_audit_work/live_p06.html", "_audit_work/p1.html"]:
    print("\n=====", f)
    txt = open(f, encoding="utf-8", errors="replace").read()
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S | re.I)
    print("ld blocks:", len(blocks))
    for b in blocks[:2]:
        print(b[:1200])
        print("---")
    print("doubled occurrences:", txt.count("https://https://"))
    m = re.search(r'<link rel="canonical"[^>]*>', txt, re.I)
    print("canonical:", m.group(0) if m else "NONE")
    m = re.search(r'<meta property="og:url"[^>]*>', txt, re.I)
    print("og:url:", m.group(0) if m else "NONE")
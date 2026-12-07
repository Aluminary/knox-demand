import re, sys, subprocess
try:
    import bs4
    print("bs4 ok", getattr(bs4, "__version__", ""))
except Exception as e:
    print("bs4 ERR", e)

h = open("_tmp_check/p01.html", encoding="utf-8", errors="replace").read()
print("len", len(h))
m = re.search(r'<meta[^>]*name=["\']description["\'][^>]*>', h, re.I | re.S)
print("META RAW:", repr(m.group(0)[:600]) if m else None)
print("TITLE:", re.search(r"<title>(.*?)</title>", h, re.S).group(1)[:200])
print("H1:", re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)[:2])
print("ld blocks:", len(re.findall(r'application/ld\+json', h, re.I)))
for mm in re.finditer(r'https://https://', h):
    print("BADHOST at", mm.start(), repr(h[mm.start()-80:mm.start()+120]))
    break
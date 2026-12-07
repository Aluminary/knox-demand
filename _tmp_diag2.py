import re, subprocess, os

os.makedirs("_tmp_check", exist_ok=True)
url = "https://5cd66aa1.knox-demand.pages.dev/page01-afford"
subprocess.run(["curl", "-sS", url, "-o", "_tmp_check/p01.html"], check=True)
h = open("_tmp_check/p01.html", encoding="utf-8", errors="replace").read()
print("len", len(h))
m = re.search(r'<meta[^>]*name=["\']description["\'][^>]*>', h, re.I | re.S)
print("META RAW:", repr(m.group(0)[:600]) if m else None)
print("TITLE:", re.search(r"<title>(.*?)</title>", h, re.S).group(1)[:200])
print("H1:", re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)[:2])
print("ld blocks:", len(re.findall(r'application/ld\+json', h, re.I)))
mm = re.search(r'https://https://', h)
print("BADHOST at", mm.start() if mm else None)
if mm:
    print(repr(h[mm.start()-120:mm.start()+200]))
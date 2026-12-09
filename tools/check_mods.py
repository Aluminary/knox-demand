import os, re, subprocess
from bs4 import BeautifulSoup

root = "content"
out = subprocess.check_output(["git", "status", "--short"]).decode()
mods = [l.split()[1] for l in out.splitlines() if l.startswith(" M ") and l.split()[1].startswith("content/")]
dels = [l.split()[1] for l in out.splitlines() if l.startswith(" D ") and l.split()[1].startswith("content/")]
print("modified:", len(mods), "deleted:", len(dels))

for f in mods:
    raw = open(os.path.join(root, os.path.basename(f)), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    body = s.find("body")
    words = len(body.get_text(" ", strip=True).split()) if body else 0
    t = s.title.get_text(" ", strip=True) if s.title else ""
    d = s.find("meta", attrs={"name": "description"})
    print(f"{os.path.basename(f)[:55]:57s} words={words:4d} faqs={len(s.select('div.faq'))} "
          f"tables={len(s.find_all('table'))} qa.css={'qa.css' in raw} "
          f"desc={len(d.get('content','')) if d else 0} title={len(t)}")
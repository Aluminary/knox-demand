import os, re, json, hashlib, requests
from bs4 import BeautifulSoup
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
root = {f for f in os.listdir(".") if re.match(r"^page\d+.*\.html$", f)}
content = {f for f in os.listdir("content") if f.endswith(".html")}
si = {p["slug"] for p in json.load(open("search-index.json", encoding="utf-8-sig"))["pages"]}
root_only = sorted(root - content)
content_only = sorted(content - root)
print("root-only:", len(root_only), "content-only:", len(content_only))

home = requests.get(BASE + "/", timeout=30).text
home_sig = hashlib.md5(re.sub(r"\s+", " ", home).encode()).hexdigest()[:16]

def check(fname):
    url = BASE + "/" + fname
    try:
        r = requests.get(url, timeout=30)
        sig = hashlib.md5(re.sub(r"\s+", " ", r.text).encode()).hexdigest()[:16]
        s = BeautifulSoup(r.text, "html.parser")
        title = s.title.get_text(strip=True) if s.title else ""
        h1 = s.find("h1").get_text(" ", strip=True) if s.find("h1") else ""
        return fname, r.status_code, len(r.content), sig == home_sig, title, h1
    except Exception as e:
        return fname, "ERR", 0, False, str(e), ""

rows = []
for i, f in enumerate(root_only + content_only, 1):
    rows.append(check(f))
    if i % 100 == 0:
        print(i, flush=True)

real = [r for r in rows if not r[3]]
soft = [r for r in rows if r[3]]
print("\nreal (not homepage):", len(real))
print("soft 404/homepage:", len(soft))
print("\nroot-only real pages:")
for r in real:
    print(r[0], r[1], r[2], "|", r[4][:90], "| H1:", r[5][:60], "| in SI:", r[0] in si)
print("\ncontent-only results:")
for r in rows[len(root_only):]:
    print(r[0], r[1], r[2], "soft" if r[3] else "REAL", "|", r[4][:90], "| in SI:", r[0] in si)
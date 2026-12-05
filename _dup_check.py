import csv, json, hashlib, re
from collections import Counter, defaultdict
from bs4 import BeautifulSoup
import requests

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
ok = [r for r in rows if r["Status"] == "OK"]
tc = Counter(r["Title"] for r in ok)
top_title, n = tc.most_common(1)[0]
print("top title:", repr(top_title), n)
slugs = [r["Page"] for r in ok if r["Title"] == top_title]
print("slugs:", slugs[:10])

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for s in slugs[:6]:
    url = BASE + "/" + s
    r = requests.get(url, timeout=25, allow_redirects=True)
    soup = BeautifulSoup(r.text, "html.parser")
    h1 = soup.find("h1")
    text = soup.get_text(" ", strip=True)
    words = len(text.split())
    h = hashlib.md5(re.sub(r"\s+", " ", text).lower().encode()).hexdigest()[:12]
    print(f"\n{s}\n  H1: {h1.get_text(' ',strip=True) if h1 else None}\n  words: {words}\n  bodyhash: {h}\n  title: {soup.title.get_text(strip=True) if soup.title else None}")

# H1 uniqueness across live
h1s = [r["H1"] for r in ok if r["H1"]]
print("\nunique H1s:", len(set(h1s)), "of", len(h1s))
print("top H1 duplicates:")
for h, c in Counter(h1s).most_common(8):
    print(f"  {c:4d}  {h[:90]}")

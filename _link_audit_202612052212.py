import csv, json, re, requests
from urllib.parse import urljoin, urlparse, unquote
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final.csv", encoding="utf-8-sig")))
paths = [r["path"] for r in rows]
si = set()
live = requests.get(BASE + "/search-index.json", timeout=60).json()
for p in (live["pages"] if isinstance(live, dict) else live):
    s = p["slug"]
    si.add("/" if s == "index.html" else ("/" + s[:-5] if s.endswith(".html") else "/" + s))

def norm(href):
    if not href or href.startswith(("mailto:", "tel:", "#", "javascript:")):
        return None
    u = urljoin(BASE + "/", href)
    if urlparse(u).netloc != urlparse(BASE).netloc:
        return None
    p = urlparse(u).path
    if p.endswith(".html"):
        p = p[:-5]
    if p == "/index":
        p = "/"
    return p

def fetch(path):
    try:
        r = requests.get(BASE + path, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        s = BeautifulSoup(r.text, "html.parser")
        links = []
        for a in s.find_all("a", href=True):
            n = norm(a["href"])
            if n:
                links.append(n)
        return path, sorted(set(links)), r.status_code
    except Exception as e:
        return path, [], "ERR"

link_map = {}
with ThreadPoolExecutor(max_workers=32) as ex:
    futs = {ex.submit(fetch, p): p for p in paths}
    for i, f in enumerate(as_completed(futs), 1):
        p, links, code = f.result()
        link_map[p] = links
        if i % 200 == 0:
            print(i, flush=True)

linked = set()
for v in link_map.values():
    linked.update(v)

print("\npaths:", len(paths), "linked unique:", len(linked))
print("linked not in SI:", sorted(linked - si))
print("SI not linked anywhere:", len(si - linked), sorted(si - linked)[:30])
print("\nlinks per page distribution:")
from collections import Counter
print(Counter(len(v) for v in link_map.values()).most_common(10))

with open("_internal_links_20261205.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["path", "links", "status"])
    for p in sorted(link_map):
        w.writerow([p, " | ".join(link_map[p]), ""])
print("saved _internal_links_20261205.csv")
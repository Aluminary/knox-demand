import json, re
from bs4 import BeautifulSoup

d = json.load(open("content/search-index.json", encoding="utf-8"))
want = {
    "page35_hvac-thermostat-installation.html",
    "page302_chimney-chimney-repair.html",
    "page54_pool-pool-repair.html",
    "page264_mobile-mobile-repair.html",
}
for p in d["pages"]:
    if p["slug"] in want:
        print(json.dumps(p, indent=1, ensure_ascii=False)[:1200])
        print("---")

for fn in sorted(want):
    s = BeautifulSoup(open("content/" + fn, encoding="utf-8", errors="ignore").read(), "html.parser")
    print("====", fn, "words", len(s.get_text(" ", strip=True).split()))
    print("H1:", s.find("h1").get_text(" ", strip=True) if s.find("h1") else None)
    print("H2s:", [h.get_text(" ", strip=True)[:90] for h in s.find_all("h2")])
    print("IMGS:", [(i.get("src"), i.get("alt")) for i in s.find_all("img")])
    print("REL:", [a.get("href") for a in s.select("div.related ul li a")])

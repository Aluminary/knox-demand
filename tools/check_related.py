import os, re
from bs4 import BeautifulSoup

root = "content"
cands = [
    "page160_clothing-clothing-repairs.html",
    "page174_fabric-fabric-repair.html",
    "page114_upholstery-upholstery-repair.html",
    "page104_dry-cleaning-dry-cleaning.html",
    "page150_footwear-footwear-repairs.html",
    "page96_fabric-fabric-repair-guide.html",
    "page92_fabric-fabric-repair-checklist.html",
    "page88_fabric-fabric-repair-tips.html",
    "page122_dry-cleaning-dry-cleanings-near-me.html",
    "page116_plumbing-repair-plumbing-repair-cost.html",
    "page104_plumbing-repair-plumbing-repair-near-me.html",
    "page106_plumbing-repair-plumbing-repair-tips.html",
    "page110_plumbing-repair-plumbing-repair-checklist.html",
    "page53_service-plumbing-service.html",
]
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

for f in cands:
    p = os.path.join(root, f)
    if not os.path.exists(p):
        print("MISSING", f)
        continue
    raw = open(p, encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    print(f"{f:55s} retired={f in srcs} words={len(s.get_text(' ', strip=True).split()):5d} "
          f"faqs={len(s.select('div.faq'))} rel={len(s.select('div.related ul li a'))} "
          f"img={len(s.find_all('img'))}")
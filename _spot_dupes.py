import urllib.request, hashlib, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")

pairs = [
    ("page111_repair-service-repair-service-near-me.html", "page156_repair-service-repair-service-near-me.html"),
    ("page23_hvac-furnace-repair.html", "page25_hvac-boiler-repair.html"),
    ("page134_home-improvement-home-improvement.html", "page173_home-improvement-home-improvement.html"),
]
for a, b in pairs:
    ta, tb = get(a), get(b)
    print("\n===", a, "vs", b)
    print("same md5:", hashlib.md5(ta.encode()).hexdigest() == hashlib.md5(tb.encode()).hexdigest(), len(ta), len(tb))
    for label, t in [("A", ta), ("B", tb)]:
        title = re.search(r"<title>(.*?)</title>", t, re.S)
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        print(label, "title:", title.group(1).strip()[:70] if title else None, "| h1:", [re.sub(r"<[^>]+>", "", x).strip()[:60] for x in h1])
    # first 300 chars of body text after header
    print("A head:", re.sub(r"\s+", " ", ta[ta.find('<body'):ta.find('<body')+300])[:300])
    print("B head:", re.sub(r"\s+", " ", tb[tb.find('<body'):tb.find('<body')+300])[:300])
import json, os, re, urllib.request, urllib.error

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    except Exception as e:
        return ""

# local meta check for core pages
print("=== local meta descriptions (page01-17) ===")
for i in range(1, 18):
    cands = [f"page{i:02d}-*.html"]
    import glob
    for f in glob.glob(f"content/page{i:02d}-*.html"):
        h = open(f, encoding="utf-8", errors="replace").read()
        m = re.search(r'<meta name="description" content="([^"]*)"', h)
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        print(f"{f:45s} meta={'YES' if m else 'NO '} len={len(m.group(1)) if m else 0:3d} title={(t.group(1)[:70] if t else '')!r}")

# search.html robots
h = get(BASE + "/search.html")
print("\nsearch.html meta robots:", re.search(r'<meta name="robots" content="([^"]*)"', h))
print("search.html size:", len(h))

# about/glossary links on a sample page
h1 = get(BASE + "/page01-afford")
for word in ["about.html", "glossary.html", "search.html"]:
    print(f"page01 links to {word}:", word in h1)

# count internal links to about/glossary across 20 random pages
import random
random.seed(1)
slugs = [f"page{i:03d}_{k}.html" for i in range(1, 20) for k in ["afford"]]
found = {"about": 0, "glossary": 0, "search": 0}
for s in ["page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html", "page50_deck-repair.html", "page100_appliances-appliance-repairs-near-me.html"]:
    h = get(BASE + "/" + s)
    for k in found:
        if k + ".html" in h:
            found[k] += 1
print("pages linking to about/glossary/search (sample):", found)
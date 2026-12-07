import json, os, re, sys

root = "content"
files = [
    "page134_deck-deck-repair-guide.html",
    "page138_deck-deck-repair-services.html",
    "page254_toilet-toilet-repair-guide.html",
    "page258_toilet-toilet-repair-services.html",
]

# redirects as a set of sources
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

index = json.load(open(f"{root}/search-index.json", encoding="utf-8"))
by_slug = {p["slug"]: p for p in index["pages"]}

ok = True
for f in files:
    path = f"{root}/{f}"
    h = open(path, encoding="utf-8").read()
    checks = {}
    checks["no not-AI"] = "not AI." not in h and "not AI" not in h
    checks["no garbled"] = "<li>C</li>" not in h and "o</li>" not in h
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    checks["title 50-60"] = bool(m) and 50 <= len(m.group(1).strip()) <= 60
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    checks["desc 150-160"] = bool(d) and 150 <= len(d.group(1)) <= 160
    checks["h1"] = "<h1>" in h
    checks["answer block"] = 'class="answer"' in h
    checks["faq jsonld"] = False
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    if scripts:
        try:
            data = json.loads(scripts[0])
            checks["faq jsonld"] = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) >= 4
        except Exception:
            checks["faq jsonld"] = False
    checks["og"] = 'property="og:title"' in h and 'property="og:description"' in h
    checks["canonical"] = 'rel="canonical"' in h
    img = re.search(r'<img src="([^"]+)"', h)
    checks["image exists"] = bool(img) and os.path.exists(f"{root}/{img.group(1)}")
    # related links exist and are live
    links = re.findall(r'<li><a href="([^"]+)">', h)
    checks["related live"] = all(l == "browse.html" or (l not in srcs and os.path.exists(f"{root}/{l}")) for l in links)
    checks["related count 4-5"] = 4 <= len(links) <= 5
    # index entry
    e = by_slug.get(f)
    checks["index entry"] = bool(e)
    if e and m:
        checks["index title matches"] = e["title"] == m.group(1).strip()
    # body length
    body = re.search(r"<body>(.*)</body>", h, re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body.group(1)) if body else ""
    checks["body >= 550 words"] = len(text.split()) >= 550
    bad = [k for k, v in checks.items() if not v]
    print(("PASS " if not bad else "FAIL ") + f, "|", checks)
    if bad:
        ok = False
        print("   failed:", bad)

print("ALL OK" if ok else "PROBLEMS FOUND")
sys.exit(0 if ok else 1)
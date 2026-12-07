import json, os, re, sys

root = "content"
files = [
    "page328_garbage-garbage-repairs.html",
    "page308_chimney-chimney-repairs.html",
    "page60_pool-pool-repairs.html",
]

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
    checks["not a redirect source"] = f not in srcs
    checks["no not-AI"] = "not AI" not in h
    checks["no garbled"] = "<li>C</li>" not in h and "<li>R</li>" not in h
    checks["no old template"] = "What Causes It" not in h and "What You'll Need" not in h
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    checks["title 50-60"] = bool(m) and 50 <= len(m.group(1).strip()) <= 60
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    checks["desc 150-160"] = bool(d) and 150 <= len(d.group(1)) <= 160
    checks["h1"] = "<h1>" in h
    checks["answer block"] = 'class="answer"' in h
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    good = False
    if scripts:
        try:
            data = json.loads(scripts[0])
            good = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) >= 4
        except Exception:
            good = False
    checks["faq jsonld 4+"] = good
    checks["og"] = 'property="og:title"' in h and 'property="og:description"' in h
    checks["canonical"] = 'rel="canonical"' in h
    img = re.search(r'<img src="([^"]+)"', h)
    checks["image exists"] = bool(img) and os.path.exists(f"{root}/{img.group(1)}")
    links = re.findall(r'<li><a href="([^"]+)">', h)
    checks["related live"] = all(l == "browse.html" or (l not in srcs and os.path.exists(f"{root}/{l}")) for l in links)
    checks["related count 4-5"] = 4 <= len(links) <= 5
    e = by_slug.get(f)
    checks["index entry"] = bool(e)
    if e and m:
        checks["index title matches"] = e["title"] == m.group(1).strip()
        checks["index desc matches"] = e["description"] == (d.group(1) if d else "")
    body = re.search(r"<body>(.*)</body>", h, re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body.group(1)) if body else ""
    checks["body >= 550 words"] = len(text.split()) >= 550
    checks["no em dash"] = "—" not in h
    low = h.lower()
    ai_words = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive",
                "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry",
                "realm", "paradigm", "embark", "beacon", "testament", "game-changer",
                "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities",
                "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely",
                "symphony", "load-bearing", "moreover", "furthermore", "additionally",
                "streamline", "cutting-edge", "groundbreaking"]
    checks["no ai words"] = not [w for w in ai_words if w in low]
    checks["no moreover/furthermore"] = "moreover" not in low and "furthermore" not in low
    bad = [k for k, v in checks.items() if not v]
    print(("PASS " if not bad else "FAIL ") + f, "|", len(text.split()), "words |", len(links), "related")
    if bad:
        ok = False
        print("   failed:", bad)

print("live pages:", len([f for f in os.listdir(root) if f.endswith('.html') and f not in srcs]))
print("index entries:", len(index["pages"]))
print("browse.html mentions", open(f"{root}/browse.html", encoding="utf-8").read().count("class=\"card\""), "cards")
print("ALL OK" if ok else "PROBLEMS FOUND")
sys.exit(0 if ok else 1)
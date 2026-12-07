import json, os, re, sys

root = "content"
files = [
    "page104_dry-cleaning-dry-cleaning.html",
    "page142_pest_control-pest_control-repair.html",
    "page153_DIY-diy.html",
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
    h = open(f"{root}/{f}", encoding="utf-8").read()
    checks = {}
    checks["no blob"] = "not AI." not in h and "<li>C</li>" not in h and "<li>o</li>" not in h
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    checks["title 50-60"] = bool(m) and 50 <= len(m.group(1).strip()) <= 60
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    checks["desc 150-160"] = bool(d) and 150 <= len(d.group(1)) <= 160
    checks["one h1"] = h.count("<h1>") == 1
    checks["answer block"] = 'class="answer"' in h
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    checks["faq jsonld 4"] = False
    if scripts:
        try:
            data = json.loads(scripts[0])
            checks["faq jsonld 4"] = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) == 4
        except Exception:
            checks["faq jsonld 4"] = False
    checks["og"] = 'property="og:title"' in h and 'property="og:description"' in h
    checks["canonical"] = 'rel="canonical"' in h
    img = re.search(r'<img src="([^"]+)"', h)
    checks["image exists"] = bool(img) and os.path.exists(f"{root}/{img.group(1)}")
    links = re.findall(r'<li><a href="([^"]+)">', h)
    checks["related 4-5"] = 4 <= len(links) <= 5
    checks["related live"] = all(l == "browse.html" or (l not in srcs and os.path.exists(f"{root}/{l}")) for l in links)
    body = re.search(r"<body>(.*)</body>", h, re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body.group(1)) if body else ""
    checks["body >= 550"] = len(text.split()) >= 550
    checks["no em dash"] = "—" not in h
    low = h.lower()
    ai_words = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive",
                "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry",
                "realm", "paradigm", "embark", "beacon", "testament", "game-changer",
                "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities",
                "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely",
                "symphony", "load-bearing", "moreover", "furthermore", "additionally",
                "streamline", "cutting-edge", "groundbreaking"]
    checks["no ai words"] = not any(w in low for w in ai_words)
    e = by_slug.get(f)
    checks["index entry"] = bool(e)
    if e and m:
        checks["index title matches"] = e["title"] == m.group(1).strip()
    bad = [k for k, v in checks.items() if not v]
    print(("PASS " if not bad else "FAIL ") + f, "|", checks)
    if bad:
        ok = False
        print("   failed:", bad)

print("ALL OK" if ok else "PROBLEMS FOUND")
sys.exit(0 if ok else 1)
import json, os, re, sys

root = "content"
files = [
    "page228_sink-sink-repairs.html",
    "page288_flooring-flooring-repairs.html",
    "page188_refrigerator-refrigerator-repairs.html",
]

srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

index = json.load(open(f"{root}/search-index.json", encoding="utf-8"))
by_slug = {p["slug"]: p for p in index["pages"]}

ai_words = [
    "leverage", "robust", "seamless", "utilize", "delve", "comprehensive",
    "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry",
    "realm", "paradigm", "embark", "beacon", "testament", "game-changer",
    "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities",
    "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely",
    "symphony", "load-bearing", "moreover", "furthermore", "additionally",
    "streamline", "cutting-edge", "groundbreaking",
]


def is_blob(f):
    p = os.path.join(root, f)
    if not os.path.exists(p):
        return True
    h = open(p, encoding="utf-8", errors="ignore").read()
    return "not AI." in h or "<li>C</li>" in h


ok = True
for f in files:
    path = f"{root}/{f}"
    h = open(path, encoding="utf-8").read()
    checks = {}
    checks["no not-AI"] = "not AI." not in h
    checks["no garbled"] = "<li>C</li>" not in h and "o</li>" not in h
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    checks["title 50-60"] = bool(m) and 50 <= len(m.group(1).strip()) <= 60
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    checks["desc 150-160"] = bool(d) and 150 <= len(d.group(1)) <= 160
    checks["one H1"] = h.count("<h1>") == 1
    checks["answer block"] = 'class="answer"' in h
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    faq_ok = False
    if scripts:
        try:
            data = json.loads(scripts[0])
            faq_ok = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) == 4
        except Exception:
            faq_ok = False
    checks["faq jsonld 4"] = faq_ok
    checks["og"] = 'property="og:title"' in h and 'property="og:description"' in h
    checks["canonical"] = 'rel="canonical"' in h
    img = re.search(r'<img src="([^"]+)"', h)
    checks["image exists"] = bool(img) and os.path.exists(f"{root}/{img.group(1)}")
    links = re.findall(r'<li><a href="([^"]+)">', h)
    checks["related 4-5"] = 4 <= len(links) <= 5
    checks["related live"] = all(
        l == "browse.html" or (l not in srcs and os.path.exists(f"{root}/{l}")) for l in links
    )
    checks["related not blob"] = not any(is_blob(l) for l in links)
    body = re.search(r"<body>(.*)</body>", h, re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body.group(1)) if body else ""
    checks["body >= 550 words"] = len(text.split()) >= 550
    low = h.lower()
    checks["no em dash"] = "—" not in h
    found_ai = sorted({w for w in ai_words if w in low})
    checks["no ai words"] = not found_ai
    checks["no moreover/furthermore"] = not re.search(r"\b(moreover|furthermore)\b", low)
    checks["index entry"] = f in by_slug
    if f in by_slug and m:
        checks["index title matches"] = by_slug[f]["title"] == m.group(1).strip()
    if f in by_slug and d:
        checks["index desc matches"] = by_slug[f]["description"] == d.group(1)
    bad = [k for k, v in checks.items() if not v]
    print(("PASS " if not bad else "FAIL ") + f, "|", checks)
    if bad:
        ok = False
        print("   failed:", bad)
    if found_ai:
        print("   ai words:", found_ai)

print("ALL OK" if ok else "PROBLEMS FOUND")
sys.exit(0 if ok else 1)
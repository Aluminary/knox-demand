import os, re, json, sys

root = "content"
files = {f for f in os.listdir(root)}
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
d = json.load(open(f"{root}/search-index.json", encoding="utf-8"))
by_slug = {p["slug"]: p for p in d["pages"]}

AI = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
      "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
      "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
      "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
      "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
      "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

targets = [
    "page40_fireplace-fireplace-repairs.html",
    "page68_lighting-lighting-repairs.html",
    "page130_hearing-hearing-repairs.html",
]
ok = True
for f in targets:
    h = open(f"{root}/{f}", encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    checks = {
        "title 50-60": 50 <= len(t) <= 60,
        "desc 150-160": 150 <= len(desc) <= 160,
        "body 550+": words >= 550,
        "one H1": len(re.findall(r"<h1>", h)) == 1,
        "answer block": 'class="answer"' in h,
        "faq jsonld": "FAQPage" in h and h.count('"@type": "Question"') == 4,
        "og": 'property="og:title"' in h and 'property="og:image"' in h,
        "canonical": 'rel="canonical"' in h,
        "image exists": bool(re.search(r'src="(img-[^"]+)"', h)) and re.search(r'src="(img-[^"]+)"', h).group(1) in files,
        "no blob marker": "not AI." not in h,
        "no em dash": "—" not in h,
        "no ai words": not [w for w in AI if w in h.lower()],
        "4 FAQ blocks": h.count('class="faq"') == 4,
        "before callout": 'class="callout"' in h,
        "cta": 'class="cta"' in h and "See more home guides" in h,
        "index entry": f in by_slug and by_slug[f]["title"] == t and by_slug[f]["description"] == desc,
        "5 related live": len(re.findall(r'<li><a href="([^"]+)">', h.split('class="related"')[1].split("</div>")[0])) == 5
        and all(u in files and u not in srcs for u in re.findall(r'<li><a href="([^"]+)">', h.split('class="related"')[1].split("</div>")[0])),
        "not a redirect source": f not in srcs,
    }
    bad = [k for k, v in checks.items() if not v]
    print(f"{f}: words={words} title={len(t)} desc={len(desc)} {'OK' if not bad else 'FAIL ' + str(bad)}")
    ok = ok and not bad

browse = open(f"{root}/browse.html", encoding="utf-8").read()
print("browse cards:", browse.count('class="card"'))
print("browse has all three:", all(f in browse for f in targets))
print("ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
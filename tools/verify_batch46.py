import os, re, json, sys

root = "content"
files = [
    "page50_hvac-air-filter-replacement.html",
    "page52_hvac-vent-cleaning.html",
    "page54_hvac-heat-recovery-ventilator.html",
]
retired = {
    "page37_hvac-air-filter-replacement.html": "page50_hvac-air-filter-replacement.html",
    "page39_hvac-vent-cleaning.html": "page52_hvac-vent-cleaning.html",
    "page41_hvac-heat-recovery-ventilator.html": "page54_hvac-heat-recovery-ventilator.html",
}

srcs = {}
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        p = line.split()
        srcs[p[0].lstrip("/")] = p[1].lstrip("/")

d = json.load(open(f"{root}/search-index.json", encoding="utf-8"))
by_slug = {p["slug"]: p for p in d["pages"]}

AI = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
      "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
      "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
      "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
      "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
      "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

ok = True
for f in files:
    h = open(f"{root}/{f}", encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    rel = h.split('class="related"')[1].split("</div>")[0]
    rel_links = re.findall(r'<li><a href="([^"]+)">', rel)
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    faq_json = False
    if scripts:
        try:
            data = json.loads(scripts[0])
            faq_json = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) == 4
        except Exception:
            faq_json = False
    imgs = re.findall(r'src="(img-[^"]+)"', h)
    checks = {
        "title 50-60": 50 <= len(t) <= 60,
        "desc 150-160": 150 <= len(desc) <= 160,
        "body 550+": words >= 550,
        "one H1": len(re.findall(r"<h1>", h)) == 1,
        "answer block": 'class="answer"' in h,
        "faq jsonld 4": faq_json,
        "og": 'property="og:title"' in h and 'property="og:image"' in h,
        "canonical": 'rel="canonical"' in h,
        "image exists": bool(imgs) and imgs[0] in os.listdir(root),
        "image alt": "alt=" in h and len(re.findall(r'alt="', h)) == 1,
        "no blob marker": "not AI." not in h and "what causes it" not in h.lower(),
        "no em dash": "—" not in h,
        "no ai words": not [w for w in AI if w in h.lower()],
        "4 FAQ blocks": h.count('class="faq"') == 4,
        "before callout": 'class="callout"' in h,
        "cta": 'class="cta"' in h and "See more home guides" in h,
        "cost table": "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9,
        "index entry": f in by_slug and by_slug[f]["title"] == t and by_slug[f]["description"] == desc,
        "5 related live": len(rel_links) == 5 and all(u in os.listdir(root) and u not in srcs for u in rel_links),
        "related unique": len(rel_links) == len(set(rel_links)),
        "not a redirect source": f not in srcs,
        "no old blob pattern": "<li>h</li>" not in h.lower(),
        "not self-linked": f not in rel_links,
        "no generic closer": not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I),
    }
    bad = [k for k, v in checks.items() if not v]
    print(f"{f}: words={words} title={len(t)} desc={len(desc)} {'OK' if not bad else 'FAIL ' + str(bad)}")
    ok = ok and not bad

print("\n--- retired duplicates ---")
for src, dst in retired.items():
    in_index = src in by_slug
    in_browse = src in open(f"{root}/browse.html", encoding="utf-8").read()
    in_sitemap = src in open(f"{root}/sitemap.xml", encoding="utf-8").read()
    good = srcs.get(src) == dst and not in_index and not in_browse and not in_sitemap
    print(f"{src} -> {dst}: redirect={srcs.get(src)} index={in_index} browse={in_browse} sitemap={in_sitemap} {'OK' if good else 'FAIL'}")
    ok = ok and good

browse = open(f"{root}/browse.html", encoding="utf-8").read()
sitemap = open(f"{root}/sitemap.xml", encoding="utf-8").read()
print("\nbrowse cards:", browse.count('class="card"'))
print("sitemap urls:", sitemap.count("<url>"))
print("index entries:", len(d["pages"]))
print("browse has all three:", all(f in browse for f in files))
print("sitemap has all three:", all(f in sitemap for f in files))
print("browse/sitemap clean of retired:", all(x not in browse and x not in sitemap for x in retired))
print("live pages:", len([f for f in os.listdir(root) if f.endswith(".html") and f not in srcs]))

print("\nALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
import os, re, sys

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

files = [
    "page226_sink-sink-repair-tips.html",
    "page110_plumbing-repair-plumbing-repair-checklist.html",
    "page501-story-home-fixes-planting.html",
]
AI = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
      "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
      "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
      "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
      "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
      "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

ok = True
for f in files:
    h = open(os.path.join(root, f), encoding="utf-8").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    rel = re.findall(r'<li><a href="([^"]+)">', body)
    imgs = re.findall(r'<img src="([^"]+)"', h)
    low = h.lower()
    checks = {
        "words>=550": words >= 550,
        "title 50-60": 50 <= len(t) <= 60,
        "desc 150-160": 150 <= len(d) <= 160,
        "4 faqs": h.count('class="faq"') == 4,
        "5 related": len(rel) == 5 and len(set(rel)) == 5,
        "related exist": all((u not in srcs and os.path.exists(os.path.join(root, u))) for u in rel),
        "image exists": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0])),
        "no em dash": "—" not in h,
        "no ai words": not any(w in low for w in AI),
        "no blob": "what causes it" not in low and "<li>h</li>" not in low,
        "not redirect": f not in srcs,
        "json faq": '"@type": "FAQPage"' in h,
        "table rows>=9": h.count("<tr>") >= 9,
    }
    bad = [k for k, v in checks.items() if not v]
    print(f"{'PASS' if not bad else 'FAIL'} {f} words={words} title={len(t)} desc={len(d)} rows={h.count('<tr>')} links={len(rel)} img={imgs[0] if imgs else None}")
    if bad:
        ok = False
        print("   failed:", bad)
print("ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
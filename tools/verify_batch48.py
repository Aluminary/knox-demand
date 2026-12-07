import os, re, json, sys

root = "content"
AI = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
      "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
      "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
      "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
      "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
      "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

srcs = {}
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        p = line.split()
        srcs[p[0].lstrip("/")] = p[1].lstrip("/")

d = json.load(open(f"{root}/search-index.json", encoding="utf-8"))
by_slug = {p["slug"]: p for p in d["pages"]}
browse = open(f"{root}/browse.html", encoding="utf-8").read()
sitemap = open(f"{root}/sitemap.xml", encoding="utf-8").read()

PAGES = [
    "page130_deck-deck-repair-checklist.html",
    "page132_hearing-hearing-repair-checklist.html",
    "page250_toilet-toilet-repair-checklist.html",
]

ok = True
def check(label, cond, extra=""):
    global ok
    print(f"{'OK  ' if cond else 'FAIL'} {label}{(' ' + extra) if extra and not cond else ''}")
    ok = ok and bool(cond)

for f in PAGES:
    h = open(f"{root}/{f}", encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    rel = re.findall(r'<li><a href="([^"]+)">', h)
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    faq_json = False
    if scripts:
        try:
            data = json.loads(scripts[0])
            faq_json = data.get("@type") == "FAQPage" and len(data.get("mainEntity", [])) == 4
        except Exception:
            faq_json = False
    imgs = re.findall(r'src="(img-[^"]+)"', h)
    print(f"--- {f}")
    check("title 50-60", 50 <= len(t) <= 60, f"{len(t)}: {t}")
    check("desc 150-160", 150 <= len(desc) <= 160, str(len(desc)))
    check("body 550+", words >= 550, str(words))
    check("one H1", len(re.findall(r"<h1>", h)) == 1)
    check("answer block", 'class="answer"' in h)
    check("faq jsonld 4", faq_json)
    check("og", 'property="og:title"' in h and 'property="og:image"' in h)
    check("canonical", 'rel="canonical"' in h)
    check("image exists", bool(imgs) and imgs[0] in os.listdir(root), str(imgs))
    check("image alt one", "alt=" in h and len(re.findall(r'alt="', h)) == 1)
    check("no blob marker", "not AI." not in h and "what causes it" not in h.lower())
    check("no em dash", "\u2014" not in h)
    check("no ai words", not [w for w in AI if w in h.lower()])
    check("4 FAQ blocks", h.count('class="faq"') == 4)
    check("before callout", 'class="callout"' in h)
    check("cta", 'class="cta"' in h and "See more home guides" in h)
    check("cost table", "<table>" in h and "<th>Typical cost</th>" in h and h.count("<tr>") >= 9)
    check("5 related live", len(rel) == 5 and all(u in os.listdir(root) and u not in srcs for u in rel), str(rel))
    check("related unique", len(rel) == len(set(rel)))
    check("not a redirect source", f not in srcs)
    check("not self-linked", f not in rel)
    check("no generic closer", not re.search(r"(in conclusion|to sum up|overall,?\s+(this|it|regular)\b)", body, re.I))
    check("index entry", f in by_slug and by_slug[f]["title"] == t and by_slug[f]["description"] == desc)
    check("in browse", f in browse)
    check("in sitemap", f in sitemap)

print("\n--- counts ---")
live = [x for x in os.listdir(root) if x.endswith(".html") and x not in srcs]
blobs = [x for x in live if "what causes it" in open(f"{root}/{x}", encoding="utf-8", errors="ignore").read().lower()]
print("live:", len(live), "blobs:", len(blobs), "index:", len(d["pages"]),
      "browse cards:", browse.count('class="card"'), "sitemap urls:", sitemap.count("<url>"))
check("live 161", len(live) == 161, str(len(live)))
check("blobs zero", len(blobs) == 0, str(blobs))
check("index 161", len(d["pages"]) == 161, str(len(d["pages"])))
check("browse 161", browse.count('class="card"') == 161)
check("sitemap 161", sitemap.count("<url>") == 161)
check("index unique", len(by_slug) == len(d["pages"]))

print("\nALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
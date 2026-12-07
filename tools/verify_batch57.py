import os, re, sys
from bs4 import BeautifulSoup

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

files = [
    "page88_fabric-fabric-repair-tips.html",
    "page92_fabric-fabric-repair-checklist.html",
    "page96_fabric-fabric-repair-guide.html",
]

ok = True
for fn in files:
    p = os.path.join(root, fn)
    raw = open(p, encoding="utf-8").read()
    soup = BeautifulSoup(raw, "html.parser")
    words = len(soup.get_text(" ", strip=True).split())
    t = soup.title.get_text(" ", strip=True) if soup.title else ""
    dm = soup.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    imgs = soup.find_all("img")
    related = [a.get("href") for a in soup.select("div.related ul li a")]
    bad = []
    for u in related:
        u2 = (u or "").lstrip("/")
        if u2 in srcs or not os.path.exists(os.path.join(root, u2)):
            bad.append(u)
    checks = {
        "title_len": 50 <= len(t) <= 60,
        "desc_len": 150 <= len(d) <= 160,
        "words_550": words >= 550,
        "faqs_4": len(soup.select("div.faq")) == 4,
        "related_5_unique": len(related) == 5 and len(set(related)) == 5,
        "links_resolve": not bad,
        "img_one_exists": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", ""))),
        "table_9_rows": len(soup.find_all("tr")) >= 9,
        "no_em_dash": "\u2014" not in raw,
        "no_self_link": fn not in related,
        "one_alt": len(soup.find_all(alt=True)) == 1,
        "no_ai_word": not any(w in raw.lower() for w in AI_WORDS),
        "new_template": "qa.css" in raw and soup.find("link", rel="canonical") is not None,
        "has_answer": soup.find("div", class_="answer") is not None,
        "has_cta": soup.find("div", class_="cta") is not None,
        "no_blob": "what causes it" not in raw.lower() and "<li>C</li>" not in raw,
    }
    print(f"{fn}: {words} words | {len(related)} related | {len(soup.find_all('tr'))} rows | "
          f"title {len(t)} | desc {len(d)} | img {imgs[0].get('src') if imgs else None}")
    for k, v in checks.items():
        if not v:
            ok = False
            print("   FAIL", k, bad if k == "links_resolve" else "")
print("ALL OK" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
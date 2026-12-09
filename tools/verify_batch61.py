import os
import re
import json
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
    "page184_optical-optical-repair.html",
    "page62_lighting-lighting-repair.html",
    "page154_clothing-clothing-repair.html",
]

ok_all = True
for fn in files:
    p = os.path.join(root, fn)
    raw = open(p, encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    words = len(s.get_text(" ", strip=True).split())
    t = s.title.get_text(" ", strip=True) if s.title else ""
    dm = s.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    imgs = s.find_all("img")
    related = [a.get("href") for a in s.select("div.related ul li a")]
    can = re.findall(r'rel="canonical" href="([^"]+)"', raw)
    bad = [u for u in related
           if (u or "").lstrip("/") in srcs or not os.path.exists(os.path.join(root, (u or "").lstrip("/")))]
    checks = {
        "title_len": 50 <= len(t) <= 60,
        "desc_len": 150 <= len(d) <= 160,
        "words_550": words >= 550,
        "faqs_4": len(s.select("div.faq")) == 4,
        "related_5_unique": len(related) == 5 and len(set(related)) == 5,
        "links_resolve": not bad,
        "img_one_exists": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", ""))),
        "table_rows": 13 <= len(s.find_all("tr")) <= 20,
        "no_em_dash": "\u2014" not in raw,
        "no_self_link": fn not in related,
        "one_alt": len(s.find_all(alt=True)) == 1,
        "no_ai_word": not any(w in raw.lower() for w in AI_WORDS),
        "new_template": "qa.css" in raw and s.find("link", rel="canonical") is not None,
        "has_answer": s.find("div", class_="answer") is not None,
        "has_cta": s.find("div", class_="cta") is not None,
        "no_blob": "what causes it" not in raw.lower() and "<li>C</li>" not in raw,
        "canonical_apex": bool(can) and can[0].startswith("https://knox-demand.pages.dev/"),
        "og_image": bool(re.search(r'property="og:image" content="[^"]+"', raw)),
    }
    print(f"{fn}: {words} words | {len(related)} related | {len(s.find_all('tr'))} rows | "
          f"title {len(t)} | desc {len(d)} | can {can[0] if can else 'NONE'}")
    for k, v in checks.items():
        if not v:
            ok_all = False
            print("   FAIL", k, bad if k == "links_resolve" else "")

print()
print("search-index entries:")
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
by_slug = {p.get("slug"): p for p in idx["pages"]}
for fn in files:
    e = by_slug.get(fn)
    print(f"  {fn}: {'MISSING' if not e else e.get('title', '')[:70]}")
print("index size:", len(idx["pages"]))

print()
print("ALL OK" if ok_all else "FAILURES PRESENT")
raise SystemExit(0 if ok_all else 1)

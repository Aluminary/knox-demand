import json
import os
import re
import sys
from bs4 import BeautifulSoup

root = "content"
files = ["page40_hvac-ac-repair.html", "page56_hvac-water-heater-repair.html", "page242_toilet-toilet-repair.html"]

srcs = set()
for line in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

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
    bad = [u for u in related if (u or "").lstrip("/") not in srcs and not os.path.exists(os.path.join(root, (u or "").lstrip("/")))]
    jsonld_ok = True
    for sc in s.find_all("script", type="application/ld+json"):
        try:
            json.loads(sc.get_text())
        except Exception as e:
            jsonld_ok = False
            print("   JSON-LD error", e)
    tables = s.find_all("table")
    cost_tables = [t for t in tables if any("Typical range" in th.get_text(" ", strip=True) for th in t.find_all("th"))]
    cost_rows = len(cost_tables[0].find_all("tr")) if cost_tables else 0
    alt_count = len(s.find_all(alt=True))
    checks = {
        "title_len": 50 <= len(t) <= 60,
        "desc_len": 150 <= len(d) <= 160,
        "words_550": words >= 550,
        "faqs_4": len(s.select("div.faq")) == 4,
        "related_5_unique": len(related) == 5 and len(set(related)) == 5,
        "links_resolve": not bad,
        "img_one_exists": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", ""))),
        "table_rows": 13 <= cost_rows <= 20,
        "no_em_dash": "\u2014" not in raw,
        "no_self_link": fn not in related,
        "one_alt": alt_count == 1,
        "no_ai_word": not any(w in raw.lower() for w in AI_WORDS),
        "new_template": "qa.css" in raw and s.find("link", rel="canonical") is not None,
        "has_answer": s.find("div", class_="answer") is not None,
        "has_cta": s.find("div", class_="cta") is not None,
        "no_blob": "what causes it" not in raw.lower() and "<li>C</li>" not in raw,
        "canonical_apex": bool(can) and can[0].startswith("https://knox-demand.pages.dev/"),
        "og_image": bool(re.search(r'property="og:image" content="[^"]+"', raw)),
        "jsonld_valid": jsonld_ok,
        "one_h1": len(s.find_all("h1")) == 1,
        "h2s": len(s.find_all("h2")) >= 5,
        "imgs_exist": all(os.path.exists(os.path.join(root, i.get("src", ""))) for i in imgs),
    }
    print(f"{fn}: {words} words | {len(related)} related | {cost_rows} rows | {len(s.find_all('h2'))} h2 | "
          f"title {len(t)} | desc {len(d)} | can {can[0] if can else 'NONE'}")
    for k, v in checks.items():
        if not v:
            ok_all = False
            print("   FAIL", k, bad if k == "links_resolve" else "")

idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
by_slug = {p.get("slug"): p for p in idx["pages"]}
print("\nsearch-index entries:")
for fn in files:
    e = by_slug.get(fn)
    print(f"  {fn}: {'MISSING' if not e else e.get('title', '')[:70]}")
print("index size:", len(idx["pages"]))

print("\nALL OK" if ok_all else "\nFAILURES PRESENT")
raise SystemExit(0 if ok_all else 1)
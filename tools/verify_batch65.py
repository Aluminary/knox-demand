import os, re, json
from bs4 import BeautifulSoup

root = "content"
fn = "page102_siding-siding-repair.html"
raw = open(os.path.join(root, fn), encoding="utf-8").read()
s = BeautifulSoup(raw, "html.parser")
words = len(s.get_text(" ", strip=True).split())
t = s.title.get_text(" ", strip=True)
d = s.find("meta", attrs={"name": "description"}).get("content", "")
related = [a.get("href") for a in s.select("div.related ul li a")]
can = re.findall(r'rel="canonical" href="([^"]+)"', raw)
jsonld_ok = True
for sc in s.find_all("script", type="application/ld+json"):
    try:
        json.loads(sc.get_text())
    except Exception as e:
        jsonld_ok = False
        print("JSON-LD error", e)
tables = s.find_all("table")
cost = [x for x in tables if any("Typical range" in th.get_text(" ", strip=True) for th in x.find_all("th"))]
rows = len(cost[0].find_all("tr")) if cost else 0
bad = [u for u in related if u and not os.path.exists(os.path.join(root, u))]
checks = {
    "title_len": 50 <= len(t) <= 60,
    "desc_len": 150 <= len(d) <= 160,
    "words_550": words >= 550,
    "faqs_4": len(s.select("div.faq")) == 4,
    "related_5_unique": len(related) == 5 and len(set(related)) == 5,
    "links_resolve": not bad,
    "img_one_exists": len(s.find_all("img")) == 1 and os.path.exists(os.path.join(root, s.find("img")["src"])),
    "table_rows": 13 <= rows <= 20,
    "no_em_dash": "\u2014" not in raw,
    "no_self_link": fn not in related,
    "one_alt": len(s.find_all(alt=True)) == 1,
    "no_ai_word": not any(w in raw.lower() for w in ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal", "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm", "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving", "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting", "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover", "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]),
    "new_template": "qa.css" in raw and s.find("link", rel="canonical") is not None,
    "has_answer": s.find("div", class_="answer") is not None,
    "has_cta": s.find("div", class_="cta") is not None,
    "canonical_apex": bool(can) and can[0].startswith("https://knox-demand.pages.dev/"),
    "jsonld_valid": jsonld_ok,
}
print(f"{fn}: {words} words | {len(related)} related | {len(s.find_all('tr'))} rows | title {len(t)} | desc {len(d)}")
for k, v in checks.items():
    if not v:
        print("   FAIL", k, bad if k == "links_resolve" else "")
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
e = {p["slug"]: p for p in idx["pages"]}.get(fn)
print("index:", "MISSING" if not e else e["title"])
print("index size:", len(idx["pages"]))
print("ALL OK" if all(checks.values()) else "FAILURES PRESENT")
import os, re, json
from bs4 import BeautifulSoup

root = "content"
srcs = {l.split()[0].lstrip("/") for l in open(os.path.join(root, "_redirects"), encoding="utf-8") if l.strip() and not l.startswith("#")}
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html", "404.html"}
files = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]

AI_WORDS = ["leverage", "robust", "seamless", "utilize", "delve", "comprehensive", "pivotal",
            "meticulous", "holistic", "actionable", "impactful", "tapestry", "realm", "paradigm",
            "embark", "beacon", "testament", "game-changer", "nestled", "vibrant", "thriving",
            "showcasing", "intricate", "complexities", "ever-evolving", "enduring", "daunting",
            "synergy", "interplay", "genuinely", "symphony", "load-bearing", "moreover",
            "furthermore", "additionally", "streamline", "cutting-edge", "groundbreaking"]

passed = 0
fail_words = 0
fail_faq = 0
fail_rel = 0
fail_img = 0
fail_rows = 0
fail_meta = 0
fail_ai = 0
fail_dash = 0
fail_other = []
for fn in files:
    raw = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    words = len(s.get_text(" ", strip=True).split())
    t = s.title.get_text(" ", strip=True) if s.title else ""
    dm = s.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    rel = [a.get("href") for a in s.select("div.related ul li a")]
    imgs = s.find_all("img")
    good_words = words >= 550
    good_faq = len(s.select("div.faq")) == 4
    good_rel = len(rel) == 5 and len(set(rel)) == 5 and all((u or "").lstrip("/") not in srcs and os.path.exists(os.path.join(root, (u or "").lstrip("/"))) for u in rel)
    good_img = len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", "")))
    good_rows = len(s.find_all("tr")) >= 9
    good_meta = 50 <= len(t) <= 60 and 150 <= len(d) <= 160
    good_ai = not any(w in raw.lower() for w in AI_WORDS)
    good_dash = "\u2014" not in raw
    good_other = "qa.css" in raw and s.find("div", class_="answer") is not None and s.find("div", class_="cta") is not None and "what causes it" not in raw.lower()
    if all([good_words, good_faq, good_rel, good_img, good_rows, good_meta, good_ai, good_dash, good_other]):
        passed += 1
    else:
        if not good_words: fail_words += 1
        if not good_faq: fail_faq += 1
        if not good_rel: fail_rel += 1
        if not good_img: fail_img += 1
        if not good_rows: fail_rows += 1
        if not good_meta: fail_meta += 1
        if not good_ai: fail_ai += 1
        if not good_dash: fail_dash += 1
        if not good_other: fail_other.append(fn)

print("article pages:", len(files))
print("passing all checks:", passed)
print("fail >=550 words:", fail_words)
print("fail 4 FAQs:", fail_faq)
print("fail 5 related:", fail_rel)
print("fail image:", fail_img)
print("fail 9+ rows:", fail_rows)
print("fail title/desc meta:", fail_meta)
print("fail AI words:", fail_ai)
print("fail em dash:", fail_dash)
print("fail other:", len(fail_other))
for f in fail_other[:10]:
    print("  ", f)
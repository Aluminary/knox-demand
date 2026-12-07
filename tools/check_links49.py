import os, re
root = "content"
pages = ["page230_sink-sink-repair-checklist.html", "page136_deck-deck-repair-cost.html", "page128_hearing-hearing-repair-tips.html"]
for f in pages:
    h = open(f"{root}/{f}", encoding="utf-8").read()
    hrefs = re.findall(r'href="([^"#][^"]*)"', h)
    bad = []
    for u in hrefs:
        if u.startswith("http"):
            continue
        target = u.split("?")[0].split("#")[0]
        if target in {"", "index.html", "browse.html", "glossary.html"}:
            continue
        if not os.path.exists(f"{root}/{target}"):
            bad.append(u)
    print(f, "links:", len(hrefs), "broken:", bad)
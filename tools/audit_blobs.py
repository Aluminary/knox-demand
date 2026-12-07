import os, re

root = "content"
srcs = {l.split()[0].lstrip('/') for l in open(f"{root}/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html",
          "privacy.html"}
stories = {"page500-story-home-journey.html", "page501-story-home-fixes-planting.html"}

rows = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    desc = d.group(1).strip() if d else ""
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", body))
    if f in chrome or f in stories:
        continue
    flags = []
    if words < 550: flags.append(f"body{words}")
    if len(title) < 50 or len(title) > 60: flags.append(f"title{len(title)}")
    if len(desc) < 150 or len(desc) > 160: flags.append(f"desc{len(desc)}")
    if flags:
        rows.append((f, " ".join(flags), title, desc))

print("pages needing work:", len(rows))
for f, flags, title, desc in rows:
    print(f"{f}\n    {flags}\n    T: {title}\n    D: {desc[:160]}")
    print()
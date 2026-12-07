import os, re, json

root = "content"
srcs = {l.split()[0].lstrip('/') for l in open(f"{root}/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html"}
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
    rows.append((f, len(title), len(desc), words, title))

print("live:", len(live))
print("avg title len:", round(sum(r[1] for r in rows) / len(rows), 1))
print("avg desc len:", round(sum(r[2] for r in rows) / len(rows), 1))
print("avg body words:", round(sum(r[3] for r in rows) / len(rows), 1))
print("body<550:", sum(1 for r in rows if r[3] < 550))
print("title<50:", sum(1 for r in rows if r[1] < 50), "title>60:", sum(1 for r in rows if r[1] > 60))
print("desc<150:", sum(1 for r in rows if r[2] < 150), "desc>160:", sum(1 for r in rows if r[2] > 160))

print("\n-- duplicate word in title --")
for f, tl, dl, w, title in rows:
    m = re.match(r"^(\w+(?: \w+)?) \1\b", title, re.I)
    if m:
        print(f"{tl:3d}  {title[:110]}")

print("\n-- thinnest bodies --")
for f, tl, dl, w, title in sorted(rows, key=lambda r: r[3])[:15]:
    print(f"{w:5d}  {f}")

print("\n-- out-of-range titles/descs --")
for f, tl, dl, w, title in rows:
    if tl < 50 or tl > 60 or dl < 150 or dl > 160:
        print(f"T{tl}/D{dl} {f}")
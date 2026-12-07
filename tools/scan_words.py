import os, re
root = "content"
srcs = set()
for l in open(f"{root}/_redirects", encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
rows = []
for f in live:
    h = open(f"{root}/{f}", encoding="utf-8", errors="ignore").read()
    body = re.sub(r"<(head|style|script).*?</\1>", "", h, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", body)
    txt = txt.replace("&nbsp;", " ")
    words = len(re.findall(r"[A-Za-z0-9'][^\s]*", txt))
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    rows.append((words, f, title))
rows.sort()
print("live", len(live))
print("under550:", sum(1 for r in rows if r[0] < 550))
print("under700:", sum(1 for r in rows if r[0] < 700))
print()
for w, f, t in rows[:60]:
    print(f"{w:5d} {f[:72]} | {t[:60]}")
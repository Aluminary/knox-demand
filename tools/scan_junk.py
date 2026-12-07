import os, re

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
flags = {}
for f in live:
    h = open(f"{root}/{f}", encoding="utf-8", errors="ignore").read()
    low = h.lower()
    hits = []
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    if "..." in title or " not ai." in low:
        hits.append("title-marker")
    if "<li>e</li>" in low or re.search(r"<li>[a-z]</li>\s*<li>[a-z]</li>", low):
        hits.append("letter-list")
    if "what causes it" in low:
        hits.append("what-causes-it")
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    dl = len(d.group(1)) if d else 0
    if dl < 100:
        hits.append(f"short-desc({dl})")
    if len(h) < 4000:
        hits.append(f"tiny({len(h)})")
    if "no pro needed" in low and "how to fix" in low[:200]:
        hits.append("gen-fix-template")
    if hits:
        flags[f] = hits

print("live:", len(live))
print("flagged:", len(flags))
for f, hs in flags.items():
    print(f"{len(open(f'{root}/{f}', encoding='utf-8', errors='ignore').read()):6d}  {hs}  {f}")
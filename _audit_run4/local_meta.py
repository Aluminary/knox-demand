import re, os

for f in ["page20-toddler-bed.html", "page18-winterize.html", "page03-leaky-faucet.html", "page16-pipe.html"]:
    p = os.path.join("content", f)
    if not os.path.exists(p):
        print(f, "MISSING local")
        continue
    raw = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    md = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', raw, re.I | re.S)
    print(f, "| title_len", len(t.group(1).strip()) if t else 0, "| title", (t.group(1).strip()[:90] if t else None))
    print("   meta_len", len(md.group(1)) if md else 0, "| bytes", len(raw))
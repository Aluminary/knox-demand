import os, re, json, collections, hashlib

ROOT = "content"
pages = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in (".audit_scratch", "img2")]
    for fn in filenames:
        if fn.endswith(".html"):
            p = os.path.join(dirpath, fn)
            pages.append(p)

def read(p):
    try:
        return open(p, encoding="utf-8", errors="ignore").read()
    except Exception:
        return ""

titles, descs, bodies, imgs, urls = {}, {}, {}, {}, {}
for p in pages:
    html = read(p)
    m = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    titles[p] = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', html, re.I)
    descs[p] = m.group(1).strip() if m else ""
    # strip scripts/styles for content hashing
    txt = re.sub(r"(?s)<(script|style).*?</\1>", " ", html)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip().lower()
    bodies[p] = txt
    urls[p] = "/" + os.path.relpath(p, ROOT).replace(os.sep, "/")
    found = []
    for m in re.finditer(r'(?:src|href)="([^"]+\.(?:jpg|jpeg|png|webp|svg))"', html, re.I):
        found.append(m.group(1))
    imgs[p] = found

print(f"PAGES: {len(pages)}")

# duplicate titles
tc = collections.Counter(t.lower() for t in titles.values() if t)
print("\n=== DUPLICATE TITLES ===")
dups = {k: v for k, v in tc.items() if v > 1}
print("count:", len(dups))
for k, v in list(dups.items())[:15]:
    print(f"  [{v}x] {k[:90]}")

# near duplicate bodies
print("\n=== NEAR DUPLICATE CONTENT (sha of first 2000 chars) ===")
buck = collections.defaultdict(list)
for p, b in bodies.items():
    buck[b[:2000]].append(p)
nd = {k: v for k, v in buck.items() if len(v) > 1}
print("clusters:", len(nd), "pages involved:", sum(len(v) for v in nd.values()))
for k, v in list(nd.items())[:10]:
    print("  ", len(v), "->", [urls[x] for x in v[:4]])

# broken image refs
print("\n=== BROKEN IMAGE REFS ===")
broken = 0
for p, refs in imgs.items():
    for r in refs:
        if r.startswith(("http://", "https://", "data:")):
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(p), r.split("?")[0].split("#")[0]))
        if not os.path.exists(target):
            broken += 1
            if broken <= 25:
                print(f"  {urls[p]} -> {r}")
print("total broken refs:", broken)

# pages with no images
noimg = [urls[p] for p in pages if not imgs[p]]
print("\n=== PAGES WITH NO IMAGE ===", len(noimg))
for u in noimg[:15]:
    print("  ", u)

# sitemap vs files
smp = read(os.path.join(ROOT, "sitemap.xml"))
locs = re.findall(r"<loc>(.*?)</loc>", smp)
print("\n=== SITEMAP ===")
print("entries:", len(locs))
missing = []
for u in locs:
    path = u.replace("https://", "").replace("knox-demand.pages.dev", "").lstrip("/")
    if not os.path.exists(os.path.join(ROOT, path)):
        missing.append(u)
print("sitemap entries missing as local files:", len(missing))
for m in missing[:10]:
    print("  ", m)

# html files not in sitemap
sitemap_paths = set()
for u in locs:
    sitemap_paths.add(u.rstrip("/").split("/")[-1])
notlisted = [urls[p] for p in pages if os.path.basename(p) not in sitemap_paths and not os.path.basename(p).startswith("dummy")]
print("\nHTML not in sitemap:", len(notlisted))
for n in notlisted[:10]:
    print("  ", n)

# template-ish tells
print("\n=== PLACEHOLDER TELL TALES ===")
for pat in ["TODO", "Lorem ipsum", "coming soon", "placeholder", "Your text here"]:
    c = sum(read(p).lower().count(p.lower()) for p in pages)
    print(f"  {pat!r}: {c}")
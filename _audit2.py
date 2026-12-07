import os, re, collections

ROOT = "content"
pages = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in (".audit_scratch", "img2")]
    for fn in filenames:
        if fn.endswith(".html"):
            pages.append(os.path.join(dirpath, fn))

def read(p):
    try:
        return open(p, encoding="utf-8", errors="ignore").read()
    except Exception:
        return ""

def url(p):
    return "/" + os.path.relpath(p, ROOT).replace(os.sep, "/")

h1s, titles, bodies = {}, {}, {}
for p in pages:
    h = read(p)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    h1s[p] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1))).strip() if m else ""
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    titles[p] = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", h)
    t = re.sub(r"<[^>]+>", " ", t)
    bodies[p] = re.sub(r"\s+", " ", t).strip().lower()

print("pages:", len(pages))
print("distinct H1:", len(set(h1s.values())))
print("distinct titles:", len(set(titles.values())))

# cluster by h1 (same heading = same topic)
c = collections.Counter(h1s.values())
print("\nH1 clusters >1:", sum(1 for v in c.values() if v > 1), "pages:", sum(v for v in c.values() if v > 1))
for k, v in c.most_common(12):
    if v > 1:
        print(f"  [{v}x] {k[:95]}")

# pages with '30 minutes' template titles
tmpl = [p for p in pages if "30 minutes" in titles[p].lower()]
print("\n'30 minutes' template-titled pages:", len(tmpl))
for p in tmpl[:8]:
    print("   ", url(p), "|", titles[p][:80])

# sitemap fix
smp = read(os.path.join(ROOT, "sitemap.xml"))
locs = re.findall(r"<loc>(.*?)</loc>", smp)
sitemap_paths = set()
for u in locs:
    tail = u.split("knox-demand.pages.dev")[-1].strip("/")
    sitemap_paths.add(tail or "index.html")
missing = [u for u in locs if not os.path.exists(os.path.join(ROOT, u.split("knox-demand.pages.dev")[-1].strip("/") or "index.html"))]
print("\nsitemap entries:", len(locs), "missing files:", len(missing))
for m in missing[:8]:
    print("   ", m)

notlisted = []
for p in pages:
    u = url(p).lstrip("/")
    if u == "index.html":
        u = ""
    if u not in sitemap_paths and not os.path.basename(p).startswith(("live_", "dummy")):
        notlisted.append(url(p))
print("pages not in sitemap:", len(notlisted))
for n in notlisted[:15]:
    print("   ", n)

# meta description lengths
import statistics
lens = [len(re.search(r'name="description" content="([^"]*)"', read(p), re.I).group(1)) for p in pages if re.search(r'name="description" content="([^"]*)"', read(p), re.I)]
print("\nmeta desc: pages with desc", len(lens), "avg", int(statistics.mean(lens)) if lens else 0, "min", min(lens) if lens else 0, "max", max(lens) if lens else 0)

# word count spread
wc = []
for p in pages:
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", read(p))
    wc.append(len(re.sub(r"<[^>]+>", " ", t).split()))
print("word counts: min", min(wc), "median", int(statistics.median(wc)), "max", max(wc))
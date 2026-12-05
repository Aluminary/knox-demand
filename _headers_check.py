import csv, os, re, urllib.request, urllib.error, http.client
from urllib.parse import urlsplit

BASE = "5cd66aa1.knox-demand.pages.dev"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
print("rows:", len(rows))
print("final values sample:")
for r in rows[:8]:
    print(" ", r["slug"], "->", r["final"], "| status", r["status"])
ext = {r["final"] for r in rows if r["final"]}
print("unique finals:", len(ext))
print("finals with .html:", sum(1 for f in ext if f.endswith(".html")))
print("finals without .html:", sum(1 for f in ext if not f.endswith(".html")))

# raw HEAD without redirect following, via http.client
def head(path):
    conn = http.client.HTTPSConnection(BASE, timeout=20)
    conn.request("HEAD", path)
    resp = conn.getresponse()
    hdrs = dict(resp.getheaders())
    conn.close()
    return resp.status, hdrs.get("Location"), hdrs.get("x-robots-tag")

print("\ninitial status of .html vs extensionless (10 each):")
for r in rows[:10]:
    slug = r["slug"]
    s1, loc1, nr1 = head("/" + slug)
    s2, loc2, nr2 = head("/" + slug[:-5] if slug.endswith(".html") else "/" + slug)
    print(f"  {slug}: .html {s1} -> {loc1} | ext {s2} -> {loc2} | noindex={bool(nr1)}")

print("\nnoindex check:")
for p in ["/", "/page01-afford", "/page01-afford.html", "/sitemap.xml", "/robots.txt", "/nonexistent-xyz-123.html"]:
    s, loc, nr = head(p)
    print(f"  {p}: {s} noindex={nr}")

print("\nlive homepage vs fallback:")
def get(path):
    req = urllib.request.Request("https://" + BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    r = urllib.request.urlopen(req, timeout=25)
    return r.read()

hb = get("/")
fb = get("/nonexistent-xyz-123.html")
print(" homepage len:", len(hb), "fallback len:", len(fb), "identical:", hb == fb)
print(" homepage title:", re.search(rb"<title>(.*?)</title>", hb, re.S | re.I).group(1)[:120])
print(" homepage h1:", re.findall(rb"<h1[^>]*>(.*?)</h1>", hb, re.S | re.I)[:1])

print("\npage01 head around description:")
h = get("/page01-afford").decode("utf-8", "replace")
i = h.lower().find("description")
print(h[max(0, i-300):i+500])
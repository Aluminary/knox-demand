import csv, json, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OTHER = "https://e70725fe.knox-demand.pages.dev"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)

def sig(html):
    t = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    d = re.search(r'<meta name="description" content="(.*?)"', html, re.S | re.I)
    return (t.group(1).strip() if t else None), (d.group(1).strip() if d else None)

for base in (BASE, OTHER):
    try:
        st, html, hdr = get(base + "/page01-afford.html")
        t, d = sig(html)
        print(base, "status", st, "len", len(html))
        print("  title:", t)
        print("  meta:", (d[:120] + "...") if d and len(d) > 120 else d)
        print("  x-robots:", hdr.get("x-robots-tag"))
        print("  canonical:", re.findall(r'<link[^>]*canonical[^>]*>', html, re.I)[:1])
    except Exception as e:
        print(base, "ERR", e)

rows = list(csv.DictReader(open("/c/Users/Nathans first comput/knox/SEO_AUDIT_2026-12-05_1510.csv", encoding="utf-8-sig")))
print("\nCSV rows:", len(rows))
for r in rows[:3]:
    print(r["page"], r["http"], repr(r["title"])[:70], "meta", r["meta_len"], "soft", r["soft404"], "canon", r["canonical"], "robots", r["x_robots"])
print("\nFAIL rows:")
for r in rows:
    if r["status"].startswith("FAIL"):
        print(r["page"], "|", r["status"], "| meta", r["meta_len"], "| bytes", r["bytes"])

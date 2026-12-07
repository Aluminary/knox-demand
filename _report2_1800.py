import csv, re, json, collections, requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261206_final.csv", encoding="utf-8-sig")))
print("TOTAL", len(rows))
ok = [r for r in rows if r["status"] == "OK"]
print("OK", len(ok), "ISSUES", len(rows) - len(ok))

print("\n--- issue matrix ---")
cnt = collections.Counter()
for r in rows:
    for part in r["status"].split("; "):
        if part and part != "OK":
            cnt[part] += 1
for k, v in cnt.most_common():
    print(f"{v:>4}  {k}")

print("\n--- pages with malformed JSON-LD host ---")
for r in rows:
    if "malformed JSON-LD host" in r["status"]:
        print(f"{r['path']:<40} {r['title'][:60]}")

print("\n--- pages missing meta ---")
for r in rows:
    if "no meta description" in r["status"]:
        print(f"{r['path']:<40} {r['title'][:60]}")

print("\n--- title issues ---")
for r in rows:
    if "title" in r["status"].lower():
        print(f"{r['path']:<40} len={r['title_len']} | {r['title'][:80]}")

print("\n--- not in search-index / soft404 / noH1 ---")
for r in rows:
    if "not in search-index" in r["status"] or "soft 404" in r["status"] or "no H1" in r["status"]:
        print(f"{r['path']:<40} | {r['status']}")

print("\n--- canonical of a few pages ---")
for p in ["/", "/page01-afford", "/page19-bed-bug-bites"]:
    h = requests.get(BASE + p, headers=UA, timeout=30).text
    c = re.search(r'<link rel="canonical" href="([^"]+)"', h, re.I)
    print(p, "->", c.group(1) if c else "NONE")

print("\n--- homepage footer links to about/glossary/privacy ---")
h = requests.get(BASE + "/", headers=UA, timeout=30).text
for name in ["about", "glossary", "privacy", "search", "browse"]:
    print(name, "href present:", bool(re.search(r'href="[^"]*/?%s\.?html?"' % name, h, re.I)))
links = set(re.findall(r'href="(/[^"#]*)"', h))
print("total internal links:", len(links))
print("sample:", sorted(links)[:25])
print("has /about:", "/about" in links, "has /glossary:", "/glossary" in links, "has /privacy:", "/privacy" in links)

print("\n--- page01 meta tags ---")
h = requests.get(BASE + "/page01-afford", headers=UA, timeout=30).text
print([m[:160] for m in re.findall(r"<meta[^>]*>", h, re.I) if "description" in m.lower()])
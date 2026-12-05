import csv, json, re
from collections import Counter

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]
print("real incl home:", len(real), "home path:", [r["path"] for r in real if r["path"] == "index.html"])

home = next(r for r in real if r["path"] == "index.html")
print("\nhome title:", home["title"])
print("home jsonld:", home["jsonld"], home["jsonld_valid"], home["types"])
print("home h1:", home["h1"][:120])

faq_only = [r["path"] for r in real if "FAQPage" in r["types"] and "Article" not in r["types"]]
print("\nFAQPage-only pages:", len(faq_only))
print(faq_only[:20])
print("\nFAQPage+Article pages:", sum(1 for r in real if "FAQPage" in r["types"] and "Article" in r["types"]))

print("\n-- home schema blocks --")
import urllib.request
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
print("blocks:", len(blocks))
for b in blocks:
    try:
        o = json.loads(b.strip())
        print(" type:", o.get("@type"), "| keys:", list(o)[:8])
    except Exception as e:
        print(" parse err", e)
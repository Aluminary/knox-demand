import requests, json, csv, os
BASE = "https://5cd66aa1.knox-demand.pages.dev"
os.chdir(r"C:\Users\Nathans first comput\knox")

r = requests.get(BASE + "/search-index.json", timeout=30)
print("SI:", r.status_code, len(r.content))
live_si = json.loads(r.text)["pages"]
live_slugs = {p["slug"] for p in live_si}
print("live SI pages:", len(live_slugs))

rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))
crawled = {(x["path"].lstrip("/") or "index.html") for x in rows}
print("crawled:", len(crawled))
print("live SI not crawled:", sorted(live_slugs - crawled))
print("crawled not live SI:", sorted(crawled - live_slugs))

for p in ["/about.html", "/browse.html", "/glossary.html", "/privacy.html", "/terms.html", "/sitemap.xml", "/robots.txt"]:
    rr = requests.get(BASE + p, timeout=20, allow_redirects=True)
    body = rr.text[:200].replace("\n", " ")
    print(p, rr.status_code, len(rr.content), "|", body[:120])

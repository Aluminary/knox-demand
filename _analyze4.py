import csv, json, re, urllib.request, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}
def get(p):
    r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=30)
    return r.read().decode("utf-8", "replace")

rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
print("total:", len(rows))

# meta tag pattern
valid = malformed = none = 0
bad_slugs = []
for r in rows:
    h = get(r["slug"])
    if re.search(r'<meta\s+name="description"', h, re.I): valid += 1
    elif re.search(r'name="description"\s+content=', h, re.I):
        malformed += 1; bad_slugs.append(r["slug"])
    else: none += 1
print("valid meta:", valid, "malformed (no <meta):", malformed, "absent:", none)
print("malformed slugs:", bad_slugs)

# SI description fill rate
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
print("\nSI entries:", len(si))
print("SI empty description:", sum(1 for p in si if not (p.get("description") or "").strip()))
print("SI title empty:", sum(1 for p in si if not (p.get("title") or "").strip()))
print("SI body_keywords empty:", sum(1 for p in si if not p.get("body_keywords")))

# JSON-LD field completeness
fields = collections.Counter()
no_date = []
no_headline = []
for r in rows:
    h = get(r["slug"])
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I):
        try: j = json.loads(b)
        except: continue
        if not isinstance(j, dict): continue
        t = j.get("@type")
        if t == "Article":
            for k in ["headline", "description", "author", "publisher", "datePublished", "image", "url"]:
                if j.get(k): fields[k] += 1
            if not j.get("datePublished"): no_date.append(r["slug"])
            if not j.get("headline"): no_headline.append(r["slug"])
print("\nArticle field counts:", dict(fields))
print("Articles without datePublished:", len(no_date), no_date[:10])
print("Articles without headline:", len(no_headline))

# robots / noindex
print("\nnoindex pages:", sum(1 for r in rows if re.search(r'name="robots"[^>]*noindex', get(r["slug"]), re.I)))

# sitemap / robots live
for p in ["sitemap.xml", "robots.txt"]:
    try:
        h = get(p)
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        print(f"/{p}: {len(h)} bytes, title={t.group(1).strip() if t else None}, is_xml={h.lstrip().startswith('<?xml')}")
    except Exception as e:
        print("/", p, "ERR", e)
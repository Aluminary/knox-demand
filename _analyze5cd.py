import csv, json, os, re
from collections import Counter
os.chdir(r"C:\Users\Nathans first comput\knox")

rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))
print("rows:", len(rows))
print("http:", Counter(r["http"] for r in rows))
print("ld_valid:", Counter(r["ld_valid"] for r in rows))
print("ld_bad:", Counter(r["ld_bad"] for r in rows))
print("h1_count:", Counter(r["h1_count"] for r in rows))

# schema type distribution
types = Counter()
for r in rows:
    for t in [x.strip() for x in r["ld_types"].split(",") if x.strip()]:
        types[t] += 1
print("\nschema types:", types.most_common(20))

# title/meta lengths
tl = [len(r["title"]) for r in rows if r["title"]]
ml = [len(r["meta"]) for r in rows if r["meta"]]
print("\ntitles:", len(tl), "min", min(tl), "max", max(tl), "median", sorted(tl)[len(tl)//2])
print("meta present:", len(ml), "min", min(ml), "max", max(ml))
print("meta 150-160:", sum(1 for x in ml if 150 <= x <= 160))
print("meta <120:", sum(1 for x in ml if x < 120))
print("meta >160:", sum(1 for x in ml if x > 160))

# duplicate titles
tc = Counter(r["title"] for r in rows if r["title"])
dups = {t: n for t, n in tc.items() if n > 1}
print("\nduplicate titles:", len(dups), "pages:", sum(dups.values()))
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:10]:
    print(" ", n, t[:100])

# missing meta pages
print("\nmissing meta:")
for r in rows:
    if not r["meta"]:
        print(" ", r["path"], "|", r["title"][:90])

# no H1
print("\nno H1:")
for r in rows:
    if r["h1_count"] == 0:
        print(" ", r["path"], "|", r["title"][:90])

# schema invalid
print("\ninvalid JSON-LD blocks:")
for r in rows:
    if r["ld_bad"]:
        print(" ", r["path"], r["ld_bad"])

# search-index compare
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
print("\nSI pages:", len(si_slugs))
crawled = {r["path"].lstrip("/") for r in rows}
print("crawled unique:", len(crawled))
print("in crawl not SI:", sorted(crawled - si_slugs))
print("in SI not crawl:", sorted(si_slugs - crawled))

# duplicate SI slugs
print("duplicate SI slugs:", len(si) - len(si_slugs))

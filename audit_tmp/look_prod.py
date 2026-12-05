import csv, re

rows = list(csv.DictReader(open("audit_tmp/audit_prod.csv", encoding="utf-8")))
print("rows:", len(rows))
print("\n-- page01-21 --")
for r in rows:
    m = re.match(r"page(\d+)-", r["slug"])
    if m and int(m.group(1)) <= 21:
        print(f'{r["slug"]:35} | {r["title"][:80]} | H1:{r["h1"][:60]} | ld:{r["ld_types"]} | canon:{r["canonical"][:60]}')

print("\n-- titles starting with 2 digits --")
num = [r for r in rows if re.match(r"^\d{2}\s", r["title"])]
print("count:", len(num))
for r in num[:10]:
    print(" ", r["slug"], "|", r["title"])

print("\n-- title prefix counts --")
from collections import Counter
print(Counter(r["title"].split("|")[0].strip()[:20] for r in rows).most_common(10))

print("\n-- ld types --")
print(Counter(r["ld_types"] for r in rows))

print("\n-- pages with Article schema --")
print([r["slug"] for r in rows if "Article" in r["ld_types"]][:20])
print("count:", sum(1 for r in rows if "Article" in r["ld_types"]))
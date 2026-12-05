import csv, json
rows=list(csv.DictReader(open("_cron_audit.csv", encoding="utf-8")))
print("rows", len(rows))
# types parse
def types(r):
    try: return json.loads(r["types"].replace("'", '"'))
    except: return []
print("\n-- FAQPage pages --")
for r in rows:
    if "FAQPage" in types(r): print(r["slug"], "| title len", len(r["title"]), "| meta len", r["meta_len"], "| types", types(r))
print("\n-- pages with 2 ld --", [r["slug"] for r in rows if r["ld"]=="2"])
print("\n-- top title lengths --")
import collections
print(collections.Counter(len(r["title"]) for r in rows).most_common(10))
print("\n-- longest titles --")
for r in sorted(rows, key=lambda r: -len(r["title"]))[:8]:
    print(len(r["title"]), r["slug"], r["title"][:120])
print("\n-- shortest titles --")
for r in sorted(rows, key=lambda r: len(r["title"]))[:8]:
    print(len(r["title"]), r["slug"], r["title"][:120])
print("\n-- pages with meta 150-160 --")
for r in rows:
    if 150 <= int(r["meta_len"] or 0) <= 160: print(r["slug"], r["meta_len"], r["title"][:80])
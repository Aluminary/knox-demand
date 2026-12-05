import csv, json, re, collections

rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si_by = {p["slug"]: p for p in si}

print("=== 15 malformed meta pages ===")
for r in rows:
    if int(r["meta_len"] or 0) == 0:
        print(f'{r["slug"]:45} | {r["status"]} | {r["title"][:70]} | h1={r["h1_count"]} | ld={r["ld_blocks"]}')

print("\n=== 19 schema url-bug pages ===")
for r in rows:
    if r["urlbug"] == "True":
        print(f'{r["slug"]:45} | {r["status"]} | ld={r["ld_blocks"]}/{r["ld_valid"]} types={r["types"]}')

print("\n=== 3 pages not in SI ===")
live = {r["slug"] for r in rows}
for s in sorted(live - set(si_by)):
    print(s, "| in SI:", False)

print("\n=== SI with description but empty? count ===")
print("SI non-empty desc:", sum(1 for p in si if (p.get("description") or "").strip()))
print("SI non-empty desc slugs:", [p["slug"] for p in si if (p.get("description") or "").strip()][:25])

print("\n=== title pattern groups ===")
def is_generic(t):
    return bool(re.match(r"^Home [A-Za-z0-9 &\-]+(Repair|Maintenance|Improvement|Diy|DIY) — Knox Demand Guide$", t))
gen = [r for r in rows if is_generic(r["title"])]
print("generic-pattern titles:", len(gen))
print("unique titles:", len({r["title"] for r in rows}))
print("\nnon-generic (question-like) pages:")
for r in rows:
    if not is_generic(r["title"]):
        print(f'  {r["slug"]:45} | {r["title"][:90]}')

print("\n=== H1 sample ===")
for s in ["index.html", "page23_hvac-furnace-repair.html", "page100_home-repair-home-repairs.html", "page19-bed-bug-bites.html"]:
    r = next((x for x in rows if x["slug"] == s), None)
    if r: print(f'{s:45} | H1: {r["h1"][:110]}')

print("\n=== meta length buckets ===")
b = collections.Counter()
for r in rows:
    n = int(r["meta_len"] or 0)
    b["none" if n == 0 else "<120" if n < 120 else "120-149" if n < 150 else "150-160" if n <= 160 else ">160"] += 1
print(dict(b))
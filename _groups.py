import csv, json, re, collections

rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si_by = {p["slug"]: p for p in si}

by_title = collections.defaultdict(list)
for r in rows:
    by_title[r["title"]].append(r["slug"])
sizes = collections.Counter(len(v) for v in by_title.values() if len(v) > 1)
print("dup group size distribution:", dict(sorted(sizes.items(), reverse=True)))
print("groups:", sum(1 for v in by_title.values() if len(v) > 1))
print("pages in dup groups:", sum(len(v) for v in by_title.values() if len(v) > 1))

print("\ngroups >= 20:")
for t, v in sorted(by_title.items(), key=lambda x: -len(x[1])):
    if len(v) >= 20:
        print(f"  {len(v):3} | {t[:85]} | e.g. {v[0]}, {v[1]}")

print("\nSI title mismatches live:")
for p in si:
    r = next((x for x in rows if x["slug"] == p["slug"]), None)
    if r and p["title"] != r["title"]:
        print(" ", p["slug"])
        print("   SI:", p["title"])
        print("   live:", r["title"])

print("\nmeta 150-160 pages:", [(r["slug"], r["meta_len"]) for r in rows if 150 <= int(r["meta_len"] or 0) <= 160])
print("meta <120 count:", sum(1 for r in rows if int(r["meta_len"] or 0) < 120))

print("\nH1 != title count:", sum(1 for r in rows if r["h1"] and r["h1"] != r["title"]))
for r in rows:
    if r["h1"] and r["h1"] != r["title"]:
        print("  ", r["slug"], "|", r["title"][:60], "||", r["h1"][:60])
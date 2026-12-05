import csv, re

prev = list(csv.DictReader(open("audit_tmp/audit_live.csv", encoding="utf-8")))
prod = list(csv.DictReader(open("audit_tmp/audit_prod.csv", encoding="utf-8")))

print("== 5cd66aa1 missing meta rows ==")
for r in prev:
    if not r["meta"]:
        print(f'| {r["slug"]} | {r["status"]} | {r["title"]} | {r["h1"]} | MISSING | {r["ld_types"]} | FAIL: no meta |')

print("\n== production no canonical ==")
for r in prod:
    if not r["canonical"]:
        print(r["slug"], "|", r["title"], "|", r["ld_types"])

print("\n== production first 12 stubs ==")
n = 0
for r in prod:
    if re.match(r"^\d{1,2}\s", r["title"]):
        print(f'| {r["slug"]} | {r["status"]} | {r["title"]} | {r["h1"]} | Yes ({len(r["meta"])}) | {r["ld_types"]} | WARN: placeholder title |')
        n += 1
        if n >= 12:
            break

print("\n== production >60 titles ==")
for r in prod:
    if len(r["title"]) > 60:
        print(len(r["title"]), r["slug"], "|", r["title"])

print("\n== preview 2 ld page ==")
for r in prev:
    if r["ld_blocks"] == "2":
        print(r["slug"], r["ld_types"], r["title"])
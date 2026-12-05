import csv, re
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
core = []
for r in rows:
    if r["fallback"] == "True":
        continue
    m = re.match(r"^page(\d+)[_-]", r["path"])
    if m and 1 <= int(m.group(1)) <= 18 and int(m.group(1)) != 8:
        core.append(r)
for r in sorted(core, key=lambda x: int(re.match(r"^page(\d+)", x["path"]).group(1))):
    print(r["path"], r["desc_len"], "OK" if len(r["desc"]) >= 40 else "MISSING")
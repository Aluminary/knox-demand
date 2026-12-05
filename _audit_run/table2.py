import csv

rows = list(csv.DictReader(open("_audit_run/audit_full.csv", encoding="utf-8")))
by = {r["Page"]: r for r in rows}

first = [by["index.html"]]
for n in range(1, 25):
    for r in rows:
        if r["Page"].startswith(f"page{n:02d}-"):
            first.append(r)
            break

print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in first[:22]:
    t = r["Title"].replace("|", "\\|")[:60]
    h = r["H1"].replace("|", "\\|")[:42].replace("\n", " ")
    print(f"| {r['Page']} | {r['HTTP']} | {t} | {h} | {r['Meta']} | {r['Schema']} | {r['Status']} |")
print("\ntotal rows:", len(rows))
import csv, json

rows = list(csv.DictReader(open("_audit_run/audit_full.csv", encoding="utf-8")))
by = {r["Page"]: r for r in rows}

keys = ["index.html"] + [f"page{i:02d}-" + s for i, s in [
    (1, "afford"), (2, "preapproval"), (3, "leaky-faucet"), (4, "hvac-filter"),
    (5, "unclog-sink"), (6, "electrical"), (7, "toilet"), (8, "hvac-system"),
    (9, "roof-gut"), (10, "lawn"), (11, "pests"), (12, "safety"), (13, "paint"),
    (14, "checklist"), (15, "pipe"), (16, "bathroom-sink"), (17, "bed-bug-bites"),
    (18, "toddler-bed"), (19, "mattress"), (20, "garden-bed"), (21, "winterize"),
]] if f"page{i:02d}-{s}" in by for i, s in []]

# simpler: explicit list of first pages that exist
first = []
for n in range(1, 25):
    for r in rows:
        if r["Page"].startswith(f"page{n:02d}-"):
            first.append(r); break
first = [by["index.html"]] + first[:21]

print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in first:
    t = r["Title"].replace("|", "\\|")[:62]
    h = r["H1"].replace("|", "\\|")[:45].replace("\n", " ")
    m = r["Meta"]
    if m == "NONE": m = "NONE"
    print(f"| {r['Page']} | {r['HTTP']} | {t} | {h} | {m} | {r['Schema']} | {r['Status']} |")
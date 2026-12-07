import json

rows = json.load(open("_audit_5cd66aa1_20261206_1820.json", encoding="utf-8"))
for r in rows[:3] + [x for x in rows if x.get("path") in ("page01-afford.html", "page19-bed-bug-bites.html", "page08-electrical.html")][:3]:
    print(json.dumps(r, ensure_ascii=False, indent=1)[:1200])
    print("---")
print("paths:", len(rows), rows[0]["path"], rows[-1]["path"])
print("keys:", sorted(rows[0].keys()))

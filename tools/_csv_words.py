import csv

rows = list(csv.DictReader(open("tools/site_audit.csv", encoding="utf-8", errors="ignore")))
print("audited rows:", len(rows))
words = [int(r["words"]) for r in rows if r.get("words", "").isdigit()]
print("min/max/median:", min(words), max(words), sorted(words)[len(words)//2])

thin = sorted([(int(r["words"]), r["file"]) for r in rows if r.get("words", "").isdigit() and int(r["words"]) < 550])
print("\n<550:", len(thin))
for w, f in thin[:40]:
    print(w, f)

print("\n--- flagged low words 550-700 ---")
mid = sorted([(int(r["words"]), r["file"]) for r in rows if r.get("words", "").isdigit() and 550 <= int(r["words"]) < 700])
for w, f in mid[:20]:
    print(w, f)
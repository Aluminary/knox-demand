import csv, os
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
soft = [r for r in rows if r["Status"] == "SOFT404"]
print("soft404:", len(soft))
print("soft404 byte sizes:", Counter(r["Bytes"] for r in soft).most_common(5))
print("soft404 by location:", Counter("content/" if r["Page"].startswith("content/") else "root" for r in soft))
print("soft404 root examples:", [r["Page"] for r in soft if not r["Page"].startswith("content/")][:15])
print("soft404 content examples:", [r["Page"] for r in soft if r["Page"].startswith("content/")][:10])

print("\nroot html count:", len([f for f in os.listdir(".") if f.endswith(".html")]))
print("content html count:", len([f for f in os.listdir("content") if f.endswith(".html")]))
print("root search.html exists:", os.path.exists("search.html"))
print("content search.html exists:", os.path.exists("content/search.html"))

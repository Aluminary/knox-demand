import csv, json
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
print("rows", len(rows))
print("\nby location:")
print(Counter("content/" if r["Page"].startswith("content/") else "root" for r in rows))
print("\nstatus by location:")
print(Counter((("content/" if r["Page"].startswith("content/") else "root"), r["Status"]) for r in rows))

print("\n--- content/page01-afford.html ---")
print([r for r in rows if r["Page"] == "content/page01-afford.html"][:1])
print("\n--- root page100_exterior ---")
print([r for r in rows if r["Page"] == "page100_exterior-exterior-repair-cost.html"][:1])
print("\n--- root about.html ---")
print([r for r in rows if r["Page"] == "about.html"][:1])
print("\n--- content/search.html ---")
print([r for r in rows if r["Page"] == "content/search.html"][:1])
print("\n--- root search.html ---")
print([r for r in rows if r["Page"] == "search.html"][:1])
print("\n--- index.html ---")
print([r for r in rows if r["Page"] == "index.html"][:1])

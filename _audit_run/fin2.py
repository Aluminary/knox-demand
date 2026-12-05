import json, csv, collections

s2 = json.load(open("_audit_run/schema2.json"))
faq_bad = [r["slug"] for r in s2 if r["faq"] and r["faq_bad"]]
print("FAQ blocks with no mainEntity (pages):", len(faq_bad))
print(faq_bad)

ok_art = [r["slug"] for r in s2 if r["article"] and r["article_date"] and r["article_img"]]
print("\nfully-formed Article pages:", ok_art)
print("Articles with datePublished:", sum(1 for r in s2 if r["article_date"]))
print("Articles with image:", sum(1 for r in s2 if r["article_img"]))

rows = list(csv.DictReader(open("_audit_run/audit_table.csv", encoding="utf-8")))
print("\nCSV rows:", len(rows))
print("CSV header:", list(rows[0].keys()))
print("sample:", rows[0])
print("status values:", collections.Counter(r["Status"] for r in rows))
print("schema values:", collections.Counter(r["Schema"] for r in rows).most_common(6))
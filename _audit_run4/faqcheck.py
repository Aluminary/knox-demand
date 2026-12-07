import csv

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
faq = [r["page"] for r in rows if "FAQPage" in r["ld_types"] and r["ld_types"] == "FAQPage"]
print("FAQPage-only pages:", len(faq))
print(faq)
print()
for r in rows:
    if r["page"] in ("page04-hvac-filter.html", "page18-", "page19-"):
        print(r["page"], r["meta_len"], r["ld_types"], r["h1_count"])
print()
print("page04:", [(r["page"], r["meta_len"], r["ld_types"]) for r in rows if r["page"].startswith("page04")])
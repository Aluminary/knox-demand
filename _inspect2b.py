import csv, json, os, re
os.chdir(r"C:\Users\Nathans first comput\knox")

s = open("sitemap.xml", encoding="utf-8", errors="replace").read()
urls = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", s)
print("sitemap urls:", len(urls))
print("sitemap first:", urls[:3])
print("sitemap last:", urls[-3:])

for fn in ["_audit_5cd66aa1.csv", "_audit_prod_full.csv"]:
    try:
        rows = list(csv.DictReader(open(fn, encoding="utf-8-sig")))
        print("\n", fn, "rows:", len(rows))
        print(" cols:", list(rows[0].keys()) if rows else None)
        print(" first:", rows[0] if rows else None)
    except Exception as e:
        print(fn, "ERR", e)

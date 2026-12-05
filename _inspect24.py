import csv, os
from collections import Counter

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
print("rows", len(rows))
print("FinalURL ends .html:", sum(1 for r in rows if (r.get("FinalURL") or "").endswith(".html")))
print("FinalURL empty:", sum(1 for r in rows if not r.get("FinalURL")))
print("sample finals:", [(r["Page"], r["FinalURL"]) for r in rows[:5]])
# check 308? CSV only has final status 200; no initial status. Fine.
import csv, collections, re
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
ml=[len(r["meta"]) for r in rows if r["meta"]]
print("meta len <150:", sum(1 for x in ml if x<150), "150-160:", sum(1 for x in ml if 150<=x<=160), ">160:", sum(1 for x in ml if x>160))
print("meta len min/max", min(ml), max(ml))
print("title len <50:", sum(1 for r in rows if len(r["title"])<50), "50-60:", sum(1 for r in rows if 50<=len(r["title"])<=60), ">60:", sum(1 for r in rows if len(r["title"])>60))

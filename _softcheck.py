import csv, os
os.chdir(r"C:\Users\Nathans first comput\knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig")))
home_title = "Knox Demand | Every Homeowner Question, Answered"
home_h1 = "Every Homeowner Question, Answered — in Plain English."
hits = [r for r in rows if r["title"] == home_title or r["h1"] == home_h1]
print("home-signature hits:", len(hits))
for r in hits:
    print(r["path"], "|", r["title"], "|", r["h1"][:80])
print("\nroot/index rows:")
for r in rows:
    if r["path"] in ("/", "/index.html"):
        print(r["path"], "|", r["title"], "|", r["h1"][:80], "|", r["schema"])

import csv, os, re

audit = {}
for r in csv.DictReader(open("tools/site_audit.csv", encoding="utf-8", errors="ignore")):
    audit[os.path.basename(r["file"])] = r

s = open("content/sitemap.xml", encoding="utf-8").read()
locs = [os.path.basename(u) for u in re.findall(r"<loc>(.*?)</loc>", s) if u.endswith(".html")]

missing = []
live_thin = []
live_ok = []
for f in locs:
    if f == "404.html":
        continue
    if f not in audit:
        missing.append(f)
        continue
    w = int(audit[f]["words"])
    (live_thin if w < 550 else live_ok).append((w, f))

live_thin.sort()
print("sitemap pages:", len(locs) - 1)
print("not in audit csv:", len(missing), missing[:10])
print("live thin (<550):", len(live_thin))
for w, f in live_thin:
    print(f"  {w:4d}  {f}")
print("\nlive >=550:", len(live_ok))
print("lowest live:", live_ok[:6])
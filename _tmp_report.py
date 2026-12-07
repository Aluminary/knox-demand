import csv, json

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]
print("total", len(rows), "problems", len(probs))
print()
for r in probs:
    print(f"{r['path']:<48} {r['http']:>3} | title={r['title_len']:>3} meta={r['meta_len']:>3} H1={r['h1_count']} LD={r['ld_valid']}/{r['ld_bad']} | {r['status']}")
print()
# distribution of issue types
from collections import Counter
c = Counter()
for r in probs:
    for i in r["status"].split("; "):
        c[i.split(" (")[0]] += 1
print(c)
print()
print("--- homepage snippet ---")
print(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig").readline())
h = [r for r in rows if r["path"] == "/"][0]
print({k: h[k] for k in ("title", "meta", "h1", "ld_valid", "ld_bad", "ld_types", "canonical", "x_robots")})
print()
# check malformed host raw on a page
import subprocess, re
subprocess.run(["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev/page12-pests", "-o", "_tmp_check/p12.html"], check=True)
raw = open("_tmp_check/p12.html", encoding="utf-8", errors="replace").read()
for m in re.finditer(r"https://https://", raw):
    print("BADHOST", m.start(), repr(raw[m.start()-100:m.start()+160]))
print("meta count:", len(re.findall(r'name=["\']description["\']', raw, re.I)))
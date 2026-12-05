import json, re
from collections import Counter

D = json.load(open("_audit_live_final.json"))
real = [r for r in D if not r["fallback"] and r["path"] != "index.html"]
fb = [r for r in D if r["fallback"] and r["path"] != "index.html"]

print("TOTAL", len(D), "REAL", len(real), "FB", len(fb))
print("FB page*.html:", sum(1 for r in fb if r["path"].startswith("page")), "core:", [r["path"] for r in fb if not r["path"].startswith("page")])
print("FB <100:", sum(1 for r in fb if r["path"].startswith("page") and int(re.match(r'page(\d+)', r["path"]).group(1)) < 100))
print("FB >=100:", sum(1 for r in fb if r["path"].startswith("page") and int(re.match(r'page(\d+)', r["path"]).group(1)) >= 100))

print("\nEXCEPTIONS (meta 0, h1 !=1, title>60):")
for r in real:
    if r["meta_len"] == 0 or r["h1_count"] != 1 or r["title_len"] > 60:
        print(f"{r['path']:42} | {r['status']} | {r['title'][:60]:60} | H1 {r['h1_count']} | Meta {r['meta_len']} | {','.join(r['schema_types'])} | FALLBACK={r['fallback']}")

print("\nFB first 5 / last 5:")
for r in fb[:5] + fb[-5:]:
    print(r["path"], r["status"], r["title"][:50])

print("\nReal count by schema:", Counter(t for r in real for t in r["schema_types"]))
print("Real with meta 140-170:", [(r["path"], r["meta_len"]) for r in real if 140 <= r["meta_len"] <= 170])
print("Real title 61:", [(r["path"], r["title_len"], r["title"]) for r in real if r["title_len"] > 60])
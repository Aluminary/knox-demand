import json
from collections import Counter

data = json.load(open("_audit_live_final.json"))
real = [r for r in data if not r["fallback"] and r["path"] != "index.html"]
fb = [r for r in data if r["fallback"] and r["path"] != "index.html"]

print("REAL", len(real), "FB", len(fb))
print("\nMETA ZERO:")
for r in real:
    if r["meta_len"] == 0:
        print(f"  {r['path']:45} title_len={r['title_len']:3} schema={r['schema_types']}")
print("\nMETA <100 (nonzero):")
for r in real:
    if 0 < r["meta_len"] < 100:
        print(f"  {r['path']:45} meta={r['meta_len']:3} title_len={r['title_len']:3}")
print("\nTITLE 50-60:")
for r in real:
    if 50 <= r["title_len"] <= 60:
        print(f"  {r['path']:45} {r['title_len']} {r['title']}")
print("\nTITLE <30:")
for r in real:
    if r["title_len"] < 30:
        print(f"  {r['path']:45} {r['title_len']} {r['title']}")
print("\nNO H1:")
for r in real:
    if r["h1_count"] != 1:
        print(f"  {r['path']:45} h1={r['h1_count']} {r['title']}")
print("\nNO SCHEMA / INVALID:")
for r in real:
    if r["schema_count"] != 1 or "INVALID_JSON" in r["schema_types"]:
        print(f"  {r['path']:45} schema={r['schema_count']} {r['schema_types']}")
print("\nFB sample 20:")
for r in fb[:20]:
    print(f"  {r['path']:60} {r['status']} {r['final_url'][:40]}")
print("\nFB count by ext/prefix:")
print(Counter(r['path'].split('_')[0][:12] for r in fb).most_common(5))
print("FB non-page:", [r['path'] for r in fb if not r['path'].startswith('page')])
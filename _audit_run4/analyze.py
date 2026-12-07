import csv, json
from collections import Counter

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
print("rows:", len(rows))
print("http:", Counter(r["http"] for r in rows))
print("soft flags:", Counter(r["soft"] for r in rows if r["soft"]))
print("ld_valid=0:", sum(1 for r in rows if r["ld_valid"] == "0"))
print("ld_blocks=0:", sum(1 for r in rows if r["ld_blocks"] == "0"))
print("h1_count=0:", sum(1 for r in rows if r["h1_count"] == "0"))
print("meta_len=0:", sum(1 for r in rows if r["meta_len"] == "0"))
print("title_len=0:", sum(1 for r in rows if r["title_len"] == "0"))
print("canon_count>0:", sum(1 for r in rows if r["canon_count"] not in ("0", "")))
print("robots non-empty:", sum(1 for r in rows if r["robots"]))
print()
print("title len dist: <50:", sum(1 for r in rows if 0 < int(r["title_len"]) < 50),
      "50-60:", sum(1 for r in rows if 50 <= int(r["title_len"]) <= 60),
      ">60:", sum(1 for r in rows if int(r["title_len"]) > 60))
print("meta len dist: <120:", sum(1 for r in rows if 0 < int(r["meta_len"]) < 120),
      "120-149:", sum(1 for r in rows if 120 <= int(r["meta_len"]) < 150),
      "150-160:", sum(1 for r in rows if 150 <= int(r["meta_len"]) <= 160),
      ">160:", sum(1 for r in rows if int(r["meta_len"]) > 160))
print()
print("--- non-200 / soft ---")
for r in rows:
    if r["http"] != "200" or r["soft"]:
        print(f'{r["page"]:<55} http={r["http"]:<4} bytes={r["bytes"]:<7} title={r["title"][:70]!r} soft={r["soft"]}')
print()
print("--- no h1 / no meta / bad ld ---")
for r in rows:
    probs = []
    if r["h1_count"] == "0": probs.append("no-h1")
    if r["meta_len"] == "0": probs.append("no-meta")
    if r["ld_valid"] == "0": probs.append("bad-ld")
    if probs:
        print(f'{r["page"]:<55} {",".join(probs):<20} title={r["title"][:60]!r} meta_len={r["meta_len"]} ld_blocks={r["ld_blocks"]}')
print()
print("--- title > 60 ---")
for r in rows:
    if int(r["title_len"]) > 60:
        print(f'{r["page"]:<55} {r["title_len"]:>3} {r["title"][:110]}')
print()
print("--- meta > 160 ---")
for r in rows:
    if int(r["meta_len"]) > 160:
        print(f'{r["page"]:<55} {r["meta_len"]:>3} {r["meta"][:120]}')
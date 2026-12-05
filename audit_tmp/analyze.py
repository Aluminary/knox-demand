import csv, json, os, re, sys
from collections import Counter

rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "audit_tmp/audit_live.csv", encoding="utf-8")))
print("rows:", len(rows))
print("status:", Counter(r["status"] for r in rows))
print("http errors:", [(r["slug"], r["status"], r["error"][:100]) for r in rows if r["status"] not in ("200",) and not r["error"]][:20])
print("errors:", [(r["slug"], r["error"][:120]) for r in rows if r["error"]][:20])
print("x-robots-tag values:", Counter(r["x_robots"] for r in rows))
print("meta robots values:", Counter(r["meta_robots"] for r in rows))
print("ld blocks:", Counter(r["ld_blocks"] for r in rows))
print("ld valid 0:", sum(1 for r in rows if r["ld_valid"] == 0))
print("ld types:", Counter(t for r in rows for t in r["ld_types"].split(";") if t).most_common(15))
print("no h1:", sum(1 for r in rows if not r["h1"]))
print("no title:", sum(1 for r in rows if not r["title"]))
print("no meta:", sum(1 for r in rows if not r["meta"]))
print("no ld:", sum(1 for r in rows if r["ld_blocks"] == 0))
print("ld invalid:", sum(1 for r in rows if int(r["ld_blocks"]) > 0 and int(r["ld_valid"]) == 0))

def L(s): return len(s)
print("\n-- title len --")
tl = sorted((L(r["title"]), r["slug"]) for r in rows)
print("min:", tl[:3])
print("max:", tl[-3:])
print("<10:", sum(1 for r in rows if L(r["title"]) < 10), " >60:", sum(1 for r in rows if L(r["title"]) > 60))
print("\n-- meta len --")
ml = sorted((L(r["meta"]), r["slug"]) for r in rows)
print("min:", ml[:3])
print("max:", ml[-3:])
print("<50:", sum(1 for r in rows if L(r["meta"]) < 50), " >160:", sum(1 for r in rows if L(r["meta"]) > 160))
print("\n-- h1 len --")
hl = sorted((L(r["h1"]), r["slug"]) for r in rows)
print("min:", hl[:3])
print("max:", hl[-3:])

print("\n-- duplicates --")
tc = Counter(r["title"] for r in rows if r["title"])
print("duplicate titles:", [(t, c) for t, c in tc.items() if c > 1][:20])
print("count dup groups:", sum(1 for c in tc.values() if c > 1))

print("\n-- canonical host/domain oddities --")
odd = [r for r in rows if r["canonical"] and ("3cae537a" in r["canonical"] or "49ac77ed" in r["canonical"] or "49ac77ed" in r["final_url"])]
print("canonical to old deploy:", len(odd))
for r in odd[:5]:
    print("  ", r["slug"], "->", r["canonical"][:160])

print("\n-- final url mismatches (html kept) --")
mm = [r for r in rows if r["final_url"].endswith(".html")]
print("count:", len(mm))
for r in mm[:5]:
    print("  ", r["slug"], "->", r["final_url"][-120:])

print("\n-- sample rows --")
for r in rows[:3]:
    print(json.dumps({k: r[k] for k in ("slug","status","title","h1","ld_blocks","ld_types","canonical","x_robots")}, ensure_ascii=False)[:600])
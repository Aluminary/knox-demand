import json, re
from collections import Counter

data = json.load(open("_audit_live_final.json"))
real = [r for r in data if not r["fallback"]]
fb = [r for r in data if r["fallback"]]
print("total", len(data), "real", len(real), "fb", len(fb))
print("status", Counter(str(r["status"]) for r in data))

tl = Counter(r["title_len"] for r in real)
print("\ntitle_len min/max:", min(r["title_len"] for r in real), max(r["title_len"] for r in real))
print("title <50:", sum(1 for r in real if r["title_len"] < 50), " 50-60:", sum(1 for r in real if 50 <= r["title_len"] <= 60), " >60:", sum(1 for r in real if r["title_len"] > 60))
print("title len counts (<60):", sorted([(n, c) for n, c in tl.items() if n < 60])[:10])

ml = Counter(r["meta_len"] for r in real)
print("\nmeta_len min/max:", min((r["meta_len"] for r in real), default=None), max((r["meta_len"] for r in real), default=None))
print("meta ==0:", sum(1 for r in real if r["meta_len"] == 0))
print("meta 140-170:", sum(1 for r in real if 140 <= r["meta_len"] <= 170))
print("meta <140:", sum(1 for r in real if r["meta_len"] < 140), " >170:", sum(1 for r in real if r["meta_len"] > 170))
print("meta length buckets:", Counter("0" if r["meta_len"]==0 else "<100" if r["meta_len"]<100 else "100-139" if r["meta_len"]<140 else "140-170" if r["meta_len"]<=170 else ">170" for r in real))

print("\nh1 counts:", Counter(r["h1_count"] for r in real))
print("schema counts:", Counter(r["schema_count"] for r in real))
print("schema types:", Counter(t for r in real for t in r["schema_types"]))
print("schema invalid:", sum(1 for r in real if "INVALID_JSON" in r["schema_types"]))
print("og dup:", sum(1 for r in real if r["og_type_dup"]), "meta dup:", sum(1 for r in real if r["meta_dup"]))

print("\nSI present real:", sum(1 for r in real if r["si_present"]), "/", len(real))
print("SI missing real:", [r["path"] for r in real if not r["si_present"]][:20])
print("fallback SI present:", sum(1 for r in fb if r["si_present"]), "of", len(fb))
print("fallback sample:", [r["path"] for r in fb[:10]])

print("\nREAL pages with meta_len==0:")
for r in real:
    if r["meta_len"] == 0:
        print(" ", r["path"], r["title_len"], r["schema_types"])
print("\nREAL pages with title>60 or <30:")
for r in real:
    if r["title_len"] > 60 or r["title_len"] < 30:
        print(f"  {r['path']:55} len={r['title_len']} :: {r['title'][:80]}")
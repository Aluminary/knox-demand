import json
from collections import Counter
rows=json.load(open("_cron_final.json", encoding="utf-8"))
valid=[r for r in rows if r["meta"]]
short=[r for r in valid if r["meta_len"]<150]
print("valid", len(valid), "short", len(short))
print("min/max", min(r["meta_len"] for r in valid), max(r["meta_len"] for r in valid))
print("short min/max", min(r["meta_len"] for r in short), max(r["meta_len"] for r in short))
print("short buckets", Counter(min(r["meta_len"]//10*10,150) for r in short))
print("118-128", sum(1 for r in short if 118<=r["meta_len"]<=128))
print("under 118", sum(1 for r in short if r["meta_len"]<118))
print("129-149", sum(1 for r in short if 129<=r["meta_len"]<=149))
print("150-160", sum(1 for r in valid if 150<=r["meta_len"]<=160))
print("missing", [r["slug"] for r in rows if not r["meta"]])
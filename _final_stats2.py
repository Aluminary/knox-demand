import json, csv, re
from collections import Counter, defaultdict

content = json.load(open("_content_audit.json"))
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = {r["path"]: r for r in rows if r["fallback"] != "True"}
words = {r["path"]: r["words"] for r in content}
hashes = defaultdict(list)
for r in content:
    hashes[r["text_hash"]].append(r["path"])

print("first 18 pages word counts:")
early = [p for p in words if re.match(r"^page(0[1-9]|1[0-8])_", p) or re.match(r"^page(0[1-9]|1[0-8])-", p)]
for p in sorted(early, key=lambda x: (int(re.match(r"page(\d+)", x).group(1)), x)):
    print(f"  {words[p]:4} {p}  |  {real[p]['title'][:60] if p in real else 'FALLBACK'}")

print("\nexact duplicate body groups:")
groups = [v for v in hashes.values() if len(v) > 1]
print("groups with dupes:", len(groups))
print("pages in dup groups:", sum(len(v) for v in groups))
print("group size distribution:", sorted(Counter(len(v) for v in groups).items())[:10])
for v in sorted(groups, key=len, reverse=True)[:5]:
    print(" ", len(v), v[:4])
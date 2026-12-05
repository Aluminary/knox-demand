import csv, json, re, os
from collections import defaultdict

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]
by_title = defaultdict(list)
for r in real:
    by_title[r["title"].strip().lower()].append(r)

def words(html):
    txt = re.sub(r"<script.*?</script>", " ", html, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    return len(re.findall(r"\w+", txt))

group = by_title["home hvac repair — knox demand guide"]
print("HVAC group:", len(group))
for r in group[:10]:
    p = r["path"]
    html = open(p, encoding="utf-8", errors="ignore").read() if os.path.exists(p) else ""
    print(f"{p:50} H1={r['h1'][:50]!r} words~{words(html)} desc={len(r['desc'])}")

print("\n-- H1 uniqueness within group --")
print(len(set(r["h1"].lower() for r in group)), "unique H1s of", len(group))

print("\n-- sample word counts across site --")
import random
random.seed(1)
sample = random.sample(real, 40)
counts = []
for r in sample:
    p = r["path"]
    if os.path.exists(p):
        counts.append((words(open(p, encoding="utf-8", errors="ignore").read()), p))
counts.sort()
print("min", counts[:3])
print("median", counts[len(counts)//2])
print("max", counts[-3:])
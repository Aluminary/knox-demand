import csv, json, os, re
from collections import Counter, defaultdict

wc = list(csv.DictReader(open("_audit_work/wordcounts.csv", encoding="utf-8")))
print("wordcount pages:", len(wc))

# by numeric prefix
def num(s):
    m = re.match(r"page(\d+)_", s)
    return int(m.group(1)) if m else 0

buckets = defaultdict(list)
for r in wc:
    n = num(r["slug"])
    buckets[min(n // 10 * 10, 999)].append(int(r["words"]))

print("\nword count by page-number bucket:")
for b in sorted(buckets):
    w = buckets[b]
    print(f"  page{b:03d}-{b+9:03d}: n={len(w):3d} avg={sum(w)/len(w):6.1f} min={min(w)} max={max(w)}")

print("\nlongest pages:")
for r in sorted(wc, key=lambda x: -int(x["words"]))[:10]:
    print(f"  {r['words']:4d}  {r['slug']}")

print("\nshortest pages:")
for r in sorted(wc, key=lambda x: int(x["words"]))[:10]:
    print(f"  {r['words']:4d}  {r['slug']}")

# index vs local root
idx = json.load(open("search-index.json", encoding="utf-8"))["pages"]
idx_slugs = {p["slug"] for p in idx}
root = {f for f in os.listdir(".") if f.endswith(".html") and not f.startswith("_live")}
content = {f for f in os.listdir("content") if f.endswith(".html")}
print("\nindex:", len(idx_slugs), "root:", len(root), "content:", len(content))
print("root not in index:", len(root - idx_slugs))
print("index not in root:", len(idx_slugs - root))
print("root-only sample:", sorted(root - idx_slugs)[:20])
print("index prefixes:", Counter(re.match(r"page(\d+)", s).group(1) if re.match(r"page(\d+)", s) else "core" for s in idx_slugs).most_common(15))

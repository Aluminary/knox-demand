import csv
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
indexed = [r for r in rows if "not in search-index" not in (r["issues"] or "")]

def ok_title(r):
    return 50 <= len(r["title"]) <= 60

def ok_meta(r):
    return bool(r["meta"]) and 150 <= int(r["meta_len"]) <= 160

both = [r for r in indexed if ok_title(r) and ok_meta(r)]
print("indexed", len(indexed))
print("title 50-60:", sum(1 for r in indexed if ok_title(r)))
print("meta 150-160:", sum(1 for r in indexed if ok_meta(r)))
print("both:", len(both))
for r in both:
    print("  ", r["path"], len(r["title"]), r["meta_len"], r["title"])

def status(r):
    issues = r["issues"] or ""
    if any(x in issues for x in ["no meta description", "no H1", "title 61", "title differs", "malformed", "soft 404", "not in search-index"]):
        return "FAIL"
    return "WARN"

print(Counter(status(r) for r in indexed))
print("\nWARN pages:")
for r in indexed:
    if status(r) == "WARN":
        print("  ", r["path"], r["status"], "|", r["title"][:80])

by = defaultdict(list)
for r in indexed:
    by[r["title"]].append(r["path"])
groups = sorted(((len(v), t, v[0]) for t, v in by.items() if len(v) > 1), reverse=True)
print("\ngroups", len(groups), "pages", sum(g[0] for g in groups))
for n, t, ex in groups[:12]:
    print(f"  {n:>3}  {t[:70]:<72} {ex}")
print("remaining groups/pages:", len(groups)-12, sum(g[0] for g in groups[12:]))
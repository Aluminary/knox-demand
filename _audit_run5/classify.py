#!/usr/bin/env python3
import csv, collections, os, json

OUT = r"C:\Users\Nathans first comput\knox\_audit_run5"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit_full.csv"), encoding="utf-8")))


def status(r):
    hard = []
    if r["status"] != "200": hard.append(f"HTTP {r['status']}")
    if not r["title"]: hard.append("no title")
    if not r["meta"]: hard.append("no meta")
    if not r["h1"]: hard.append("no H1")
    if not r["schema"]: hard.append("no schema")
    if int(r["bad_json"]): hard.append("bad JSON-LD")
    if int(r["bad_urls"]): hard.append("malformed schema URL")
    if hard: return "FAIL", hard
    warn = []
    if "FAQPage" in r["schema"] and "Article" not in r["schema"]: warn.append("FAQPage-only")
    if r["breadcrumb"] != "True": warn.append("no BreadcrumbList")
    return "PASS", warn


cnt = collections.Counter()
fails, warns = [], []
for r in rows:
    s, w = status(r)
    r["final_status"] = s
    r["reasons"] = "; ".join(w)
    cnt[s] += 1
    if s == "FAIL": fails.append(r)
    if w and s == "PASS": warns.append(r)

print("status:", cnt)
print("\nFAIL pages:", len(fails))
for r in fails:
    print(f"  {r['slug']:45} {r['status']}  {r['reasons'] or 'hard: ' + '; '.join([])}")
print("\nWARN-only pages:", len(warns))
print("  FAQPage-only:", len([r for r in rows if 'FAQPage' in r['schema'] and 'Article' not in r['schema']]))
print("  no BreadcrumbList:", len([r for r in rows if r['breadcrumb'] != 'True']))
print("  malformed schema URLs:", len([r for r in rows if int(r['bad_urls'])]))
print("\nDuplicate title groups (live):")
titles = collections.defaultdict(list)
for r in rows:
    if r["title"]: titles[r["title"]].append(r["slug"])
dups = {t: s for t, s in titles.items() if len(s) > 1}
print("  groups:", len(dups), "pages:", sum(len(s) for s in dups.values()))
for t, s in sorted(dups.items(), key=lambda x: -len(x[1]))[:10]:
    print(f"   {len(s):3}  {t[:70]}")

# write final CSV with status
with open(os.path.join(OUT, "audit_final.csv"), "w", encoding="utf-8", newline="") as f:
    cols = ["slug", "canonical", "status", "final_status", "reasons", "title", "meta", "h1", "schema", "breadcrumb", "bad_urls", "stale"]
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader(); w.writerows(rows)
print("\nwrote", os.path.join(OUT, "audit_final.csv"))

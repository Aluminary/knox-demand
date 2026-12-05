#!/usr/bin/env python3
import json, re, collections

R = json.load(open("_audit_run4.json", encoding="utf-8"))
print("total:", len(R))
print("\n=== HTTP status ===")
print(collections.Counter(r["status"] for r in R))
print("\n=== content type ===")
print(collections.Counter(r.get("ctype") for r in R))
print("\n=== x-robots-tag ===")
print(collections.Counter(r.get("robots") for r in R))
print("\n=== title missing / empty ===")
print(sum(1 for r in R if not r.get("title")))
print("\n=== meta description ===")
print("missing:", sum(1 for r in R if not r.get("desc")))
lens = [len(r["desc"]) for r in R if r.get("desc")]
print("present:", len(lens), "min/max/median:", min(lens) if lens else None, max(lens) if lens else None, sorted(lens)[len(lens)//2] if lens else None)
print("under 120:", sum(1 for x in lens if x < 120), "over 165:", sum(1 for x in lens if x > 165))
print("\n=== H1 ===")
print("pages with 0 H1:", sum(1 for r in R if r["h1_count"] == 0))
print("pages with >1 H1:", sum(1 for r in R if r["h1_count"] > 1))
print("\n=== JSON-LD ===")
print("blocks total:", sum(r["ld_blocks"] for r in R))
print("pages with 0 blocks:", sum(1 for r in R if r["ld_blocks"] == 0))
print("pages with parse errors:", sum(1 for r in R if r["ld_bad"] > 0))
types = collections.Counter(t for r in R for t in (r["ld_types"] or []))
print("types:", types.most_common(20))
print("\n=== schema presence per page ===")
print("no schema:", sum(1 for r in R if r["ld_blocks"] == 0))
print("only FAQPage:", sum(1 for r in R if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]))
print("\n=== fallback (homepage body) ===")
fb = [r for r in R if "Every Homeowner Question, Answered — in Plain English" in r.get("body", "")]
print("fallback count:", len(fb))
if fb:
    print([r["slug"] for r in fb[:20]])
print("\n=== index vs live title diff ===")
diff_t = [r for r in R if r.get("index_title") and r.get("title") and r["index_title"] != r["title"]]
print(len(diff_t))
for r in diff_t[:5]:
    print(" ", r["slug"], "| IDX:", r["index_title"], "| LIVE:", r["title"])
print("\n=== index vs live desc diff ===")
diff_d = [r for r in R if r.get("index_desc") and r.get("desc") and r["index_desc"] != r["desc"]]
print(len(diff_d))
for r in diff_d[:5]:
    print(" ", r["slug"], "| IDX:", (r["index_desc"] or "")[:70], "| LIVE:", (r["desc"] or "")[:70])

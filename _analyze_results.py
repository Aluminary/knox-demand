import json, os, re, collections

ROOT = r"C:\Users\Nathans first comput\knox"
res = [json.loads(l) for l in open(os.path.join(ROOT, "_audit_results.jsonl"), encoding="utf-8") if l.strip()]
print("records:", len(res))
print("unique files:", len(set(r.get("file") for r in res)))
print("status counts:", collections.Counter(r.get("status") for r in res))
print("http counts:", collections.Counter(str(r.get("http")) for r in res))
print("fallback:", sum(1 for r in res if r.get("fallback")))
print("ok:", sum(1 for r in res if r.get("ok")))

def has(r, k):
    return bool((r.get(k) or "").strip())

print("\nmetadata on all:")
for k in ("title", "meta", "h1"):
    print(f"  {k}: missing={sum(1 for r in res if not has(r,k))}")
print("  ld_count=0:", sum(1 for r in res if r.get("ld_count", 0) == 0))
print("  ld_ok=0:", sum(1 for r in res if r.get("ld_ok", 0) == 0))
print("  ld_bad>0:", sum(1 for r in res if r.get("ld_bad")))
print("  x-robots noindex:", sum(1 for r in res if "noindex" in (r.get("x_robots") or "").lower()))
print("  x-robots other:", collections.Counter(r.get("x_robots") for r in res if r.get("x_robots") and "noindex" not in r["x_robots"].lower()))

print("\nmetadata on OK pages only:")
ok = [r for r in res if r.get("ok")]
print("  count:", len(ok))
for k in ("title", "meta", "h1"):
    print(f"  {k}: missing={sum(1 for r in ok if not has(r,k))}")
print("  ld_count=0:", sum(1 for r in ok if r.get("ld_count", 0) == 0))
print("  ld_ok=0:", sum(1 for r in ok if r.get("ld_ok", 0) == 0))
print("  ld_bad>0:", sum(1 for r in ok if r.get("ld_bad")))

# lengths
def L(s): return len(s or "")
print("\nOK page title lengths: min/max/avg", min(L(r.get('title')) for r in ok), max(L(r.get('title')) for r in ok), round(sum(L(r.get('title')) for r in ok)/len(ok),1) if ok else 0)
print("OK meta lengths: min/max/avg", min(L(r.get('meta')) for r in ok), max(L(r.get('meta')) for r in ok), round(sum(L(r.get('meta')) for r in ok)/len(ok),1) if ok else 0)
print("OK h1 missing:", sum(1 for r in ok if not has(r,'h1')))

# duplicate titles
titles = collections.Counter(r.get("title") for r in ok if has(r, "title"))
dups = [(t,c) for t,c in titles.items() if c > 1]
print("\nduplicate titles among OK:", len(dups), "pages involved:", sum(c for t,c in dups))
for t,c in sorted(dups, key=lambda x: -x[1])[:10]:
    print(f"  {c:3}  {t[:100]}")

# fallback examples
print("\nFALLBACK examples:", sum(1 for r in res if r.get('fallback')))
for r in [r for r in res if r.get('fallback')][:10]:
    print("  ", r["file"], r.get("http"), r.get("bytes"))

# OK examples
print("\nOK examples:")
for r in [r for r in res if r.get("ok")][:10]:
    print(f"  {r['file']:60} {r.get('http')} {r.get('bytes'):6} | {r.get('title','')[:70]} | ld={r.get('ld_ok')}/{r.get('ld_count')}")

# search index
try:
    si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["pages"]
    si_slugs = set(p["slug"] for p in si)
    print("\nsearch-index pages:", len(si_slugs))
    local_files = set(r["file"] for r in res)
    print("  index slugs not in local audit files:", len(si_slugs - local_files), list(si_slugs - local_files)[:10])
    print("  local audit files not in search index:", len(local_files - si_slugs))
    live_ok = set(r["file"] for r in ok)
    print("  live OK files not in search index:", len(live_ok - si_slugs))
    print("  search-index slugs not live OK:", len(si_slugs - live_ok))
    for s in list(si_slugs - live_ok)[:15]:
        print("     MISSING LIVE:", s)
except Exception as e:
    print("search index error:", e)

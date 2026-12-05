import json, os, re, collections

ROOT = r"C:\Users\Nathans first comput\knox"
res = [json.loads(l) for l in open(os.path.join(ROOT, "_audit_results.jsonl"), encoding="utf-8") if l.strip()]
ok = [r for r in res if r.get("ok") or r["file"] == "index.html"]
fall = [r for r in res if r.get("fallback") and r["file"] != "index.html"]
print("OK (incl index):", len(ok), "FALLBACK (excl index):", len(fall), "total:", len(res))

print("\n=== pages without H1 ===")
for r in res:
    if not (r.get("h1") or "").strip():
        print(r["file"], r.get("status"), r.get("title")[:80], "ld", r.get("ld_ok"), r.get("ld_count"))

print("\n=== pages without meta ===")
for r in res:
    if not (r.get("meta") or "").strip():
        print(r["file"], r.get("status"), r.get("title")[:80], "ld", r.get("ld_ok"), r.get("ld_count"))

print("\n=== JSON-LD types ===")
tc = collections.Counter()
for r in ok:
    for t in r.get("ld_types") or []:
        tc[str(t)] += 1
for t, c in tc.most_common(30):
    print(f"{c:4}  {t}")

print("\n=== pages with multiple ld blocks or 0 ok ===")
for r in ok:
    if r.get("ld_count") != r.get("ld_ok") or (r.get("ld_count") or 0) > 1:
        print(r["file"], "ld", r.get("ld_ok"), "/", r.get("ld_count"), r.get("ld_types"))

print("\n=== JSON-LD suspicious URL patterns ===")
sus = 0
for r in res:
    h = r.get("_html") or ""
    # not stored; skip
print("(html not stored; checking via live fetch below)")

print("\n=== title duplicates (top) ===")
titles = collections.Counter(r.get("title") for r in ok if r.get("title"))
for t, c in titles.most_common(15):
    print(f"{c:4}  {t[:110]}")

print("\n=== meta length outliers (OK) ===")
for r in ok:
    m = r.get("meta") or ""
    if len(m) < 50 or len(m) > 160:
        print(f"  len={len(m):3} {r['file']:60} {r.get('title','')[:60]}")

print("\n=== fallback page number range ===")
nums = []
for r in fall:
    m = re.match(r"page(\d+)", r["file"])
    if m:
        nums.append(int(m.group(1)))
print("fallback count:", len(fall), "min/max:", min(nums) if nums else None, max(nums) if nums else None)
print("fallback non-page files:", [r["file"] for r in fall if not r["file"].startswith("page")])

print("\n=== OK page number coverage ===")
oknums = set()
for r in ok:
    m = re.match(r"page(\d+)", r["file"])
    if m:
        oknums.add(int(m.group(1)))
print("OK page files:", len(oknums), "min/max:", min(oknums), max(oknums))
print("first 30 OK nums:", sorted(oknums)[:30])

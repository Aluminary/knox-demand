import json, os, re

ROOT = r"C:\Users\Nathans first comput\knox"
res = [json.loads(l) for l in open(os.path.join(ROOT, "_deep_results.jsonl"), encoding="utf-8") if l.strip()]
ok = [r for r in res if r.get("status") == "OK"]

print("=== pages missing meta robots ===")
for r in ok:
    if not (r.get("meta_robots") or "").strip():
        print(" ", r["file"], "|", (r.get("title") or "")[:80], "| no meta desc:", not (r.get("meta") or "").strip())

print("\n=== local meta description presence for page01-17 ===")
for i in range(1, 18):
    # find local file starting pageNN-
    cands = [f for f in os.listdir(ROOT) if f.startswith(f"page{i:02d}-") and f.endswith(".html")]
    for f in cands:
        raw = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read(20000)
        has = bool(re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']', raw, re.I))
        broken = ('name="description"' in raw or "name='description'" in raw) and not has
        print(f"  {f:60} meta={has} broken_tag={broken}")

print("\n=== pages with og:url present ===")
for r in ok:
    if r.get("og_url"):
        print(" ", r["file"], r["og_url"][:120])

print("\n=== schema type per page (top-level-ish) for malformed pages ===")
for r in ok:
    if r.get("malformed_url"):
        print(" ", r["file"], r.get("ld_types")[:5])

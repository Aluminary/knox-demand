import json, os, collections, statistics

ROOT = r"C:\Users\Nathans first comput\knox"
res = [json.loads(l) for l in open(os.path.join(ROOT, "_deep_results.jsonl"), encoding="utf-8") if l.strip()]
print("records:", len(res))
print("status:", collections.Counter(r.get("status") for r in res))
print("http:", collections.Counter(str(r.get("http")) for r in res))
print("fallback:", sum(1 for r in res if r.get("fallback")))

ok = [r for r in res if r.get("status") == "OK"]
print("\nOK:", len(ok))
print("title missing:", sum(1 for r in ok if not (r.get("title") or "").strip()))
print("meta missing:", sum(1 for r in ok if not (r.get("meta") or "").strip()))
print("h1 missing:", sum(1 for r in ok if not (r.get("h1") or "").strip()))
print("h1 count != 1:", sum(1 for r in ok if r.get("h1_count") != 1))
print("canonical missing:", sum(1 for r in ok if not (r.get("canonical") or "").strip()))
print("og_url missing:", sum(1 for r in ok if not (r.get("og_url") or "").strip()))
print("meta_robots missing:", sum(1 for r in ok if not (r.get("meta_robots") or "").strip()))
print("meta_robots values:", collections.Counter(r.get("meta_robots") for r in ok if r.get("meta_robots")).most_common(10))
print("x_robots values:", collections.Counter(r.get("x_robots") for r in ok).most_common(10))
print("ld_count 0:", sum(1 for r in ok if r.get("ld_count", 0) == 0))
print("ld_bad > 0:", sum(1 for r in ok if r.get("ld_bad")))
print("multiple ld blocks:", sum(1 for r in ok if r.get("ld_count", 0) > 1))
print("malformed https://https://:", sum(1 for r in ok if r.get("malformed_url")))
print("old deployment URLs:", sum(1 for r in ok if r.get("old_deploy")))
print("no canonical OR no og:", sum(1 for r in ok if not (r.get("canonical") or "").strip() or not (r.get("og_url") or "").strip()))

# words
words = [r.get("words", 0) for r in ok]
print("\nwords: min", min(words), "max", max(words), "avg", round(statistics.mean(words), 1), "median", statistics.median(words))
print("under 300 words:", sum(1 for w in words if w < 300))
print("under 150 words:", sum(1 for w in words if w < 150))
print("300+ words:", sum(1 for w in words if w >= 300))

# schema types
tc = collections.Counter()
for r in ok:
    for t in r.get("ld_types") or []:
        tc[t] += 1
print("\nschema type occurrences:", tc.most_common(30))

# pages with issues
print("\n=== pages missing meta ===")
for r in ok:
    if not (r.get("meta") or "").strip():
        print(" ", r["file"], "|", r.get("title", "")[:80], "| ld", r.get("ld_types")[:3], "| words", r.get("words"))

print("\n=== pages missing h1 / h1 != 1 ===")
for r in ok:
    if r.get("h1_count") != 1 or not (r.get("h1") or "").strip():
        print(" ", r["file"], "h1_count", r.get("h1_count"), "|", (r.get("h1") or "")[:80])

print("\n=== malformed/old deploy examples ===")
for r in [r for r in ok if r.get("malformed_url") or r.get("old_deploy")][:20]:
    print(" ", r["file"], "malformed:", r.get("malformed_url"), "old:", r.get("old_deploy"), "ld:", r.get("ld_types")[:3])

print("\n=== duplicate body hashes ===")
sha = collections.Counter(r.get("sha") for r in ok)
dups = [(h, c) for h, c in sha.items() if c > 1]
print("duplicate groups:", len(dups), "pages involved:", sum(c for h, c in dups))
for h, c in sorted(dups, key=lambda x: -x[1])[:10]:
    print(f"  {c:3}  {h[:12]}")

# duplicate titles
tc2 = collections.Counter(r.get("title") for r in ok)
dupt = [(t, c) for t, c in tc2.items() if c > 1]
print("\nduplicate title groups:", len(dupt), "pages involved:", sum(c for t, c in dupt))
print("unique titles:", len(tc2))
for t, c in sorted(dupt, key=lambda x: -x[1])[:12]:
    print(f"  {c:3}  {t[:110]}")

# meta lengths
ml = [len(r.get("meta") or "") for r in ok if r.get("meta")]
print("\nmeta len: min", min(ml), "max", max(ml), "avg", round(statistics.mean(ml), 1) if ml else 0)
print("meta >160:", sum(1 for x in ml if x > 160), "meta <50:", sum(1 for x in ml if x < 50 and x > 0))
tl = [len(r.get("title") or "") for r in ok]
print("title len: min", min(tl), "max", max(tl), "avg", round(statistics.mean(tl), 1))
print("title >60:", sum(1 for x in tl if x > 60), "title <50:", sum(1 for x in tl if x < 50))

# search index coverage
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["pages"]
si_slugs = set(p["slug"] for p in si)
print("\nsearch-index entries:", len(si_slugs))
live_files = set(r["file"] for r in ok)
print("live pages:", len(live_files))
print("live not in index:", sorted(live_files - si_slugs))
print("index not live:", sorted(si_slugs - live_files))

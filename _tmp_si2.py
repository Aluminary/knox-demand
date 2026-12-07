import json, subprocess, collections

out = subprocess.run(["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev/search-index.json"], capture_output=True, text=True).stdout
si = json.loads(out)["pages"]
print("keys:", sorted({k for p in si for k in p}))
print("sample keys/values:")
for p in si[:3]:
    print(json.dumps({k: (v[:80] if isinstance(v, str) else v) for k, v in p.items()}, ensure_ascii=False)[:500])
descs = [p.get("description") for p in si]
print("\nwith description:", sum(1 for d in descs if d))
print("without:", sum(1 for d in descs if not d))
print("sample without:", [p["slug"] for p in si if not p.get("description")][:10])
# title groups
c = collections.Counter(p.get("title") for p in si)
print("\ntop title groups:")
for t, n in c.most_common(8):
    print(n, "|", (t or "")[:90])
import json, os, subprocess

base = r"C:\Users\Nathans first comput\knox"
subprocess.run(["curl", "-sL", "--max-time", "30", "-o", os.path.join(base, "_live_search-index.json"),
                "https://5cd66aa1.knox-demand.pages.dev/search-index.json"], check=True)
live = json.load(open(os.path.join(base, "_live_search-index.json"), encoding="utf-8-sig"))
pages = live.get("pages", [])
print("live SI entries:", len(pages))
print("live SI keys:", list(pages[0].keys()) if pages else None)
print("live SI unique slugs:", len({p.get("slug") for p in pages}))
print("live SI first 3:", [(p.get("id"), p.get("slug")) for p in pages[:3]])
print("live SI last 3:", [(p.get("id"), p.get("slug")) for p in pages[-3:]])

local = json.load(open(os.path.join(base, "content", "search-index.json"), encoding="utf-8-sig"))["pages"]
print("\nlocal SI entries:", len(local))
print("live vs local same set:", {p["slug"] for p in pages} == {p["slug"] for p in local})
print("in live not local:", len({p["slug"] for p in pages} - {p["slug"] for p in local}))
print("in local not live:", len({p["slug"] for p in local} - {p["slug"] for p in pages}))

allpages = {r["slug"] for r in json.load(open(os.path.join(base, "_audit_fresh_5cd.json"), encoding="utf-8"))["results"]}
print("\nall audited pages:", len(allpages))
print("not in live SI:", len(allpages - {p["slug"] for p in pages}))
print("not in local SI:", len(allpages - {p["slug"] for p in local}))
print("sample not in SI:", sorted(allpages - {p["slug"] for p in pages})[:10])
print("bytes local SI:", os.path.getsize(os.path.join(base, "content", "search-index.json")))
print("bytes live SI:", os.path.getsize(os.path.join(base, "_live_search-index.json")))

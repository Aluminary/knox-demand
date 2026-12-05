import json, sys
res = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
want = {"page01-afford.html", "page07-toilet.html", "page19-bed-bug-bites.html"}
for r in res:
    if r["slug"] in want:
        keys = {k: v for k, v in r.items() if k not in ("links",)}
        print(json.dumps(keys, indent=1)[:1200])
        print("---")

# check a few known-good pages' meta to see if parser catches it
ok = [r for r in res if r.get("meta_desc")]
print("\nwith meta:", len(ok), "without:", len(res) - len(ok))
print("example:", ok[0]["slug"], repr(ok[0]["meta_desc"][:120]))
print("example title:", repr(ok[0]["title"]))
import os, json, re

base = r"C:\Users\Nathans first comput\knox"
content = os.path.join(base, "content")
si = json.load(open(os.path.join(base, "_live_si.json"), encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}

files = sorted(f for f in os.listdir(content) if f.lower().endswith(".html"))
real = [f for f in files if not (f.startswith("_") or f.startswith("live_") or f in ("dummy_check.html",))]
missing = sorted(set(real) - si_slugs)
print("real content pages:", len(real))
print("missing from index:", len(missing))
for f in missing:
    p = os.path.join(content, f)
    txt = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    print("\n--", f, "| index?", f in si_slugs)
    print("   title:", (t.group(1).strip()[:140] if t else "NONE"))
    print("   bytes:", len(txt))

print("\nindex descriptions:")
print("  empty:", sum(1 for p in si if not p.get("description", "").strip()))
print("  non-empty:", sum(1 for p in si if p.get("description", "").strip()))
print("  sample non-empty:", [(p["slug"], p["description"][:80]) for p in si if p.get("description", "").strip()][:5])

print("\nindex slug formats:")
print("  .html:", sum(1 for s in si_slugs if s.endswith(".html")))
print("  no ext:", sum(1 for s in si_slugs if not s.endswith(".html")))
print("  dupes:", len(si) - len(si_slugs))
import json, os, subprocess, re

print("=== tracked page files ===")
tracked = subprocess.run(["git", "ls-files", "*.html"], capture_output=True, text=True).stdout.split()
print("tracked html:", len(tracked))
print("tracked sample:", tracked[:10])
untracked_page = [f for f in os.listdir(".") if re.match(r"^page\d", f) and f.endswith(".html") and f not in tracked]
print("untracked page files:", len(untracked_page), untracked_page[:10])

si = json.load(open("/tmp/si.json"))["pages"]
si_slugs = {p["slug"] for p in si}
tracked_norm = {s[:-5] if s.endswith(".html") else s for s in tracked}
print("tracked normalized:", len(tracked_norm))
print("SI not tracked:", len(si_slugs - {s + ".html" for s in tracked_norm} - {"index.html"}))

print("\n=== repo page07/19-garden-bed schema ===")
for f in ["page07-toilet.html", "page19-garden-bed.html", "page18-winterize.html", "page153_DIY-diy.html", "page20-toddler-bed.html"]:
    if not os.path.exists(f):
        print(f, "missing"); continue
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.search(r'name="description" content="([^"]*)"', t)
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    dbl = "https://https://" in t
    print(f, "| len", len(t), "| dbl", dbl, "| title", (title.group(1)[:60] if title else None))
    print("   meta:", (m.group(1)[:90] if m else "NONE"))
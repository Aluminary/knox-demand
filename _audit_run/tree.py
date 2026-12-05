import os, glob, json

base = "content"
files = sorted(glob.glob(os.path.join(base, "**", "*.html"), recursive=True))
print("total html:", len(files))
depths = {}
for f in files:
    d = os.path.dirname(os.path.relpath(f, base)).replace(os.sep, "/")
    if d == ".":
        d = "(root)"
    depths[d] = depths.get(d, 0) + 1
print("top-level buckets:", len(depths))
for k, v in sorted(depths.items(), key=lambda x: -x[1])[:15]:
    print(f"  {v:5d}  {k}")

# check URL shape from a sample
print("\nsample paths:")
for f in files[:5] + files[-5:]:
    print("  ", f)

# any index.html vs slugs?
idx = [f for f in files if os.path.basename(f) == "index.html"]
print("\nindex.html files:", len(idx))
print(idx[:5])
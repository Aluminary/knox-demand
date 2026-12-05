import json, os, re
d = json.load(open("search-index.json"))["pages"]
idx = {p["slug"] for p in d}
files = {f for f in os.listdir(".") if f.endswith(".html")}
pagefiles = {f for f in files if re.match(r"^page\d+.*\.html$", f)}
print("page*.html:", len(pagefiles))
print("index entries:", len(idx))
print("page files not in index:", len(pagefiles - idx))
print("index entries not page files:", len(idx - pagefiles))
missing = sorted(pagefiles - idx)
print("missing sample:", missing[:20])
print("missing count by prefix:", {p: sum(1 for m in missing if m.startswith(p)) for p in ["page134","page135","page136","page137","page138","page139","page140","page141","page142"]})
# index entries by page number
nums = {}
for s in idx:
    m = re.match(r"^page(\d+)_", s)
    if m: nums[int(m.group(1))] = nums.get(int(m.group(1)), 0) + 1
print("indexed page numbers:", len(nums), "max:", max(nums) if nums else None)
print("counts 134-142:", {n: nums.get(n, 0) for n in range(134, 143)})
import json, urllib.request, re, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

def info(path):
    st, data = get(path)
    text = data.decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", text, re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", text, re.S | re.I)
    h1 = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()[:80] for x in h1]
    return st, len(text), t.group(1).strip()[:90] if t else None, h1[:2]

st, data = get("/search-index.json")
idx = json.loads(data)
pages = idx.get("pages", idx)
nums = collections.Counter()
for p in pages:
    s = p.get("slug", "")
    m = re.match(r"page(\d+)_", s)
    if m:
        nums[int(m.group(1))] += 1
print("SI entries:", len(pages), "page numbers:", len(nums), "max num:", max(nums) if nums else 0)
print("SI counts by num 90-105:", {k: nums[k] for k in range(90, 106) if k in nums})
print("SI total by num>99:", sum(v for k, v in nums.items() if k > 99))
print("SI max entries num 99:", nums.get(99))

# live probes
for p in ["/page100_exterior-exterior-repair-cost.html", "/page200_doors-door-home-repair.html",
          "/page300_flooring-flooring-repairs.html", "/page500_insulation-insulation-repairs-near-me.html",
          "/page99_exterior-exterior-repair-guide.html", "/about.html", "/glossary.html", "/search.html",
          "/browse.html"]:
    st, n, title, h1 = info(p)
    print("LIVE", p, st, n, "|", title, "| H1:", h1)

# local counts of pageNN files
import os
root = r"C:\Users\Nathans first comput\knox"
files = [f for f in os.listdir(root) if re.match(r"page\d+.*\.html$", f) and not f.startswith("_")]
print("\nLOCAL pageNN files:", len(files))
nums2 = collections.Counter(int(m.group(1)) for f in files if (m := re.match(r"page(\d+)_", f)))
print("local max num:", max(nums2), "count >99:", sum(v for k, v in nums2.items() if k > 99))
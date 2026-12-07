import os, re, urllib.request, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

def sig(data):
    return hashlib.md5(re.sub(rb"\s+", b" ", data)).hexdigest()[:12]

st, home = get("/")
hsig = sig(home)
print("home", len(home), hsig)

for p in ["/page08-electrical.html", "/page500-story-home-journey.html", "/page501-story-home-fixes-planting.html",
          "/page01-afford.html", "/page02-preapproval.html", "/page03-leaky-faucet.html", "/page04-hvac-filter.html",
          "/page05-unclog-sink.html", "/page06-electrical.html", "/page07-toilet.html"]:
    st, data = get(p)
    text = data[:3000].decode("utf-8", "replace")
    t = re.search(r"<title>(.*?)</title>", text, re.S)
    print(f"{p:52} {st} len={len(data):6} same_home={sig(data)==hsig} title={(t.group(1).strip()[:70] if t else None)!r}")

print("\ncontent files:")
cd = "content"
files = sorted(f for f in os.listdir(cd) if f.endswith(".html"))
pages = [f for f in files if re.match(r"^page\d+", f)]
print("total", len(files), "pageNN", len(pages))
print("non-page:", [f for f in files if not re.match(r"^page\d+", f)])
nums = sorted({int(m.group(1)) for f in files if (m := re.match(r"page(\d+)", f))})
print("page num min/max:", nums[0], nums[-1], "distinct:", len(nums))
print("missing nums:", [n for n in range(1, 502) if n not in nums][:30])
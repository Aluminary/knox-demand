import urllib.request, json, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

def get(path, timeout=30):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return None, str(e).encode()

s, b = get("/search-index.json")
idx = json.loads(b)
print("search-index pages:", len(idx.get("pages", idx) if isinstance(idx, dict) else idx))
pages = idx["pages"] if isinstance(idx, dict) else idx
print("first slug:", pages[0]["slug"])
print("last slug:", pages[-1]["slug"])

for slug in [pages[0]["slug"], pages[1]["slug"], pages[-1]["slug"], "page01-afford.html", "index.html", "search.html"]:
    s2, b2 = get("/" + slug)
    title = re.search(rb"<title>(.*?)</title>", b2, re.S)
    h1 = re.findall(rb"<h1[^>]*>(.*?)</h1>", b2, re.S)
    print(f"\n--- /{slug} status={s2} bytes={len(b2)} title={title.group(1)[:90] if title else None} h1_count={len(h1)}")

print("\n=== comparing other deploys ===")
for dep in ["e70725fe", "e139562f", "a2d8cfc8", "6a017ec2"]:
    u = f"https://{dep}.knox-demand.pages.dev/"
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=20)
        body = r.read()
        t = re.search(rb"<title>(.*?)</title>", body, re.S)
        print(dep, r.status, len(body), (t.group(1)[:80] if t else None))
    except Exception as e:
        print(dep, "ERR", str(e)[:80])
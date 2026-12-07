import json, urllib.request, re, random

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

def info(text):
    t = re.search(r"<title>(.*?)</title>", text, re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", text, re.S | re.I)
    h1 = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()[:70] for x in h1]
    return (t.group(1).strip()[:90] if t else None), h1[:2]

st, data = get("/search-index.json")
pages = json.loads(data).get("pages", json.loads(data))
by_slug = {p["slug"]: p for p in pages}
print("SI pages:", len(pages))

# pick real slugs at various numbers
samples = []
for n in [1, 2, 3, 5, 10, 20, 50, 90, 93, 99, 100, 150, 200, 250, 300, 338]:
    cands = [s for s in by_slug if re.match(rf"page{n}_", s)]
    if cands:
        samples.append((n, sorted(cands)[0]))
print("sample slugs:", samples[:20])

for n, slug in samples[:12]:
    st, data = get("/" + slug)
    text = data.decode("utf-8", "replace")
    title, h1 = info(text)
    expected = by_slug[slug].get("title", "")
    print(f"page{n:3} {st} len={len(text):6} match={title==expected} | {title} | H1={h1[:1]}")
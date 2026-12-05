import os, re, json
from collections import Counter, defaultdict
from bs4 import BeautifulSoup

files = []
for d in (".", "content"):
    for f in os.listdir(d):
        if f.endswith(".html"):
            files.append(os.path.join(d, f))

broken_meta = []
no_meta = []
no_h1 = []
titles = defaultdict(list)
schema_types = Counter()

for p in files:
    try:
        raw = open(p, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    soup = BeautifulSoup(raw, "html.parser")
    t = soup.find("title")
    title = t.get_text(strip=True) if t else ""
    titles[title or "[NO TITLE]"].append(p)

    desc = soup.find("meta", attrs={"name": "description"})
    if not desc:
        # detect broken tag: literal name="description" without preceding <meta
        m = re.search(r'name="description"\s*=', raw[:5000])
        broken_meta.append((p, bool(m)))
    else:
        pass

    h1 = soup.find("h1")
    if not h1:
        no_h1.append(p)

    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            obj = json.loads(s.string or s.get_text() or "")
        except Exception:
            schema_types["INVALID"] += 1
            continue
        stack = [obj]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                ty = o.get("@type")
                if isinstance(ty, str):
                    schema_types[ty] += 1
                elif isinstance(ty, list):
                    schema_types.update(ty)
                for v in o.values():
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(o, list):
                stack.extend(o)

print("files scanned:", len(files))
print("missing meta description (no valid tag):", sum(1 for _, b in broken_meta if not b))
print("broken meta tag (name= without <meta):", sum(1 for _, b in broken_meta if b))
print("broken examples:", broken_meta[:20])
print("missing H1:", len(no_h1), no_h1[:10])
print("unique titles:", len(titles), "of", len(files))
print("top duplicate titles:")
for t, c in Counter({k: len(v) for k, v in titles.items()}).most_common(10):
    print(f"  {c:4d}  {t[:90]}")
print("schema types:", schema_types.most_common(12))

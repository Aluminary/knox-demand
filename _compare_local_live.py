import json, os, hashlib

base = r"C:\Users\Nathans first comput\knox"
content = os.path.join(base, "content")
data = json.load(open(os.path.join(base, "_audit_fresh_5cd.json"), encoding="utf-8"))
res = data["results"]
by_slug = {r["slug"]: r for r in res}

def local_sha(slug):
    p = os.path.join(content, slug)
    if not os.path.exists(p):
        return None, 0
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16], os.path.getsize(p)

same, diff, missing = [], [], []
for r in res:
    s = r["slug"]
    h, n = local_sha(s)
    if h is None:
        missing.append(s)
    elif h == r.get("sha"):
        same.append(s)
    else:
        diff.append((s, r.get("bytes"), n, r.get("sha"), h))

print("local files:", len(os.listdir(content)), "live audited:", len(res))
print("byte-identical to local:", len(same))
print("different content:", len(diff))
print("local missing on live:", len(missing))
print("\n--- different content (first 20) ---")
for x in diff[:20]:
    print(f"{x[0]:<55} live={x[1]:>6} local={x[2]:>6} live_sha={x[3]} local_sha={x[4]}")
print("\n--- homepage fallback pages ---")
for r in res:
    if r.get("homepage_fallback"):
        print(f"{r['slug']:<48} live_bytes={r['bytes']:>6} live_sha={r.get('sha')} local_sha={local_sha(r['slug'])[0]} local_bytes={local_sha(r['slug'])[1]}")

print("\n--- titles: local vs live for sample pages ---")
import re
def local_title(slug):
    p = os.path.join(content, slug)
    h = open(p, "rb").read().decode("utf-8", "replace")
    m = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else "NONE"
for s in ["index.html","about.html","page01-afford.html","page02-preapproval.html","page21-mattress.html","page20-toddler-bed.html"]:
    r = by_slug.get(s, {})
    print(f"{s:<32} live_title={r.get('title','')[:70]!r}")
    print(f"{'':<32} local_title={local_title(s)[:70]!r}")

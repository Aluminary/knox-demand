import json, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")

t = get("index.html")
i = t.find("<script type=\"application/ld+json\">")
print("=== homepage schema ===")
print(t[i:i+1200])
print("\nhomepage has old host:", "5c8052c7" in t, "| current host:", "5cd66aa1" in t)
print("homepage meta tag:", re.search(r'<meta name="description"[^>]*>', t, re.S).group(0)[:200] if re.search(r'<meta name="description"', t) else "NONE")

# count old host across all 692
res = json.load(open("_audit_seo2_full.json"))
old = 0
for r in res:
    body = get(r["slug"])
    if "5c8052c7" in body:
        old += 1
print("\npages with old host nav:", old, "/", len(res))

# generate grouped table rows
flagged = [r for r in res if r.get("broken_meta") or r.get("doubled_domain") or 0 < len(r.get("title") or "") < 30 or len(r.get("title") or "") > 60 or 0 < len(r.get("meta") or "") < 100]
print("\nflagged unique:", len(flagged))
diy = [r for r in flagged if "DIY" in r["slug"]]
print("DIY flagged:", len(diy))
print("non-DIY flagged:", len(flagged) - len(diy))
for r in flagged:
    if "DIY" not in r["slug"]:
        print(r["slug"], "|", r["status"], "|", r["title"][:60], "|", r["h1"][:40], "|", "Y" if r.get("meta") else "N", "|", "/".join(str(x) for x in r.get("ld_types") or []), "|", r.get("doubled_domain") and "dbl" or "", r.get("broken_meta") and "meta" or "")
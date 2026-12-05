import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
slugs = [x["slug"] for x in r if not (x.get("meta_desc") or "").strip()]

def get(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    m = re.search(r'(?<!<)name=["\']description["\']\s+content=["\'](.*?)["\']', html, re.S | re.I)
    return slug, len(m.group(1)) if m else -1

with ThreadPoolExecutor(max_workers=16) as ex:
    out = list(ex.map(get, slugs))
print("pages:", len(out))
print("lengths:", sorted(n for _, n in out))
print("min/max:", min(n for _, n in out), max(n for _, n in out))
for s, n in sorted(out, key=lambda x: x[1]):
    print(n, s)
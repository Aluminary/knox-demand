import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
slugs = [x["slug"] for x in r]

def check(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity"})
    try:
        html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    except Exception:
        return slug, "ERR", 0, 0, 0
    proper = len(re.findall(r'<meta\s+name=["\']description["\'][^>]*>', html, re.I))
    malformed = len(re.findall(r'(?<!<)name=["\']description["\'][^>]*>', html, re.I))
    return slug, "OK", proper, malformed, len(html)

res = {}
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(check, s): s for s in slugs}
    for f in as_completed(futs):
        res[f.result()[0]] = f.result()[1:]

proper = [s for s, (st, p, m, b) in res.items() if p > 0]
malformed_only = [s for s, (st, p, m, b) in res.items() if p == 0 and m > 0]
none = [s for s, (st, p, m, b) in res.items() if p == 0 and m == 0]
print("proper meta tag:", len(proper))
print("malformed name=description (no <meta):", len(malformed_only))
print(malformed_only)
print("no description at all:", len(none), none)

# show one malformed snippet
s = malformed_only[0] if malformed_only else None
if s:
    req = urllib.request.Request(BASE + "/" + s, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    i = html.find('name="description"')
    print("\n", s, "snippet:", repr(html[max(0, i-80):i+180]))
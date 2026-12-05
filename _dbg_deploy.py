import json, re, os, hashlib, urllib.request, subprocess

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path, timeout=25):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.geturl(), e.read()
        except Exception:
            return e.code, e.geturl(), b""

print("=== package.json ===")
print(open("package.json", encoding="utf-8", errors="replace").read())

print("\n=== git log (last 8) ===")
print(subprocess.run(["git", "log", "--oneline", "-8"], capture_output=True, text=True).stdout)

print("\n=== git status short ===")
print(subprocess.run(["git", "status", "--short"], capture_output=True, text=True).stdout[:2000])

print("\n=== deployed vs repo for sample ===")
res = {r["slug"]: r for r in json.load(open("_audit_seo2_full.json"))}
for slug in ["page01-afford.html", "page19-bed-bug-bites.html", "page240_home-improvement-home-improvements.html"]:
    s, f, b = get("/" + slug)
    repo = open(slug, "rb").read() if os.path.exists(slug) else b""
    print(slug, "deployed", len(b), hashlib.md5(b).hexdigest()[:10], "repo", len(repo), hashlib.md5(repo).hexdigest()[:10], "same" if b == repo else "DIFF")
    if b != repo and repo:
        # find first diff
        a, c = b.decode("utf-8", "replace"), repo.decode("utf-8", "replace")
        for i in range(min(len(a), len(c))):
            if a[i] != c[i]:
                print("  first diff at", i, repr(a[max(0,i-80):i+120]), "|||", repr(c[max(0,i-80):i+120]))
                break
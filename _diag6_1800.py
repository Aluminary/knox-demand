import os, re, requests, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def norm(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()

live_home = requests.get(BASE + "/", headers=UA, timeout=30).text
live_robots = requests.get(BASE + "/robots.txt", headers=UA, timeout=30).text
live_sitemap = requests.get(BASE + "/sitemap.xml", headers=UA, timeout=30).text
print("live / len", len(live_home), "robots len", len(live_robots), "sitemap len", len(live_sitemap))
print("robots==home:", live_robots == live_home)
print("sitemap==home:", live_sitemap == live_home)
print("sitemap is xml?", live_sitemap.lstrip().startswith("<?xml") or "<urlset" in live_sitemap[:500])
print("robots is xml?", live_robots.lstrip().startswith("User-agent") or "User-agent" in live_robots[:200])
print()

# find local files whose normalized text matches live homepage
target = norm(live_home)
hits = []
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "_audit_run", "_audit_run2", "_audit_run3", "_audit_run4", "_audit_run5", "_audit", "_audit_tmp", "_audit_work", "__pycache__", "tmp")]
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(root, f)
        try:
            if os.path.getsize(p) > 200000:
                continue
            if norm(open(p, encoding="utf-8", errors="ignore").read()) == target:
                hits.append(p)
        except Exception:
            pass
print("local files matching live homepage exactly:", hits[:20], "count", len(hits))

print("\n--- root robots.txt first 200 ---")
print(open("robots.txt", encoding="utf-8", errors="ignore").read()[:200])
print("\n--- root sitemap.xml first 200 ---")
print(open("sitemap.xml", encoding="utf-8", errors="ignore").read()[:200])
print("\n--- content/robots.txt first 120 ---")
print(open("content/robots.txt", encoding="utf-8", errors="ignore").read()[:120])
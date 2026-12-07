import subprocess, hashlib, os, sys
BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["/", "/about.html", "/about", "/privacy.html", "/page08-electrical.html", "/page08-electrical",
         "/page500-story-home-journey.html", "/page01-afford", "/page01-afford.html", "/search.html", "/browse.html", "/glossary.html"]
os.makedirs("/tmp/livechk", exist_ok=True)
for i, p in enumerate(paths):
    url = BASE + (p if p != "/" else "")
    r = subprocess.run(["curl", "-sL", "-o", f"/tmp/livechk/{i}.html", "-w", "%{http_code} %{size_download} %{url_effective}", url],
                       capture_output=True, text=True, timeout=30)
    print(f"{p:<42} -> {r.stdout}")
    h = open(f"/tmp/livechk/{i}.html", encoding="utf-8", errors="ignore").read()
    print("   md5:", hashlib.md5(h.encode()).hexdigest()[:12], "title:", (h.split("<title>")[1].split("</title>")[0][:80] if "<title>" in h else "NO TITLE"))

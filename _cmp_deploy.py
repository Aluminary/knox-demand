import subprocess, hashlib, os, re
os.makedirs("/tmp/live2", exist_ok=True)
for d in ["5cd66aa1", "a2d8cfc8", "e70725fe", "e139562f"]:
    for p in ["/", "/page01-afford", "/about.html"]:
        url = f"https://{d}.knox-demand.pages.dev{p}"
        out = f"/tmp/live2/{d}_{p.strip('/').replace('/', '_') or 'home'}.html"
        r = subprocess.run(["curl", "-sL", "-o", out, "-w", "%{http_code} %{size_download}", url],
                           capture_output=True, text=True, timeout=30)
        try:
            h = open(out, encoding="utf-8", errors="ignore").read()
            t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
            t = re.sub(r"\s+", " ", t.group(1)).strip() if t else "NO TITLE"
            print(f"{d} {p:<18} -> {r.stdout:<16} md5={hashlib.md5(h.encode()).hexdigest()[:8]} title={t[:90]}")
        except FileNotFoundError:
            print(f"{d} {p:<18} -> {r.stdout}  (no body)")

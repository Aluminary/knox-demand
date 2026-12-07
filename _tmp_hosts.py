import subprocess, os, re, json

os.makedirs("_tmp_check", exist_ok=True)
hosts = ["e70725fe", "a2d8cfc8", "e139562f", "5cd66aa1"]
for h in hosts:
    for p in ["page01-afford", "about", "page08-electrical", "page500-story-home-journey", "search"]:
        out = f"_tmp_check/{h}_{p}.html"
        r = subprocess.run(["curl", "-sS", "-L", "-w", "\n%{http_code}", f"https://{h}.knox-demand.pages.dev/{p}"],
                           capture_output=True, text=True, timeout=30)
        body, _, code = r.stdout.rpartition("\n")
        title = re.search(r"<title>(.*?)</title>", body, re.S | re.I)
        title = re.sub(r"\s+", " ", title.group(1)).strip() if title else ""
        print(f"{h:10} {p:34} {code:>3} len={len(body):6} title={title[:70]}")
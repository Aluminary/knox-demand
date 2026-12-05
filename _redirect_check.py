import json, subprocess
from concurrent.futures import ThreadPoolExecutor

idx = json.load(open("_live_si.json", encoding="utf-8"))["pages"]
slugs = [p["slug"] for p in idx[:20]]

def check(s):
    out = subprocess.check_output([
        "curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{url_effective}",
        "https://5cd66aa1.knox-demand.pages.dev/" + s
    ]).decode()
    return s, out.strip()

with ThreadPoolExecutor(max_workers=10) as ex:
    for s, r in ex.map(check, slugs):
        print(f"{s:55s} {r}")

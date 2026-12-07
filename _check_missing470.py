import json, os, re, csv
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA}

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

si = json.load(open("search-index.json", encoding="utf-8-sig"))
si_slugs = set(p["slug"] for p in si["pages"])
root_html = [f for f in os.listdir(".") if f.endswith(".html")]
page_files = sorted(f for f in root_html if re.match(r"page\d+.*\.html$", f))
missing = [f for f in page_files if f[:-5] not in set(s[:-5] for s in si_slugs)]
print("missing pageNN:", len(missing))

def fetch(f):
    path = "/" + f[:-5]
    try:
        r = requests.get(BASE + path, timeout=25, headers=HDRS, allow_redirects=True)
        soup = BeautifulSoup(r.text, "html.parser")
        title = clean(soup.title.get_text() if soup.title else "")
        h1 = clean(soup.find("h1").get_text(" ", strip=True)) if soup.find("h1") else ""
        return {"file": f, "path": path, "http": r.status_code, "bytes": len(r.text),
                "title": title, "h1": h1, "is_home": title.startswith("Knox Demand | Every Homeowner")}
    except Exception as e:
        return {"file": f, "path": path, "http": "ERR", "bytes": 0, "title": "", "h1": "", "is_home": False, "error": str(e)}

results = []
with ThreadPoolExecutor(max_workers=24) as ex:
    futs = {ex.submit(fetch, f): f for f in missing}
    for i, fut in enumerate(as_completed(futs), 1):
        results.append(fut.result())
        if i % 100 == 0:
            print(i, "/", len(missing), flush=True)

print("\nSUMMARY:", len(results))
print("HTTP:", {k: sum(1 for r in results if r["http"] == k) for k in sorted({str(r["http"]) for r in results})})
print("soft-404 (homepage title):", sum(1 for r in results if r["is_home"]))
print("distinct titles:", sum(1 for r in results if not r["is_home"]))
print("bytes:", sorted({r["bytes"] for r in results})[:10], "...")
with open("_audit_missing_470_check.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["file", "path", "http", "bytes", "title", "h1", "is_home"])
    w.writeheader()
    for r in sorted(results, key=lambda x: x["file"]):
        w.writerow(r)
print("wrote _audit_missing_470_check.csv")
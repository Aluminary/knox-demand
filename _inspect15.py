import csv, os, requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))

def check(slug):
    try:
        r = requests.get(BASE + "/" + slug, timeout=25,
                         headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=True)
        soup = BeautifulSoup(r.text, "html.parser")
        return (slug, bool(soup.find("link", attrs={"rel": "canonical"})),
                bool(soup.find("meta", attrs={"property": "og:url"})))
    except Exception as e:
        return (slug, None, None)

sample = [r["Page"] for r in rows if r["Page"] not in ("index.html",)][:40]
with ThreadPoolExecutor(max_workers=10) as ex:
    res = list(ex.map(check, sample))
canon = sum(1 for _, c, o in res if c)
og = sum(1 for _, c, o in res if o)
print("sampled", len(res), "with canonical:", canon, "with og:url:", og)
print("missing canonical:", [s for s, c, o in res if not c][:20])
print("missing og:url count:", sum(1 for _, c, o in res if not o))
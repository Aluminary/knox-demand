import re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return None, str(e)

for slug in ["index.html", "page01-afford.html", "page100_home-repair-home-repairs.html", "page02-preapproval.html"]:
    st, body = fetch(BASE + "/" + slug)
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
    print("=" * 30, slug, "schema blocks:", len(schema))
    if schema:
        print(schema[0][:900])
    print()

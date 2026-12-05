import csv, json, os, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
print("first 20 slugs:", [r["slug"] for r in rows[:20]])


def fetch(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")


def ld_nodes(html):
    nodes = []
    for b in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            j = json.loads(b)
        except Exception:
            continue
        stack = [j]
        while stack:
            n = stack.pop()
            if isinstance(n, dict):
                if n.get("@graph"):
                    stack.extend(n["@graph"])
                else:
                    nodes.append(n)
            elif isinstance(n, list):
                stack.extend(n)
    return nodes


for slug in ["page23_hvac-furnace-repair.html", "page100_appliances-appliance-repairs-near-me.html",
            "page19-bed-bug-bites.html", "page01-afford.html"]:
    print("\n=====", slug, "=====")
    html = fetch(slug)
    title = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    print("page title:", re.sub(r"\s+", " ", title.group(1)).strip() if title else None)
    for n in ld_nodes(html):
        print(json.dumps(n, indent=1)[:1800])
        print("---")
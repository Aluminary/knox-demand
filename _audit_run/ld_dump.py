import urllib.request, re, json

def get(path):
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev" + path,
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

for slug in ["page19-bed-bug-bites.html", "page04-hvac-filter.html", "index.html"]:
    html = get("/" + slug)
    print(f"\n===== {slug} =====")
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        raw = m.group(1).strip()
        print("raw len:", len(raw))
        try:
            o = json.loads(raw)
            print(json.dumps(o, indent=1)[:1500])
        except Exception as e:
            print("PARSE ERROR:", e)
            print(raw[:500])
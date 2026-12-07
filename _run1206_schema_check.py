import re, json, requests
BASE = "https://knox-demand.pages.dev"
h = requests.get(BASE + "/page01-afford", timeout=30).text
print("len", len(h))
print("title:", re.search(r"<title[^>]*>(.*?)</title>", h, re.S|re.I).group(1).strip())
m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S|re.I)
print("meta len:", len(m.group(1)) if m else None)
print("h1:", re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S|re.I)[:2])
for b in re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", h, re.S|re.I):
    d = json.loads(b)
    print("LD keys:", list(d)[:6], "type:", d.get("@type"), "graph:", len(d.get("@graph", [])) if isinstance(d.get("@graph"), list) else "-")
    if d.get("@graph"):
        print("types:", [n.get("@type") for n in d["@graph"]])
    else:
        print("types:", [d.get("@type")])
    s = json.dumps(d)
    print("bad host:", "https://https://" in s, "len", len(s))

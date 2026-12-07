import re, json, requests, collections
BASE = "https://knox-demand.pages.dev"
paths = ["/", "/page01-afford", "/page05-unclog-sink", "/page19-bed-bug-bites", "/page08-electrical",
         "/page500-story-home-journey", "/about", "/search", "/browse", "/glossary"]
for p in paths:
    h = requests.get(BASE + p, timeout=30).text
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S|re.I)
    t = re.sub(r"\s+", " ", t.group(1)).strip() if t else "NONE"
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S|re.I)
    meta = m.group(1) if m else ""
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S|re.I)
    types = []
    bad = 0
    for b in re.findall(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", h, re.S|re.I):
        try:
            d = json.loads(b)
            nodes = d.get("@graph", []) if isinstance(d, dict) and isinstance(d.get("@graph"), list) else [d]
            for n in nodes:
                if isinstance(n, dict) and n.get("@type"):
                    types.append(n["@type"] if isinstance(n["@type"], str) else ",".join(map(str, n["@type"])))
            if "https://https://" in json.dumps(d):
                bad += 1
        except Exception:
            bad += 1
    print(f"{p:<42} len={len(h):<5} H1={len(h1)} meta={len(meta):<3} LDbad={bad} types={sorted(set(types))}")
    print(f"   TITLE: {t[:110]}")

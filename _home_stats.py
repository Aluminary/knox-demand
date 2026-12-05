import urllib.request, re, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=25) as r:
    s = r.read().decode("utf-8", "replace")
t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
md = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', s, re.S|re.I)
h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S|re.I)
lds = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', s, re.S|re.I)
types = []
for b in lds:
    try:
        d = json.loads(b.strip())
        types.append(d.get("@type") if isinstance(d, dict) else [x.get("@type") for x in d])
    except Exception:
        types.append("INVALID")
print("title:", re.sub(r"\s+"," ",t.group(1)).strip() if t else None)
print("title_len:", len(re.sub(r"\s+"," ",t.group(1)).strip()) if t else 0)
print("meta_len:", len(md.group(1)) if md else 0)
print("h1:", len(h1), [re.sub(r"<[^>]+>","",x).strip()[:60] for x in h1])
print("schema blocks:", len(lds), types)
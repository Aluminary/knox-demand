import re, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", "ERR"), ""

def title(h):
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

for h in ["5cd66aa1", "a2d8cfc8"]:
    for p in ["page500-story-home-journey.html", "page501-story-home-fixes-planting.html"]:
        st, body = get(f"https://{h}.knox-demand.pages.dev/{p}")
        print(h, p, st, repr(title(body)[:80]))
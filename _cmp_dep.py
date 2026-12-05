import urllib.request, re

def title_of(path):
    req = urllib.request.Request("https://" + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            s = r.read().decode("utf-8", "replace")
            m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
            return len(s), (re.sub(r"\s+", " ", m.group(1)).strip() if m else "NO TITLE")
    except Exception as e:
        return -1, str(e)[:60]

for host in ["3cae537a", "e70725fe", "a2d8cfc8", "5cd66aa1"]:
    print("==", host)
    for p in ["/", "/page100_exterior-exterior-repair-cost.html", "/page232_DIY-diy.html", "/page500-story-home-journey.html", "/about.html", "/glossary.html", "/search-index.json"]:
        n, t = title_of(f"https://{host}.knox-demand.pages.dev{p}")
        print(f"  {p:52} {n:7} {t[:70]}")
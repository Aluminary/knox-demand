import re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
tests = [
 "page100_exterior-exterior-repair-cost",
 "page113_foundation-foundation-repair",
 "page134_septic-septic-repair",
 "about",
 "browse",
 "glossary",
 "search",
 "page500-story-home-journey.html.html",
 "page08-electrical",
 "home",
]
for p in tests:
    url = BASE + "/" + p
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read(300000).decode("utf-8", "replace")
            status = r.status
            final = r.geturl()
    except Exception as e:
        print(p, "ERR", e)
        continue
    t = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S | re.I)
    print(f"{p[:55]:55} {status} {final[-70:]}")
    print("   title:", re.sub(r"\s+", " ", t.group(1)).strip()[:110] if t else None)
    print("   h1:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h1.group(1))).strip()[:110] if h1 else None)
    print("   ld:", raw.count("application/ld+json"), "size:", len(raw))
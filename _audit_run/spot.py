import re, os, json

for f in ["about.html", "glossary.html", "search.html", "page08-electrical.html",
          "page01-afford.html", "page04-hvac-filter.html", "page19-bed-bugs.html",
          "page500-story-home-journey.html.html"]:
    p = os.path.join("content", f)
    if not os.path.exists(p):
        print("MISSING", f); continue
    html = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    m = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', html, re.S | re.I)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    ld = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I)
    print(f"\n=== {f}  ({os.path.getsize(p)} bytes) ===")
    print("  title:", (t.group(1).strip() if t else "NONE")[:90])
    print("  meta desc:", len(m), "|", (m[0][:110] if m else "NONE"))
    print("  h1:", len(h1), "|", (re.sub(r"\s+", " ", h1[0])[:80] if h1 else "NONE"))
    print("  jsonld blocks:", len(ld), [len(x) for x in ld])
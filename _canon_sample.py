import urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
pages = ["index.html", "page01-afford.html", "page04-hvac-filter.html", "page19-bed-bug-bites.html",
         "page21-mattress.html", "page23_hvac-furnace-repair.html", "page100_exterior-exterior-repair-cost.html",
         "page150_water-water-repair-guide.html", "page232_DIY-diys-near-me.html", "search.html"]
for p in pages:
    req = urllib.request.Request(BASE + "/" + p, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            s = r.read().decode("utf-8", "replace")
        print(f"{p:52} canonical={len(re.findall(r'rel=[\"\']canonical', s, re.I))} ogurl={len(re.findall(r'og:url', s, re.I))} robots={len(re.findall(r'name=[\"\']robots', s, re.I))}")
    except Exception as e:
        print(p, "ERR", e)
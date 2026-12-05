import requests, json, re
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for u in [BASE + "/", BASE + "/page01-afford.html", BASE + "/page01-afford", BASE + "/search-index.json", BASE + "/search.html"]:
    try:
        r = requests.get(u, timeout=30, allow_redirects=True)
        print("=" * 80)
        print(u, "->", r.status_code, r.url, "len", len(r.content))
        print("x-robots:", r.headers.get("x-robots-tag"))
        ct = r.headers.get("content-type", "")
        if "json" in ct:
            d = r.json()
            print("SI pages:", len(d.get("pages", [])) if isinstance(d, dict) else "n/a")
            if isinstance(d, dict) and "pages" in d:
                print("first:", d["pages"][0]["slug"], "last:", d["pages"][-1]["slug"])
                print("search.html in SI:", any(p["slug"] == "search.html" for p in d["pages"]))
        else:
            t = r.text
            m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
            print("title:", (m.group(1) if m else "NONE")[:120])
            print("has h1:", bool(re.search(r"<h1", t, re.I)), "h1 count:", len(re.findall(r"<h1", t, re.I)))
            print("body head:", re.sub(r"\s+", " ", t[:300]))
    except Exception as e:
        print("=" * 80)
        print(u, "ERR", type(e).__name__, e)

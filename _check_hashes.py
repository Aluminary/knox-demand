import json, os, re, urllib.request

def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", "ERR"), str(e)

def title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

for f in ["page100_exterior-exterior-repair-cost.html", "page142_appliances-appliance-repair-checklist.html", "about.html", "glossary.html", "index.html"]:
    if os.path.exists(f):
        h = open(f, encoding="utf-8", errors="ignore").read()
        print("LOCAL", f, "=>", title(h)[:90])
    else:
        print("LOCAL", f, "=> MISSING")

print()
for h in ["5cd66aa1", "e70725fe", "a2d8cfc8", "49ac77ed"]:
    st, body = get(f"https://{h}.knox-demand.pages.dev/search-index.json")
    n = "?"
    if st == 200:
        try:
            n = len(json.loads(body)["pages"])
        except Exception as e:
            n = "parse-err"
    print(f"{h}: search-index {st} entries={n}")

print()
for path in ["about.html", "glossary.html", "page100_exterior-exterior-repair-cost.html"]:
    for h in ["5cd66aa1", "e70725fe"]:
        st, body = get(f"https://{h}.knox-demand.pages.dev/{path}")
        print(f"{h} {path:48} {st} {title(body)[:80]!r}")
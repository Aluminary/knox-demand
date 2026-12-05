import json, re

r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
for s in ["index.html", "page01-afford.html", "page02-preapproval.html", "page16-pipe.html", "page18-winterize.html"]:
    x = next(y for y in r if y["slug"] == s)
    print(s, "h1_count=", x["h1_count"], "h1=", repr(x["h1"][:200]))

html = open("_p01live.html", encoding="utf-8", errors="replace").read()
print("\n<h1 count in live p01:", html.lower().count("<h1"))
for m in re.finditer(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I):
    print("H1:", repr(m.group(1)[:200]))
print("\n'Knox Demand' occurrences:", html.count("Knox Demand"))
i = html.find("Knox Demand</h1>")
print("index of 'Knox Demand</h1>':", i)
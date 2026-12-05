import json

si = json.load(open(r"C:\Users\Nathans first comput\knox\_live_si.json", encoding="utf-8"))["pages"]
for s in ["page06-electrical.html", "page08-electrical.html", "page01-afford.html", "page19-bed-bug-bites.html"]:
    p = next((x for x in si if x["slug"] == s), None)
    print("\n", s)
    print(json.dumps(p, indent=1, ensure_ascii=False) if p else "NOT IN INDEX")
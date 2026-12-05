import json
si = json.load(open(r"C:\Users\Nathans first comput\knox\_live_si.json", encoding="utf-8"))["pages"]
for s in ["index.html", "page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html",
          "page04-hvac-filter.html", "page05-unclog-sink.html", "page06-electrical.html", "page08-electrical.html"]:
    p = next((x for x in si if x["slug"] == s), None)
    print(s, "->", "MISSING" if not p else repr(p.get("description", "")[:120]))
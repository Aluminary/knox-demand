import json

si = json.load(open(r"C:\Users\Nathans first comput\knox\_live_si.json", encoding="utf-8"))["pages"]
nonempty = [(p["slug"], p.get("title", "")[:70], len(p.get("description", ""))) for p in si if p.get("description", "").strip()]
print("non-empty descriptions:", len(nonempty))
for x in nonempty:
    print(x)
print("\nfirst 30 slugs:")
print([p["slug"] for p in si[:30]])
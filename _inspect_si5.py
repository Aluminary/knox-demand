import json
d = json.load(open("/tmp/si_live.json"))
pages = d["pages"]
print("total", len(pages))
for i in list(range(0, 25)) + list(range(685, 692)):
    print(i, json.dumps(pages[i], ensure_ascii=False)[:220])
print("\nindices with id:", [(i, pages[i].get("id")) for i in range(len(pages)) if pages[i].get("id") is not None])
print("\nlast 5 keys:", [sorted(p.keys()) for p in pages[-5:]])

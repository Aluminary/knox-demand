import json
si = json.load(open("/tmp/si.json"))["pages"]
print("entries:", len(si))
print("empty titles:", sum(1 for p in si if not (p.get("title") or "").strip()))
print("empty descriptions:", sum(1 for p in si if not (p.get("description") or "").strip()))
print("empty keywords:", sum(1 for p in si if not (p.get("keywords") or "").strip()))
print("description len avg:", round(sum(len(p.get("description") or "") for p in si) / len(si), 1))
print("nonempty desc examples:")
for p in si:
    if p.get("description"):
        print(" ", p["slug"], "|", p["description"][:100])
        if sum(1 for q in si if q.get("description")) > 21:
            pass
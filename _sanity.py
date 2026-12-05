import json
D = json.load(open("_audit_live_final.json"))
fb = [r for r in D if r["fallback"] and r["path"] != "index.html"]
real = [r for r in D if not r["fallback"] and r["path"] != "index.html"]
print("fb bytes:", sorted(set(r["bytes"] for r in fb))[:10], "count", len(fb))
print("real bytes near 7188:", sum(1 for r in real if r["bytes"] > 7000))
print("fb all homepage title:", all(r["title"].startswith("Knox Demand | Every Homeowner") for r in fb))
print("real min bytes:", min(r["bytes"] for r in real), "max:", max(r["bytes"] for r in real))
print("real with bytes<1500:", [(r["path"], r["bytes"]) for r in real if r["bytes"] < 1500][:10])
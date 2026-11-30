import json, sys

path = sys.argv[1] if len(sys.argv) > 1 else "search-index.json"
with open(path) as f:
    data = json.load(f)

print("type:", type(data).__name__)
if isinstance(data, dict):
    print("keys:", list(data.keys())[:30])
    for k in list(data.keys())[:5]:
        print(k, "=", str(data[k])[:200])
elif isinstance(data, list):
    print("len:", len(data))
    print("sample:", data[:3])

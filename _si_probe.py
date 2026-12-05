import json, sys

for f in ["search-index.json", "si.json", "site_si.json", "live_si.json", "search2.json"]:
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print(f, "ERR", e); continue
    print("=" * 60)
    print(f, "type", type(d).__name__, "len", len(d) if hasattr(d, "__len__") else "?")
    if isinstance(d, dict):
        print("keys:", list(d.keys())[:10])
    if isinstance(d, list):
        print("first:", json.dumps(d[:2], indent=1)[:1200])
    else:
        s = json.dumps(d, indent=1)[:800]
        print(s)

import json, os, collections

for path in ["_audit_dec06_full.json", "_audit_5cd66aa1_20261206_1820.json", "_audit_5cd66aa1_20261206_1820_summary.json"]:
    print("\n=====", path, os.path.getsize(path))
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        print("ERR", repr(e)); continue
    if isinstance(d, dict):
        print("dict keys:", list(d.keys())[:20])
        for k in list(d.keys())[:3]:
            v = d[k]
            print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else v)
        rows = d.get("pages") or d.get("results") or d.get("rows") or []
    else:
        rows = d
    print("rows:", len(rows))
    if rows:
        print("first keys:", list(rows[0].keys()))
        print("first:", json.dumps(rows[0], ensure_ascii=False)[:500])

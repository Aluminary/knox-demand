import json, os

base = r"C:\Users\Nathans first comput\knox"
d = json.load(open(os.path.join(base, "_live_audit_1204_fresh.json"), encoding="utf-8"))
print("audit len", len(d))
print("keys", list(d[0].keys()) if isinstance(d, list) and d else type(d))
si = json.load(open(os.path.join(base, "_live_si.json"), encoding="utf-8"))
print("si type", type(si), "keys", list(si.keys()) if isinstance(si, dict) else len(si))
pages = si["pages"] if isinstance(si, dict) else si
print("index entries", len(pages))
print("sample page keys", pages[0].keys() if pages else None)
print(json.dumps(pages[0], indent=1)[:900])
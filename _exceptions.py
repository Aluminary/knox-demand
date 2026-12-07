import json, os

root = r"C:\Users\Nathans first comput\knox"
data = json.load(open(os.path.join(root, "_audit_dec06_full.json"), encoding="utf-8"))

def f(s, k):
    p = data[s].get("p") or {}
    return p.get(k)

issues = []
for s, d in data.items():
    p = d.get("p") or {}
    flags = []
    if d["status"] != 200:
        flags.append("HTTP %d" % d["status"])
    if d.get("soft") and s != "index.html":
        flags.append("soft 404 (homepage body)")
    if not p.get("title"):
        flags.append("no title")
    if not p.get("h1"):
        flags.append("no H1")
    if p.get("h1n") not in (0, 1):
        flags.append("multiple H1")
    if not p.get("meta"):
        flags.append("meta MISSING")
    elif len(p["meta"]) < 150:
        flags.append("meta %d chars" % len(p["meta"]))
    if not p.get("blocks"):
        flags.append("no schema")
    if p.get("bad"):
        flags.append("schema malformed host")
    if not p.get("canon"):
        flags.append("no canonical")
    if len(p.get("title") or "") > 60:
        flags.append("title %d" % len(p["title"]))
    if flags:
        issues.append((s, flags))

print("pages with >=1 issue:", len(issues), "of", len(data))
for s, flags in sorted(issues, key=lambda x: (x[0])):
    p = data[s].get("p") or {}
    title = (p.get("title") or "")[:70]
    meta = "MISSING" if not p.get("meta") else "%d" % len(p["meta"])
    schema = "none" if not p.get("blocks") else ("BAD" if p.get("bad") else "%d ok" % p["blocks"])
    h1 = p.get("h1n", 0)
    print(f'| {s} | {data[s]["status"]} | {title} | {h1} | {meta} | {schema} | {"; ".join(flags)} |')

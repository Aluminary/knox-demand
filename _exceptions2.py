import json, os

root = r"C:\Users\Nathans first comput\knox"
data = json.load(open(os.path.join(root, "_audit_dec06_full.json"), encoding="utf-8"))

rows = []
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
    if not p.get("blocks"):
        flags.append("no schema")
    if p.get("bad"):
        flags.append("schema host malformed")
    if len(p.get("title") or "") > 60:
        flags.append("title %d chars" % len(p["title"]))
    if flags:
        rows.append((s, d, p, flags))

print("rows:", len(rows))
for s, d, p, flags in sorted(rows):
    title = (p.get("title") or "")[:75]
    meta = "MISSING" if not p.get("meta") else "%d chars" % len(p["meta"])
    if not p.get("blocks"):
        schema = "none"
    elif p.get("bad"):
        schema = "1 malformed"
    else:
        schema = "%d ok" % p["blocks"]
    print(f'| {s} | {d["status"]} | {title} | {p.get("h1n",0)} | {meta} | {schema} | {"; ".join(flags)} |')

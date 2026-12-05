import json, os

os.chdir(r"C:\Users\Nathans first comput\knox")
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
by = {x["slug"]: x for x in r}
meta_missing = {"page07-toilet.html","page02-preapproval.html","page10-roof-gut.html","page13-safety.html","page09-hvac-system.html","page05-unclog-sink.html","page06-electrical.html","page01-afford.html","page03-leaky-faucet.html","page15-checklist.html","page11-lawn.html","page16-pipe.html","page12-pests.html","page14-paint.html","page17-bathroom-sink.html"}
schema_bad = {"page13-safety.html","page15-checklist.html","page16-pipe.html","page09-hvac-system.html","page06-electrical.html","page12-pests.html","page10-roof-gut.html","page07-toilet.html","index.html","page11-lawn.html","page19-garden-bed.html","page17-bathroom-sink.html","page20-toddler-bed.html","page19-bed-bug-bites.html","page21-mattress.html","page18-winterize.html","page14-paint.html"}
slugs = sorted(meta_missing | schema_bad, key=lambda s: (s != "index.html", s))
print("UNION", len(slugs))
for s in slugs:
    x = by[s]
    meta = "MISSING" if not (x.get("meta_desc") or "").strip() else "OK" + str(len(x["meta_desc"]))
    schema = "BADURL" if s in schema_bad else "OK:" + "/".join(x["ld_types"])
    issues = []
    if s in meta_missing: issues.append("meta_missing")
    if s in schema_bad: issues.append("schema_bad_url")
    print(s + " || " + str(x["status"]) + " || " + (x["title"] or "")[:80] + " || " + (x["h1"] or "")[:80] + " || " + meta + " || " + schema + " || " + ",".join(issues))
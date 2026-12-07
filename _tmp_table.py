import csv, collections, json

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]

def trunc(s, n=70):
    s = (s or "").replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"

print("Total:", len(rows), "OK:", len(rows) - len(probs), "Issues:", len(probs))
print("HTTP 200:", sum(1 for r in rows if r["http"] == "200"))
print("Soft 404:", sum(1 for r in rows if "soft 404" in r["status"]))
print("No meta:", sum(1 for r in rows if "no meta description" in r["status"]))
print("Bad JSON-LD host:", sum(1 for r in rows if "malformed JSON-LD host" in r["status"]))
print("Not in SI:", sum(1 for r in rows if "not in search-index" in r["status"]))
print("Title mismatch:", sum(1 for r in rows if "differs from search-index" in r["status"]))
print("Title>60:", sum(1 for r in rows if "title " in r["status"] and ">60" in r["status"]))
print("No H1:", sum(1 for r in rows if "no H1" in r["status"]))
print("Multi H1:", sum(1 for r in rows if "H1s" in r["status"] or "H1>1" in r["status"]))

titles = collections.Counter(r["title"] for r in rows)
dup = sum(1 for t, n in titles.items() if n > 1)
print("\nDistinct titles:", len(titles), "Duplicate-title pages:", sum(n for t, n in titles.items() if n > 1), "Groups:", dup)
print("Top groups:")
for t, n in titles.most_common(6):
    print(" ", n, "|", t[:90])

print("\n--- TABLE ---")
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in probs:
    h1 = f"{r['h1_count']}: {trunc(r['h1'], 60)}" if r["h1"] else f"{r['h1_count']}"
    meta = f"{r['meta_len']} chars" if r["meta"] else "missing"
    schema = f"{r['ld_valid']} valid" + (f"; {', '.join(json.loads('[' + r['ld_types'].replace('; ', '","') + ']')) if r['ld_types'] else ''}" if False else f"{r['ld_valid']} valid; {r['ld_types'].replace('; ', ', ')}")
    print(f"| {r['path']} | {r['http']} | {trunc(r['title'], 90)} | {h1} | {meta} | {schema} | {r['status'].replace('|', '/')} |")

print("\n--- ALL OK SAMPLE ---")
print("OK count:", len(rows) - len(probs))
print("SI-referenced OK:", sum(1 for r in rows if r["status"] == "OK" and r["slug"]))
import json, collections, csv

d = json.load(open("_audit_run/full.json", encoding="utf-8"))
ok = [r for r in d if r["status"] == 200]
print("pages:", len(d), "| 200:", len(ok), "| non-200:", len(d) - len(ok))
print("status:", dict(collections.Counter(r["status"] for r in d)))

def rng(vals, lo, hi):
    return sum(1 for v in vals if lo <= v <= hi)

tl = [r["tlen"] for r in ok]
ml = [r["mlen"] for r in ok]
print(f"\nTITLE len: min={min(tl)} max={max(tl)} avg={sum(tl)/len(tl):.1f} | in 50-60: {rng(tl,50,60)}/{len(tl)}")
print(f"META  len: min={min(ml)} max={max(ml)} avg={sum(ml)/len(ml):.1f} | in 150-160: {rng(ml,150,160)}/{len(ml)}")
print("missing meta:", sum(1 for r in ok if r["mlen"] == 0))
print("meta <150:", sum(1 for r in ok if 0 < r["mlen"] < 150))
print("meta >160:", sum(1 for r in ok if r["mlen"] > 160))

print("\nH1 missing:", sum(1 for r in ok if not r["h1"]))
print("multiple H1:", [r["slug"] for r in ok if r["h1count"] > 1])
print("missing canonical:", [r["slug"] for r in ok if not r["canon"]])
print("multiple canonical:", [r["slug"] for r in ok if r["cancount"] > 1])
hosts = collections.Counter(r["canon"].split("/")[2] if r["canon"] else "" for r in ok)
print("canonical hosts:", hosts.most_common(5))
print("duplicate meta desc tags:", [r["slug"] for r in ok if r["mdcount"] > 1])
print("duplicate og:type:", [r["slug"] for r in ok if r["ogtype"] > 1])
print("JSON-LD blocks:", dict(collections.Counter(r["ld"] for r in ok)))
print("invalid JSON-LD:", sum(r["invalid"] for r in ok))
print("no schema:", [r["slug"] for r in ok if r["ld"] == 0])
print("schema types:", collections.Counter(tuple(r["types"]) for r in ok).most_common(8))

print("\n=== FAILING PAGES ===")
fails = [r for r in ok if not (50 <= r["tlen"] <= 60) or not (150 <= r["mlen"] <= 160) or not r["h1"] or not r["ld"] or r["invalid"] or r["mdcount"] > 1 or r["ogtype"] > 1 or r["cancount"] != 1]
print("pages with any issue:", len(fails))
print("  title fail:", sum(1 for r in ok if not (50 <= r["tlen"] <= 60)))
print("  meta fail:", sum(1 for r in ok if not (150 <= r["mlen"] <= 160)))
print("  h1 fail:", sum(1 for r in ok if not r["h1"]))
print("  schema fail:", sum(1 for r in ok if not r["ld"] or r["invalid"]))
print("  canon fail:", sum(1 for r in ok if r["cancount"] != 1))
print("  dup fail:", sum(1 for r in ok if r["mdcount"] > 1 or r["ogtype"] > 1))

with open("_audit_run/audit_table.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"])
    for r in sorted(ok, key=lambda x: x["slug"]):
        w.writerow([
            r["slug"], r["status"], r["title"][:70], r["h1"][:60],
            ("Y" if 150 <= r["mlen"] <= 160 else f"N({r['mlen']})"),
            ",".join(r["types"]) or "NONE", "PASS" if r not in fails else "CHECK",
        ])
print("\nCSV: _audit_run/audit_table.csv")
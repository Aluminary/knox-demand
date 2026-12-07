import csv

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final2.csv", encoding="utf-8-sig")))
bad = [r for r in rows if r["status"] != "OK"]

def trunc(s, n=70):
    s = s.replace("|", "/")
    return s if len(s) <= n else s[:n - 1] + "…"

print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in bad:
    meta = "MISSING (0)" if int(r["meta_len"]) == 0 else f"{trunc(r['meta'], 60)} ({r['meta_len']})"
    h1 = f"{trunc(r['h1'], 60)} ({r['h1_count']})" if r["h1_count"] else "NONE (0)"
    print(f"| {r['path']} | {r['http']} | {trunc(r['title'], 80)} | {h1} | {meta} | {trunc(r['schema'], 80)} | {r['status']} |")

print("\nCounts:", len(rows), "OK:", sum(1 for r in rows if r["status"] == "OK"), "bad:", len(bad))
import csv
import json
import os
from collections import Counter

rows = list(csv.DictReader(open("tmp/audit_5cd_20261206_2020.csv", encoding="utf-8-sig")))
issues = [r for r in rows if r["status"] != "OK"]
ok = [r for r in rows if r["status"] == "OK"]

print("TOTAL", len(rows))
print("OK", len(ok), "ISSUES", len(issues))
print("TITLE LEN DIST", Counter("<50" if 0 < int(r["title_len"]) < 50 else "50-60" if 50 <= int(r["title_len"]) <= 60 else ">60" for r in rows))
print("OK TITLE <50", sum(1 for r in ok if int(r["title_len"]) < 50))
print("ISSUE TITLE <50", sum(1 for r in issues if int(r["title_len"]) < 50))
print("NO META", sum(1 for r in rows if not r["meta"]))
print("BAD HOST", sum(1 for r in rows if r["ld_bad_hosts"] not in ("0", "")))
print("NOT IN SI", sum(1 for r in rows if "not in search-index" in r["status"]))
print("SOFT404", sum(1 for r in rows if "soft 404" in r["status"]))
print("NO H1", sum(1 for r in rows if r["h1_count"] == "0"))
print("MULTI H1", sum(1 for r in rows if int(r["h1_count"]) > 1))
print("TITLE>60", sum(1 for r in rows if int(r["title_len"]) > 60))
bad = [r for r in rows if r["ld_bad_hosts"] not in ("0", "")]
print("BAD HOST PAGES", len(bad), "in issues", sum(1 for r in bad if r["status"] != "OK"))
print("BAD HOST NOT IN ISSUES", [r["path"] for r in bad if r["status"] == "OK"])

missing = sorted({r["path"] for r in issues if "not in search-index" in r["status"]})
print("\nMISSING FROM SI", len(missing))
print(missing)

# markdown table
lines = []
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in issues:
    title = r["title"] or "NO TITLE"
    if len(title) > 90:
        title = title[:87] + "..."
    schema = f"OK {r['ld_valid']}"
    if r["ld_types"]:
        schema += f" ({r['ld_types']})"
    if r["ld_bad_hosts"] not in ("0", ""):
        schema += f" + {r['ld_bad_hosts']} bad host"
    if r["ld_valid"] == "0":
        schema = "NONE"
    meta = "MISSING" if not r["meta"] else f"{r['meta_len']}c"
    h1 = r["h1_count"]
    status = r["status"].replace("|", "/")
    lines.append(f"| `{r['path']}` | {r['http']} | {title} ({r['title_len']}) | {h1} | {meta} | {schema} | {status} |")

open("tmp/report_table.md", "w", encoding="utf-8").write("\n".join(lines))
print("\nTABLE LINES", len(lines))
print("\n".join(lines[:6]))
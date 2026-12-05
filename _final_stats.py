import csv, os
from collections import Counter

OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
print("rows:", len(rows))
print("canonical non-empty:", sum(1 for r in rows if r.get("canonical")))
print("status:", Counter(r["status"] for r in rows))
print("h1 counts:", Counter(r["h1_count"] for r in rows))
print("meta missing:", sum(1 for r in rows if not r["meta"]))
print("meta 150-160:", [(r["slug"], r["meta_len"]) for r in rows if r["meta_len"] and 150 <= int(r["meta_len"]) <= 160])
print("unique titles:", len({r["title"] for r in rows}))
print("ld blocks:", Counter(r["ld_blocks"] for r in rows))
print("ld bad:", sum(int(r["ld_bad"]) for r in rows))
print("types top:", Counter(r["types"] for r in rows).most_common(10))
malformed = {"index.html", "page06-electrical.html", "page07-toilet.html", "page09-hvac-system.html",
             "page10-roof-gut.html", "page11-lawn.html", "page12-pests.html", "page13-safety.html",
             "page14-paint.html", "page15-checklist.html", "page16-pipe.html", "page17-bathroom-sink.html",
             "page18-winterize.html", "page19-bed-bug-bites.html", "page19-garden-bed.html",
             "page20-toddler-bed.html", "page21-mattress.html"}
no_meta = {r["slug"] for r in rows if not r["meta"]}
failing = malformed | no_meta | {r["slug"] for r in rows if r["h1_count"] != "1"}
passing = [r for r in rows if r["slug"] not in failing]
print("failing:", len(failing), "passing:", len(passing))
print("passing types:", Counter(r["types"] for r in passing))
print("passing articles missing image/date check (sample):", sum(1 for r in passing if "Article" in r["types"]))
import json, csv
rows=json.load(open("_cron_final.json", encoding="utf-8"))

def schema_label(r):
    t=r["types"]
    if t==["Organization","Article"]: return "Organization + Article"
    if t==["Article"]:
        return "Article (4 fields)" if r["article_fields"]>=4 else "Article (2 fields)"
    if t==["FAQPage"]:
        return "FAQPage (2 Q&A)" if r["qa"]==2 else "FAQPage (empty)"
    if t==["SearchPage"]: return "SearchPage"
    return " + ".join(map(str,t))

def meta_label(r):
    if not r["meta"]: return "MISSING (broken <meta tag)"
    return f"OK ({r['meta_len']})"

def status(r):
    issues=[]
    if r["slug"]=="search.html": issues.append("NO_H1")
    if not r["meta"]: issues.append("NO_META")
    if r["urlbug"]: issues.append("JSON_URL_BUG")
    if r["slug"]=="search.html": issues.append("NOT_IN_INDEX")
    return "OK" if not issues else "; ".join(issues)

out=[]
for r in rows:
    out.append({
        "Page": r["slug"],
        "HTTP": r["status"],
        "Title": r["title"],
        "H1": f"{r['h1']} — {r['h1text']}" if r["h1text"] else str(r["h1"]),
        "Meta": meta_label(r),
        "Schema": schema_label(r),
        "Status": status(r),
    })

with open("_cron_report_rows.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f, fieldnames=["Page","HTTP","Title","H1","Meta","Schema","Status"])
    w.writeheader(); w.writerows(out)

print("total rows:", len(out))
print("\n-- exception rows --")
for r in out:
    if r["Status"]!="OK":
        print(f'{r["Page"]} | {r["HTTP"]} | {r["Title"][:70]} | {r["H1"][:50]} | {r["Meta"][:30]} | {r["Schema"][:30]} | {r["Status"]}')
print("\n-- status counts --")
from collections import Counter
print(Counter(r["Status"] for r in out))
print("\n-- schema labels --")
print(Counter(r["Schema"] for r in out))
print("\n-- meta lengths --")
print(Counter(r["Meta"] for r in out).most_common(10))
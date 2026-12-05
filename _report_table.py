import csv, os, re

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
bad = [r for r in rows if r["Status"] != "OK"]
print("ISSUE COUNT", len(bad))
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(bad, key=lambda x: x["Page"]):
    def clean(s):
        s = (s or "").replace("|", "/").replace("\n", " ").strip()
        return s if len(s) <= 90 else s[:87] + "..."
    meta = r["Meta"] or "— MISSING —"
    print("| %s | %s | %s | %s | %s | %s | %s |" % (
        r["Page"], r["HTTP"], clean(r["Title"]), clean(r["H1"]), clean(meta),
        clean(r["Schema"]), r["Status"] + " (" + r["Issues"] + ")"))

print("\nBAD URL PAGES:", sum(1 for r in rows if "BAD_JSONLD_URL" in r["Issues"]))
print("NO META PAGES:", sum(1 for r in rows if "NO_META" in r["Issues"]))
print("BOTH:", sum(1 for r in rows if "BAD_JSONLD_URL" in r["Issues"] and "NO_META" in r["Issues"]))
print("CLEAN:", sum(1 for r in rows if r["Status"] == "OK"))
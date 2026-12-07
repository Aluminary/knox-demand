import csv, os, re, urllib.request, html as htmlmod

ROOT = r"C:/Users/Nathans first comput/knox"
rows = list(csv.DictReader(open(os.path.join(ROOT, "_audit_5cd66aa1_20261206.csv"), encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]
soft = [r for r in probs if "soft 404" in r["status"]]
other = [r for r in probs if "soft 404" not in r["status"]]
print("TOTAL", len(rows), "PROBLEMS", len(probs), "SOFT", len(soft), "OTHER", len(other))

def trunc(s, n=90):
    s = (s or "").replace("\n", " ").strip()
    return s if len(s) <= n else s[:n-1] + "…"

print("\n=== OTHER (non-soft-404) ===")
for r in other:
    print("|", r["path"], "|", r["http"], "|", trunc(r["title"], 80), "| H1:", r["h1_count"], "|", "META:" + (trunc(r["meta"], 40) if r["meta"] else "MISSING"), "| SCHEMA:", trunc(r["schema"], 60), "|", r["status"])

print("\n=== SOFT 404 ===")
for r in soft:
    print("|", r["path"], "|", r["http"], "| served:", trunc(r["title"], 60), "| H1:", r["h1_count"], "|", r["status"])

# verify malformed <meta prefix on no-meta pages
BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
print("\n=== description snippet for no-meta pages ===")
for r in other:
    if "no meta description" in r["status"]:
        path = r["path"]
        if not path.endswith(".html"):
            path += ".html"
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                html = resp.read().decode("utf-8", "replace")
            i = html.lower().find('name="description"')
            print(f"{path:<40} idx={i} snippet={html[max(0,i-40):i+180]!r}")
        except Exception as e:
            print(path, "ERR", e)
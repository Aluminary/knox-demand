import os, re, json
from collections import Counter

# Run from knox dir; content/ is relative to knox
base = "content"
html_files = []
for dirpath, _, filenames in os.walk(base):
    for fn in filenames:
        if fn.endswith(".html"):
            html_files.append(os.path.join(dirpath, fn))
print("Total HTML files:", len(html_files))

results = []
for fp in html_files:
    try:
        txt = open(fp, encoding="utf-8").read()
    except Exception as e:
        results.append({"file": fp, "error": str(e)})
        continue
    has_style = "<style" in txt
    links = re.findall(r'<link[^>]*rel="stylesheet"[^>]*>', txt)
    external = [l for l in links if "knox-demand.pages.dev" in l]
    internal = [l for l in links if "../style.css" in l or "style.css" in l]
    results.append({"file": fp, "has_style": has_style, "links": links, "external": external, "internal": internal})

no_css = [r for r in results if not r.get("has_style") and not r.get("internal") and not r.get("external")]
with_style = [r for r in results if r.get("has_style")]
external_links = [r for r in results if r.get("external")]

print("\n=== Files with embedded <style>:", len(with_style))
print("=== Files with external URL stylesheet:", len(external_links))
print("=== Files with NO css ref:", len(no_css))

print("\n=== External stylesheet samples (first 6) ===")
for r in external_links[:6]:
    print(r["file"], "->", r["external"])

print("\n=== No-css samples (first 6) ===")
for r in no_css[:6]:
    print(r["file"])

# Stray artifact
artifact = [r for r in results if 'article" />' in (r.get("content") if "content" in r else "")]
print("\n=== Stray 'article\" /> count:", len(artifact))

# Summary counts
counts = Counter(r["has_style"] for r in results)
print("\n=== has_style totals ===", dict(counts))

with open("/tmp/html_analysis.json", "w") as f:
    json.dump(results, f, ensure_ascii=False)
print("Saved analysis to /tmp/html_analysis.json")

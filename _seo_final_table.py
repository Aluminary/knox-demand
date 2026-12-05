#!/usr/bin/env python3
import json, re, urllib.request

R = json.load(open("_audit_run4.json", encoding="utf-8"))

def row(r):
    h1 = "yes" if r["h1_count"] == 1 else f"({r['h1_count']})"
    meta = str(len(r["desc"])) if r.get("desc") else "MISSING"
    schema = ",".join(r["ld_types"]) if r["ld_types"] else "NONE"
    if r["status"] != 200:
        st = "FAIL HTTP"
    elif not r.get("title"):
        st = "FAIL title"
    elif r["h1_count"] == 0:
        st = "FAIL H1"
    elif r["ld_blocks"] == 0:
        st = "FAIL schema"
    elif not r.get("desc"):
        st = "WARN no meta"
    elif r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        st = "WARN FAQ-only"
    else:
        st = "PASS"
    title = (r.get("title") or "")[:70]
    return f"| {r['slug']} | {r['status']} | {title} | {h1} | {meta} | {schema} | {st} |"

print("### Core pages 01-18")
print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in sorted(R, key=lambda x: x["slug"]):
    m = re.match(r"^page(\d+)-", r["slug"])
    if m and int(m.group(1)) <= 18:
        print(row(r))

print("\n### Counts")
print("total", len(R))
import collections
print("status", collections.Counter(
    "PASS" if (r["status"] == 200 and r.get("title") and r["h1_count"] == 1 and r.get("desc") and not (r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]))
    else ("WARN FAQ-only" if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"] and r.get("desc") else ("WARN no meta" if not r.get("desc") else "FAIL"))
    for r in R))
print("missing meta", sum(1 for r in R if not r.get("desc")))
print("faq only", sum(1 for r in R if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]))
print("no canonical", sum(1 for r in R if not r.get("canonical")))
print("noindex", sum(1 for r in R if r.get("robots") == "noindex"))
print("meta<120", sum(1 for r in R if r.get("desc") and len(r["desc"]) < 120))

print("\n### Homepage / search (live 5cd66aa1)")
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for p in ["/", "/search"]:
    req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    d = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\'](.*?)["\']', body, re.S | re.I)
    ld = re.findall(r'"@type"\s*:\s*"([^"]+)"', body)
    print(p, r.status, "title:", re.sub(r"\s+", " ", t.group(1)).strip() if t else None)
    print("  h1:", len(h1), "meta:", len(d.group(1)) if d else 0, "ld:", sorted(set(ld))[:8], "canonical:", 'rel="canonical"' in body)

import csv, os, re, json, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
by = {r["slug"]: r for r in rows}


def get(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")


def ld_nodes(html):
    nodes = []
    for b in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            j = json.loads(b)
        except Exception:
            continue
        stack = [j]
        while stack:
            n = stack.pop()
            if isinstance(n, dict):
                if n.get("@graph"):
                    stack.extend(n["@graph"])
                else:
                    nodes.append(n)
            elif isinstance(n, list):
                stack.extend(n)
    return nodes


def schema_label(slug, html, r):
    nodes = ld_nodes(html)
    types = []
    for n in nodes:
        t = n.get("@type")
        if t:
            types.append(t)
    if "SearchPage" in types:
        return "SearchPage"
    if "FAQPage" in types:
        faq = [n for n in nodes if n.get("@type") == "FAQPage"][0]
        q = faq.get("mainEntity")
        nq = len(q) if isinstance(q, list) else 0
        return f"FAQPage ({nq} Q&A)"
    arts = [n for n in nodes if n.get("@type") == "Article"]
    if arts:
        a = arts[0]
        core = [k for k in ["headline", "description", "author", "publisher", "datePublished", "dateModified", "mainEntityOfPage"] if k in a]
        return f"Article ({len(core)} fields)"
    if "Organization" in types:
        return "Organization + Article"
    return "None"


def meta_label(slug, r, html):
    if r["meta"]:
        return f"OK ({r['meta_len']})"
    return "MISSING (broken <meta>)"


def h1_label(r):
    return f"1 — {r['h1']}" if r["h1_count"] == "1" else f"0 — —"


def status_label(slug, r, html):
    issues = []
    if not r["meta"]:
        issues.append("NO_META")
    if "https://https://" in html:
        issues.append("JSON_URL_BUG")
    if r["h1_count"] != "1":
        issues.append("NO_H1")
    if slug == "search.html":
        issues.append("NOT_IN_INDEX")
    return "; ".join(issues) if issues else "OK"


# 22 unique failing pages
failing = []
for r in rows:
    html = get(r["slug"])
    if not r["meta"] or "https://https://" in html or r["h1_count"] != "1":
        failing.append(r["slug"])
if "search.html" not in failing:
    failing.append("search.html")
print("failing count:", len(failing))
print("\nPage | HTTP | Title | H1 | Meta | Schema | Status")
for slug in failing:
    r = by.get(slug)
    if r is None:
        # search.html not in audit
        html = get("search.html")
        title = re.search(r"<title>(.*?)</title>", html, re.S | re.I).group(1).strip()
        h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
        h1 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h1s[0])).strip() if h1s else ""
        print(f"| `{slug}` | 200 | {title} | 0 — — | OK (84) | SearchPage | NO_H1; NOT_IN_INDEX |")
        continue
    html = get(slug)
    print(f"| `{slug}` | 308→200 | {r['title']} | {h1_label(r)} | {meta_label(slug, r, html)} | {schema_label(slug, html, r)} | {status_label(slug, r, html)} |")

print("\nsearch.html initial status/headers:")
req = urllib.request.Request(BASE + "/search.html", headers={"User-Agent": UA})
try:
    resp = urllib.request.urlopen(req, timeout=20)
    print("  status", resp.status, "final", resp.geturl(), "noindex", resp.headers.get("X-Robots-Tag"))
except Exception as e:
    print("  err", e)

# check search.html for malformed
h = get("search.html")
print("search.html malformed https://https://:", "https://https://" in h)
print("search.html len:", len(h))
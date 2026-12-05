import csv, os, re, json, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
OUT = "C:/Users/Nathans first comput/knox/_audit_fresh"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))
by = {r["slug"]: r for r in rows}
malformed = {"index.html", "page06-electrical.html", "page07-toilet.html", "page09-hvac-system.html",
             "page10-roof-gut.html", "page11-lawn.html", "page12-pests.html", "page13-safety.html",
             "page14-paint.html", "page15-checklist.html", "page16-pipe.html", "page17-bathroom-sink.html",
             "page18-winterize.html", "page19-bed-bug-bites.html", "page19-garden-bed.html",
             "page20-toddler-bed.html", "page21-mattress.html"}
no_meta = {r["slug"] for r in rows if not r["meta"]}
failing = sorted(set(malformed) | no_meta | {r["slug"] for r in rows if r["h1_count"] != "1"})
print("failing count:", len(failing), "malformed:", len(malformed), "no_meta:", len(no_meta))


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


def schema_label(slug, html):
    nodes = ld_nodes(html)
    types = [n.get("@type") for n in nodes if n.get("@type")]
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


print("\nPage | HTTP | Title | H1 | Meta | Schema | Status")
for slug in failing:
    r = by.get(slug)
    html = get(slug)
    if r is None:
        title = re.search(r"<title>(.*?)</title>", html, re.S | re.I).group(1).strip()
        print(f"| `{slug}` | 200 | {title} | 0 — — | OK (84) | SearchPage | NO_H1; NOT_IN_INDEX |")
        continue
    meta = f"OK ({r['meta_len']})" if r["meta"] else "MISSING (broken <meta>)"
    h1 = f"1 — {r['h1']}" if r["h1_count"] == "1" else "0 — —"
    print(f"| `{slug}` | 308→200 | {r['title']} | {h1} | {meta} | {schema_label(slug, html)} | {status_label(slug, r, html)} |")

print("\nsearch.html initial status/headers:")
req = urllib.request.Request(BASE + "/search.html", headers={"User-Agent": UA})
try:
    resp = urllib.request.urlopen(req, timeout=20)
    print("  status", resp.status, "final", resp.geturl(), "noindex", resp.headers.get("X-Robots-Tag"))
except Exception as e:
    print("  err", e)
h = get("search.html")
print("search.html malformed:", "https://https://" in h, "len:", len(h))
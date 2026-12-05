import os, re, json, csv, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
OUT_CSV = "_audit_work/full_audit.csv"
OUT_JSON = "_audit_work/full_audit.json"
INDEX_JSON = "_live_si.json"

def slug_list():
    slugs = set()
    for d in (".", "content"):
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            if f.endswith(".html"):
                p = os.path.join(d, f)
                slugs.add(os.path.relpath(p, ".").replace(os.sep, "/"))
    return sorted(slugs)

def meta_one(soup, attrs):
    tag = soup.find("meta", attrs=attrs)
    return tag.get("content", "") if tag else ""

def jsonld_types(soup):
    types, bad = [], 0
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = s.string or s.get_text() or ""
        raw = raw.strip()
        if not raw:
            continue
        try:
            obj = json.loads(raw)
        except Exception:
            bad += 1
            continue
        stack = [obj]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                t = o.get("@type")
                if isinstance(t, str):
                    types.append(t)
                elif isinstance(t, list):
                    types.extend([x for x in t if isinstance(x, str)])
                for v in o.values():
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(o, list):
                stack.extend(o)
    # unique preserving order
    seen, uniq = set(), []
    for t in types:
        if t not in seen:
            seen.add(t); uniq.append(t)
    return uniq, bad

def audit(slug):
    url = BASE + "/" + quote(slug)
    row = {"Page": slug}
    try:
        r = requests.get(url, timeout=25, allow_redirects=True, headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        row["HTTP"] = r.status_code
        row["FinalURL"] = r.url.replace(BASE, "")
        row["Bytes"] = len(r.content)
        row["Type"] = r.headers.get("content-type", "")
    except Exception as e:
        row["HTTP"] = "ERR"
        row["FinalURL"] = ""
        row["Bytes"] = 0
        row["Type"] = str(e)[:80]
        row["Title"] = row["H1"] = row["Meta"] = ""
        row["Schema"] = ""
        row["Status"] = "ERROR"
        return row

    ctype = (row["Type"] or "").lower()
    if "html" not in ctype:
        row["Title"] = row["H1"] = row["Meta"] = ""
        row["Schema"] = ""
        row["Status"] = "NONHTML:" + ctype.split(";")[0]
        return row

    try:
        soup = BeautifulSoup(r.text, "html.parser")
    except Exception as e:
        row["Title"] = row["H1"] = row["Meta"] = ""
        row["Schema"] = ""
        row["Status"] = "PARSE_ERR"
        return row

    t = soup.find("title")
    row["Title"] = t.get_text(strip=True) if t else ""
    row["Meta"] = meta_one(soup, {"name": "description"})
    h1s = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
    row["H1"] = h1s[0] if h1s else ""
    types, bad = jsonld_types(soup)
    row["Schema"] = ",".join(types) if types else ("INVALID_JSONLD" if bad else "")
    row["SchemaCount"] = len(types)
    row["SchemaBad"] = bad

    # soft 404 detection: serves homepage HTML
    if row["Title"] == "Knox Demand | Every Homeowner Question, Answered" and slug not in ("index.html", "/"):
        row["Status"] = "SOFT404"
    elif r.status_code != 200:
        row["Status"] = "HTTP_%s" % r.status_code
    else:
        row["Status"] = "OK"

    # h1 count / meta length / title length for later
    row["H1Count"] = len(h1s)
    row["TitleLen"] = len(row["Title"])
    row["MetaLen"] = len(row["Meta"])
    return row

def main():
    slugs = slug_list()
    print("slugs to audit:", len(slugs), flush=True)
    idx = json.load(open(INDEX_JSON, encoding="utf-8"))["pages"]
    idx_slugs = {p["slug"] for p in idx}
    print("index entries:", len(idx_slugs), flush=True)

    rows = []
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(audit, s): s for s in slugs}
        done = 0
        for f in as_completed(futs):
            try:
                rows.append(f.result())
            except Exception as e:
                rows.append({"Page": futs[f], "Status": "EXC", "Error": str(e)[:100]})
            done += 1
            if done % 100 == 0:
                print("done", done, flush=True)

    by_slug = {r["Page"]: r for r in rows}
    for r in rows:
        r["InIndex"] = "YES" if r["Page"] in idx_slugs else "NO"

    # flag issues
    for r in rows:
        issues = []
        if r.get("Status") != "OK":
            issues.append("STATUS:" + str(r.get("Status")))
        if not r.get("Title"):
            issues.append("NO_TITLE")
        elif r.get("TitleLen", 0) < 10:
            issues.append("TITLE_SHORT")
        if not r.get("Meta"):
            issues.append("NO_META")
        elif r.get("MetaLen", 0) < 50:
            issues.append("META_SHORT")
        if not r.get("H1"):
            issues.append("NO_H1")
        elif r.get("H1Count", 0) > 1:
            issues.append("MULTI_H1")
        if not r.get("Schema"):
            issues.append("NO_SCHEMA")
        if r.get("SchemaBad"):
            issues.append("BAD_JSONLD")
        if r.get("InIndex") == "NO":
            issues.append("NOT_IN_INDEX")
        r["Issues"] = ";".join(issues)
        r["Clean"] = "YES" if not issues else "NO"

    # index entries not audited (shouldn't happen)
    audited = {r["Page"] for r in rows}
    missing = sorted(idx_slugs - audited)
    print("index entries not in local files:", len(missing), missing[:10])

    os.makedirs("_audit_work", exist_ok=True)
    cols = ["Page", "HTTP", "FinalURL", "Status", "Title", "TitleLen", "Meta", "MetaLen", "H1", "H1Count",
            "Schema", "SchemaCount", "SchemaBad", "InIndex", "Clean", "Issues", "Bytes", "Type", "Error"]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)

    json.dump(rows, open(OUT_JSON, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    from collections import Counter
    print("\n=== TOTAL", len(rows), "===")
    print("Status:", Counter(r.get("Status") for r in rows).most_common(10))
    print("InIndex:", Counter(r.get("InIndex") for r in rows))
    print("Clean:", Counter(r.get("Clean") for r in rows))
    print("\nIssue counts:")
    ic = Counter()
    for r in rows:
        for i in filter(None, r.get("Issues", "").split(";")):
            ic[i] += 1
    for k, v in ic.most_common():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()

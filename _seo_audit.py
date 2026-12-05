import os, re, json, csv, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_audit_work")
os.makedirs(WORK, exist_ok=True)
OUT_CSV = os.path.join(WORK, "seo_audit.csv")
OUT_JSON = os.path.join(WORK, "seo_audit.json")
INDEX_JSON = os.path.join(WORK, "search-index-live.json")

UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}

def get_index():
    r = requests.get(BASE + "/search-index.json", timeout=60, headers=UA)
    r.raise_for_status()
    return r.json()

def meta_content(soup, attrs):
    tag = soup.find("meta", attrs=attrs)
    return tag.get("content", "") if tag else ""

def jsonld(soup):
    types, bad, raws = [], 0, []
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = s.string or s.get_text() or ""
        raw = raw.strip()
        if not raw:
            continue
        raws.append(raw)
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
    seen, uniq = set(), []
    for t in types:
        if t not in seen:
            seen.add(t); uniq.append(t)
    return uniq, bad, len(raws)

def audit(slug):
    row = {"Page": slug}
    url = BASE + "/" + quote(slug)
    try:
        r = requests.get(url, timeout=30, allow_redirects=True, headers=UA)
        row["HTTP"] = r.status_code
        row["FinalURL"] = r.url.replace(BASE, "") or "/"
        row["Bytes"] = len(r.content)
        ctype = r.headers.get("content-type", "")
        row["Type"] = ctype
    except Exception as e:
        row.update({"HTTP": "ERR", "FinalURL": "", "Bytes": 0, "Type": str(e)[:100],
                    "Title": "", "Meta": "", "H1": "", "Schema": "", "Status": "ERROR",
                    "Issues": "FETCH_ERROR"})
        return row

    if "html" not in ctype.lower():
        row.update({"Title": "", "Meta": "", "H1": "", "Schema": "",
                    "Status": "NONHTML", "Issues": "NON_HTML:" + ctype.split(";")[0]})
        return row

    soup = BeautifulSoup(r.text, "html.parser")
    t = soup.find("title")
    title = t.get_text(" ", strip=True) if t else ""
    meta = meta_content(soup, {"name": "description"})
    h1s = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
    h1 = h1s[0] if h1s else ""
    types, bad, nld = jsonld(soup)
    schema = ",".join(types) if types else ("INVALID_JSONLD" if bad else "MISSING")

    issues = []
    if r.status_code != 200:
        issues.append("HTTP_%s" % r.status_code)
    if slug not in ("index.html",) and title == "Knox Demand | Every Homeowner Question, Answered":
        issues.append("SOFT404")
    if not title:
        issues.append("NO_TITLE")
    elif not (10 <= len(title) <= 70):
        issues.append("TITLE_LEN_%d" % len(title))
    if not meta:
        issues.append("NO_META")
    elif not (50 <= len(meta) <= 160):
        issues.append("META_LEN_%d" % len(meta))
    if not h1:
        issues.append("NO_H1")
    elif len(h1s) > 1:
        issues.append("MULTI_H1")
    if not types:
        issues.append("NO_SCHEMA")
    if bad:
        issues.append("BAD_JSONLD")
    if "https://https://" in r.text:
        issues.append("BAD_JSONLD_URL")

    row.update({
        "Title": title, "TitleLen": len(title), "Meta": meta, "MetaLen": len(meta),
        "H1": h1, "H1Count": len(h1s), "Schema": schema, "SchemaCount": len(types),
        "SchemaBad": bad, "LDScripts": nld,
        "Status": "OK" if not issues else "ISSUES",
        "Issues": ";".join(issues),
    })
    return row

def main():
    si = get_index()
    pages = si.get("pages", si if isinstance(si, list) else [])
    json.dump(si, open(INDEX_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    index_slugs = [p["slug"] for p in pages]
    print("index entries:", len(index_slugs), flush=True)

    rows = []
    with ThreadPoolExecutor(max_workers=20) as ex:
        futs = {ex.submit(audit, s): s for s in index_slugs}
        done = 0
        for f in as_completed(futs):
            rows.append(f.result())
            done += 1
            if done % 100 == 0:
                print("done", done, flush=True)

    by_slug = {r["Page"]: r for r in rows}
    print("audited:", len(rows), "unique:", len(by_slug), flush=True)

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        cols = ["Page", "HTTP", "FinalURL", "Status", "Title", "TitleLen", "Meta", "MetaLen",
                "H1", "H1Count", "Schema", "SchemaCount", "SchemaBad", "LDScripts",
                "Bytes", "Issues"]
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in sorted(rows, key=lambda x: x["Page"]):
            w.writerow(r)
    json.dump(rows, open(OUT_JSON, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    from collections import Counter
    print("\n=== HTTP ===", Counter(r.get("HTTP") for r in rows).most_common())
    print("=== Status ===", Counter(r.get("Status") for r in rows))
    print("=== Schema ===", Counter(r.get("Schema") for r in rows).most_common(15))
    print("=== Issues ===")
    ic = Counter()
    for r in rows:
        for i in filter(None, r.get("Issues", "").split(";")):
            ic[i.split("_")[0] + "_" + (i.split("_")[1] if i.count("_") > 1 else "")] += 1
    for k, v in ic.most_common(30):
        print("  ", k, v)
    print("\nNon-OK pages:", sum(1 for r in rows if r.get("Status") != "OK"))
    print("CSV:", OUT_CSV)

if __name__ == "__main__":
    main()
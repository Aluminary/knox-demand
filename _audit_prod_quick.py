import csv, json, re, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter
import requests
from bs4 import BeautifulSoup

BASE = "https://knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HDRS = {"User-Agent": UA}


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def fetch(path):
    url = BASE + path
    try:
        r = requests.get(url, timeout=25, allow_redirects=True, headers=HDRS)
        html = r.text
        soup = BeautifulSoup(html, "html.parser")
        title = clean(soup.title.get_text() if soup.title else "")
        metas = [clean(m.get("content")) for m in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}) if m.get("content")]
        h1s = soup.find_all("h1")
        ld = 0
        ld_bad = 0
        for b in soup.find_all("script", attrs={"type": re.compile("ld\\+json", re.I)}):
            raw = (b.string or b.get_text() or "").strip()
            if not raw:
                ld_bad += 1
                continue
            try:
                json.loads(raw)
                ld += 1
            except Exception:
                ld_bad += 1
        can = soup.find("link", attrs={"rel": re.compile("^canonical$", re.I)})
        can = clean(can.get("href")) if can else ""
        return {"path": path, "http": str(r.status_code), "title": title, "meta": metas[0] if metas else "",
                "meta_n": len(metas), "h1": len(h1s), "ld": ld, "ld_bad": ld_bad,
                "canon": can, "xrobots": r.headers.get("x-robots-tag", ""),
                "bytes": len(html), "sig": hash(clean(soup.get_text(" ", strip=True))) & 0xFFFFFFFF}
    except Exception as e:
        return {"path": path, "http": "ERR", "title": "", "meta": "", "meta_n": 0, "h1": 0, "ld": 0,
                "ld_bad": 0, "canon": "", "xrobots": "", "bytes": 0, "sig": 0, "err": str(e)}


def main():
    si = requests.get(BASE + "/search-index.json", timeout=60, headers=HDRS).json()["pages"]
    paths = []
    for p in si:
        s = p["slug"]
        paths.append("/" if s in ("index.html", "") else "/" + (s[:-5] if s.endswith(".html") else s))
    for e in ["/about", "/browse", "/glossary", "/page08-electrical", "/page500-story-home-journey",
              "/page501-story-home-fixes-planting", "/privacy", "/search"]:
        if e not in paths:
            paths.append(e)
    out = {}
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = {ex.submit(fetch, p): p for p in paths}
        for f in as_completed(futs):
            r = f.result()
            out[r["path"]] = r
    home = out.get("/")
    hs = home["sig"] if home else None
    rows = []
    for p in sorted(out):
        r = out[p]
        issues = []
        if r["http"] != "200":
            issues.append("HTTP " + r["http"])
        if not r["title"]:
            issues.append("no title")
        elif len(r["title"]) > 60:
            issues.append(f"title {len(r['title'])}>60")
        if not r["meta"]:
            issues.append("no meta")
        elif len(r["meta"]) > 160:
            issues.append("meta>160")
        if r["meta_n"] > 1:
            issues.append("multi meta")
        if r["h1"] == 0:
            issues.append("no H1")
        elif r["h1"] > 1:
            issues.append("multi H1")
        if r["ld"] == 0:
            issues.append("no JSON-LD")
        if r["ld_bad"]:
            issues.append("invalid JSON-LD")
        if hs is not None and r["sig"] == hs and p != "/":
            issues.append("soft 404")
        if not r["canon"]:
            issues.append("no canonical")
        elif "3cae537a" in r["canon"]:
            issues.append("canon->3cae537a")
        rows.append((p, r, issues))
    print("URLs", len(rows), "HTTP200", sum(1 for _, r, _ in rows if r["http"] == "200"))
    print("OK", sum(1 for _, _, i in rows if not i), "issues", sum(1 for _, _, i in rows if i))
    print("NOINDEX", sum(1 for _, r, _ in rows if "noindex" in r["xrobots"].lower()))
    print("canon old 3cae537a", sum(1 for _, r, _ in rows if "3cae537a" in r["canon"]))
    print("canon empty", sum(1 for _, r, _ in rows if not r["canon"]))
    print("canon apex", sum(1 for _, r, _ in rows if r["canon"].startswith("https://knox-demand.pages.dev")))
    print("soft404", sum(1 for _, _, i in rows if "soft 404" in i))
    print("no meta", sum(1 for _, _, i in rows if "no meta" in i))
    print("title>60", sum(1 for _, _, i in rows if "title " in i))
    print("no H1", sum(1 for _, _, i in rows if "no H1" in i))
    print("multi H1", sum(1 for _, _, i in rows if "multi H1" in i))
    print("no JSON-LD", sum(1 for _, _, i in rows if "no JSON-LD" in i))
    print("\nTop issue combos:")
    c = Counter("; ".join(i) for _, _, i in rows if i)
    for k, v in c.most_common(15):
        print(v, "|", k[:220])


if __name__ == "__main__":
    main()
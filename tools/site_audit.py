#!/usr/bin/env python3
"""
Knox Demand site audit + merge/redirect map.

Modes:
  python3 tools/site_audit.py                 # audit local content/ folder
  python3 tools/site_audit.py --live URL       # check live URLs: site-down vs real 404

Outputs to audit/:
  report.csv           one row per page: url, file, title, h1, words, imgs, inbound, flags
  duplicate_groups.md  pages that share a topic -> one canonical page
  redirects.csv        old page -> new page (301) pairs
  summary.json         counts

The point: nothing is deleted. Every duplicate gets a 301 to the best page that
answers the same question, so the old URL keeps working and keeps its value.
"""
import argparse, csv, json, os, re, sys, time, urllib.request, urllib.error
from collections import Counter, defaultdict
from urllib.parse import urlparse

ROOT = "content"
JUNK = re.compile(r"^(dummy_check|live_|live_page)", re.I)
EXCLUDE_DIRS = {".audit_scratch", "img2", "img", "image_fix_backup"}
SKIP_URLS = {"/robots.txt", "/sitemap.xml"}


def read(path):
    try:
        return open(path, encoding="utf-8", errors="ignore").read()
    except OSError:
        return ""


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def norm_key(s):
    s = (s or "").lower()
    s = re.sub(r"kn[\s-]?demand", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def title_of(html):
    m = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    return clean(m.group(1)) if m else ""


def h1_of(html):
    ms = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    if not ms:
        return ""
    return clean(re.sub(r"<[^>]+>", " ", ms[0]))


def words_of(html):
    t = re.sub(r"(?s)<(script|style|noscript).*?</\1>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(t.split())


def imgs_of(html):
    return re.findall(r"""<img[^>]+src=["']([^"']+)["']""", html, re.I)


def body_sig(html):
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\d+", " ", t.lower())
    t = re.sub(r"[^\w\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:2500]


def local_url(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    return "/" + rel


def scan():
    pages = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        for fn in filenames:
            if not fn.endswith(".html"):
                continue
            if JUNK.match(fn):
                continue
            pages.append(os.path.join(dirpath, fn))

    records = []
    for p in pages:
        html = read(p)
        records.append({
            "file": os.path.relpath(p, ROOT),
            "url": local_url(p),
            "title": title_of(html),
            "h1": h1_of(html),
            "words": words_of(html),
            "imgs": len(imgs_of(html)),
            "sig": body_sig(html),
        })

    # internal inbound links
    inbound = Counter()
    html_by_file = {r["file"]: read(os.path.join(ROOT, r["file"])) for r in records}
    for r in records:
        for m in re.finditer(r'''href=["']([^"']+)["']''', html_by_file[r["file"]], re.I):
            href = m.group(1).split("#")[0].split("?")[0]
            if href.startswith(("mailto:", "tel:", "data:")):
                continue
            if href.startswith(("http://", "https://")):
                host = urlparse(href).hostname or ""
                if not any(d in host for d in ("knox-demand", "workers.dev", "localhost")):
                    continue
                href = urlparse(href).path
            path = urlparse(href).path
            if not path:
                continue
            path = path.replace("\\", "/").lstrip("/")
            if path.endswith("/"):
                path = path[:-1] + "index.html"
            elif not path.endswith(".html"):
                path += ".html"
            inbound[path] += 1

    for r in records:
        key = r["file"]
        if key == "index.html":
            r["inbound"] = inbound.get("index.html", 0)
        else:
            r["inbound"] = inbound.get(key, 0)
    return records


def canonical_score(r, group_words):
    """Higher = better page to keep."""
    name = r["file"].lower()
    score = 0
    if not re.match(r"^page\d", name):
        score += 1000
    slug = os.path.splitext(os.path.basename(name))[0].lower()
    if re.search(r"how|fix|repair|cost|guide|check", slug):
        score += 200
    if r["words"] >= 500:
        score += 200
    elif r["words"] >= 350:
        score += 100
    score -= max(0, len(slug) - 70)
    return score


def audit_local(outdir="audit"):
    os.makedirs(outdir, exist_ok=True)
    recs = scan()
    # group only pages whose actual body text matches (not just the same
    # template heading - many pages share a broken template H1 but are
    # completely different topics)
    by_sig = defaultdict(list)
    for r in recs:
        by_sig[r["sig"]].append(r)

    groups = []
    for key, members in by_sig.items():
        if len(members) <= 1:
            continue
        groups.append(sorted(members, key=lambda r: -canonical_score(r, 0)))

    redirects = []
    seen_target = set()
    for members in groups:
        keep = members[0]
        seen_target.add(keep["file"])
        for m in members[1:]:
            if m["file"] == keep["file"]:
                continue
            redirects.append({
                "from": m["url"],
                "to": keep["url"],
                "reason": "same topic as " + keep["h1"][:70],
            })

    flags = Counter()
    rows = []
    for r in recs:
        f = []
        if r["words"] < 300:
            f.append("thin")
        if r["imgs"] == 0:
            f.append("no_image")
        if r["inbound"] == 0 and r["url"] != "/":
            f.append("orphan")
        if r["url"] in {x["from"] for x in redirects}:
            f.append("merge")
        if f:
            flags.update(f)
        rows.append({**r, "flags": ";".join(f)})

    with open(os.path.join(outdir, "report.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["url", "file", "title", "h1", "words", "imgs", "inbound", "flags"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in ["url", "file", "title", "h1", "words", "imgs", "inbound", "flags"]})

    with open(os.path.join(outdir, "redirects.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["from", "to", "reason"])
        w.writeheader()
        for x in redirects:
            w.writerow(x)

    with open(os.path.join(outdir, "duplicate_groups.md"), "w", encoding="utf-8") as fh:
        fh.write("# Duplicate / merge groups\n\n")
        fh.write(f"{len(groups)} groups, {len(redirects)} pages to fold into a canonical page.\n\n")
        for i, members in enumerate(groups[:200], 1):
            keep = members[0]
            fh.write(f"## {i}. {keep['h1'][:100] or keep['title'][:100]}\n\n")
            fh.write(f"Keep: {keep['url']} ({keep['words']} words, {keep['imgs']} images)\n\n")
            for m in members[1:]:
                fh.write(f"- redirect {m['url']} -> {keep['url']} ({m['words']} words)\n")
            fh.write("\n")

    summary = {
        "pages": len(recs),
        "duplicate_groups": len(groups),
        "pages_to_merge": len(redirects),
        "pages_after_merge": len(recs) - len(redirects),
        "flags": dict(flags),
        "orphans": sum(1 for r in recs if r["inbound"] == 0 and r["url"] != "/"),
        "thin_under_300": sum(1 for r in recs if r["words"] < 300),
        "no_image": sum(1 for r in recs if r["imgs"] == 0),
        "live_urls": len({r["url"] for r in recs}),
    }
    with open(os.path.join(outdir, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    return summary


def check_live(base, paths=None, sample=25):
    """Distinguish 'site is down' from 'this page is 404'."""
    def get(path):
        url = base.rstrip("/") + path
        try:
            req = urllib.request.Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.status, resp.geturl()
        except urllib.error.HTTPError as e:
            return e.code, url
        except Exception as e:
            return 0, str(e)

    if not paths:
        paths = ["/", "/page01-afford.html", "/glossary.html", "/this-page-does-not-exist-12345.html"]

    results = []
    for p in paths[:sample]:
        status, final = get(p)
        results.append((p, status, final))
        time.sleep(0.3)

    ok = sum(1 for _, s, _ in results if s == 200)
    nf = sum(1 for _, s, _ in results if s == 404)
    down = sum(1 for _, s, _ in results if s == 0)
    site_up = ok >= max(2, len(results) // 2)
    print(f"checked {len(results)} urls | 200:{ok} 404:{nf} unreachable:{down}")
    print(f"site {'UP' if site_up else 'NOT REACHABLE / possibly down'}")
    for p, s, f in results:
        note = ""
        if s == 404:
            note = "real 404 (site is up)"
        elif s == 0:
            note = "timeout/refused - could be down or blocked"
        elif s in (301, 302, 307, 308):
            note = "redirect -> " + str(f)[:80]
        print(f"  {s}  {p}  {note}")
    return results


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", help="base URL to health-check")
    ap.add_argument("--paths", nargs="*", default=None)
    ap.add_argument("--out", default="audit")
    a = ap.parse_args()
    if a.live:
        check_live(a.live, a.paths)
    else:
        s = audit_local(a.out)
        print(json.dumps(s, indent=2))
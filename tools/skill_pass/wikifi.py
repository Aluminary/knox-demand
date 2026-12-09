#!/usr/bin/env python3
"""wikifi: add contextual internal links to Knox Demand pages.

Builds a TF-IDF link graph over the content/ HTML files, scores every other
page against the current page, and inserts a short "Related reading" line in
the page outro (before the CTA/footer). Links are only added when the target
passes a relevance gate: cosine >= 0.45 OR at least two shared content terms
with the page title/first paragraph. Already-linked targets and redirect
sources are skipped.

Usage:
    python tools/skill_pass/wikifi.py --dry-run
    python tools/skill_pass/wikifi.py --apply
    python tools/skill_pass/wikifi.py --apply --pages page01-afford.html,page02-preapproval.html
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
SKILL_DIR = Path(__file__).resolve().parent

STOPWORDS = set(
    """a about above after again against all am an and any are as at be because been before being
    below between both but by can cannot could did do does doing down during each few for from
    further had has have having he her here hers herself him himself his how i if in into is it
    its itself just me more most my myself no nor not now of off on once only or other our ours
    ourselves out over own same she should so some such than that the their theirs them themselves
    then there these they this those through to too under until up very was we were what when
    where which while who whom why will with you your yours yourself also may might
    must much many new one two first last good bad get got make made like well need needs used
    using""".split()
)

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
LINK_RE = re.compile(r'<a\b[^>]*href=["\']([^"\']+)["\']', re.I)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def tokens(text: str) -> list[str]:
    words = re.findall(r"[a-z][a-z]{2,}", text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def page_meta(path: Path) -> dict:
    raw = read(path)
    soup = BeautifulSoup(raw, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav"]):
        tag.decompose()
    text = soup.get_text(" ", strip=True)
    title = soup.title.get_text(" ", strip=True) if soup.title else path.stem.replace("-", " ")
    h1 = soup.find("h1")
    h1_text = h1.get_text(" ", strip=True) if h1 else title
    links = [a.get("href", "") for a in soup.find_all("a", href=True)]
    return {
        "path": path,
        "url": path.name,
        "title": title,
        "h1": h1_text,
        "text": text,
        "tokens": tokens(text),
        "links": links,
        "words": len(text.split()),
    }


def build_index(pages: list[dict]) -> tuple[list[dict], dict[str, float], list[dict]]:
    docs = [p["tokens"] for p in pages]
    df = Counter(w for toks in docs for w in set(toks))
    n = len(docs)
    idf = {w: math.log((n + 1) / (c + 1)) + 1 for w, c in df.items()}
    vectors = []
    for toks in docs:
        tf = Counter(toks)
        vectors.append({w: c * idf.get(w, 1) for w, c in tf.items()})
    return pages, idf, vectors


def rare_terms(tokens: list[str], idf: dict[str, float], k: int = 40) -> list[str]:
    """Distinctive terms: high-IDF words that actually appear in the page."""
    return [w for w, _ in Counter(tokens).most_common(300) if idf.get(w, 0) >= 3.0][:k]


def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    common = set(a) & set(b)
    if not common:
        return 0.0
    num = sum(a[w] * b[w] for w in common)
    da = math.sqrt(sum(v * v for v in a.values()))
    db = math.sqrt(sum(v * v for v in b.values()))
    return num / (da * db) if da and db else 0.0


def title_tokens(meta: dict) -> set[str]:
    return set(tokens(f'{meta["title"]} {meta["h1"]}'))


def shared_terms(a: dict, b: dict, limit: int = 8) -> list[str]:
    ta, tb = title_tokens(a), title_tokens(b)
    shared = sorted((ta & tb), key=lambda w: (-len(w), w))
    if shared:
        return shared[:limit]
    # fall back to the most distinctive terms in the page text
    ca, cb = Counter(a["tokens"]), Counter(b["tokens"])
    common = ca & cb
    return [w for w, _ in common.most_common(limit)]


def redirect_map() -> dict[str, str]:
    redirects: dict[str, str] = {}
    p = CONTENT / "_redirects"
    if p.exists():
        for line in read(p).splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) >= 2:
                redirects[parts[0].lstrip("/")] = parts[1].lstrip("/")
    return redirects


def already_linked(meta: dict, target: str) -> bool:
    name = target if target.endswith(".html") else target + ".html"
    for href in meta["links"]:
        h = unquote(href.split("#")[0].split("?")[0])
        if h in ("./", "/") and name == "index.html":
            return True
        if h.lstrip("./") == name or h == name:
            return True
    return False


def choose_links(meta: dict, pages: list[dict], vectors: list[dict], redirects: dict[str, str], limit: int = 2):
    idx = pages.index(meta)
    scored = []
    for j, other in enumerate(pages):
        if j == idx:
            continue
        if other["words"] < 200:
            continue
        if other["path"].name in redirects or other["url"] in redirects:
            continue
        if already_linked(meta, other["url"]):
            continue
        score = cosine(vectors[idx], vectors[j])
        shared = sorted(set(meta.get("rare", set())) & set(other.get("rare", set())))
        # Relevance gate: two or more distinctive shared terms at a usable
        # cosine, or a strong overall similarity. This avoids the old failure
        # mode where generic shared words ("home", "repair") produced junk.
        if not ((len(shared) >= 2 and score >= 0.30) or score >= 0.50):
            continue
        boost = 0.03 * min(len(shared), 6)
        scored.append((score + boost, score, other, shared))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return scored[:limit]


def insert_related_reading(html: str, links: list[tuple[str, str]]) -> str:
    """Insert a compact related-reading block before the CTA/footer/main end."""
    block = '<div class="related-reading" style="margin:24px 0;padding:14px 16px;background:#f5f7f9;border:1px solid #e3e7ea;border-radius:10px;font-size:15px;">'
    block += "<strong>Related reading:</strong> "
    block += ' · '.join(f'<a href="{href}">{title}</a>' for href, title in links)
    block += "</div>"
    # Prefer the CTA, then the footer, then the end of main.
    m = re.search(r"<div class=\"cta\"", html, re.I)
    if m:
        return html[:m.start()] + block + "\n" + html[m.start():]
    m = re.search(r"<footer", html, re.I)
    if m:
        return html[:m.start()] + block + "\n" + html[m.start():]
    m = re.search(r"</main>", html, re.I | re.S)
    if m:
        return html[:m.start()] + block + "\n" + html[m.start():]
    return html + "\n" + block


def write_sitemap() -> int:
    """Regenerate content/sitemap.xml (and the repo-root copy) for all live pages."""
    import datetime as dt

    redirects = redirect_map()
    redirected_sources = {k.lstrip("/") for k in redirects}
    pages = [p for p in sorted(CONTENT.glob("*.html")) if p.name != "404.html" and p.name not in redirected_sources]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="https://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for p in pages:
        html = read(p)
        m = re.search(r"Last updated\s+([A-Z][a-z]+\s+\d{1,2},\s+\d{4})", html)
        lastmod = dt.date.today().isoformat()
        if m:
            try:
                lastmod = dt.datetime.strptime(m.group(1), "%B %d, %Y").date().isoformat()
            except ValueError:
                pass
        if p.name == "index.html":
            priority, freq = "1.0", "daily"
        elif p.name in {"browse.html", "glossary.html"}:
            priority, freq = "0.9", "weekly"
        elif re.match(r"page\d{2,}_", p.name) or (
            p.name.startswith("page")
            and re.match(r"page\d{2}-[a-z0-9-]+\.html", p.name)
            and int(p.name[4:6]) <= 10
        ):
            priority, freq = "0.9", "weekly"
        elif p.name.startswith("page"):
            priority, freq = "0.8", "weekly"
        else:
            priority, freq = "0.6", "monthly"
        lines.append("  <url>")
        lines.append(f"    <loc>https://knox-demand.pages.dev/{p.name}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    xml = "\n".join(lines) + "\n"
    (CONTENT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    return len(pages)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write changes (default: dry run)")
    ap.add_argument("--pages", default="", help="comma-separated page filenames (default: all)")
    ap.add_argument("--limit", type=int, default=2, help="max links per page")
    args = ap.parse_args()

    pages_dir = CONTENT
    all_pages = [p for p in sorted(pages_dir.glob("*.html")) if p.name != "404.html"]
    if args.pages:
        wanted = {x.strip() for x in args.pages.split(",") if x.strip()}
        process_pages = [p for p in all_pages if p.name in wanted]
    else:
        process_pages = list(all_pages)
    if not process_pages:
        print("no pages found")
        return 1

    # Build the graph over the whole site so a batch can link to canonical
    # pages outside the batch; only rewrite the selected pages.
    metas = [page_meta(p) for p in all_pages]
    _, idf, vectors = build_index(metas)
    for m in metas:
        m["rare"] = set(rare_terms(m["tokens"], idf))
    redirects = redirect_map()

    report = {"mode": "apply" if args.apply else "dry-run", "pages": 0, "links_added": 0, "details": []}
    process_names = {p.name for p in process_pages}
    for meta in metas:
        if meta["path"].name not in process_names:
            continue
        choices = choose_links(meta, metas, vectors, redirects, limit=args.limit)
        if not choices:
            continue
        links = [(c[2]["path"].name, c[2]["title"]) for c in choices]
        original = read(meta["path"])
        if 'class="related-reading"' in original:
            continue
        updated = insert_related_reading(original, links)
        report["pages"] += 1
        report["links_added"] += len(links)
        report["details"].append({
            "page": meta["path"].name,
            "links": [{"url": href, "title": title, "score": round(choices[i][1], 3)} for i, (href, title) in enumerate(links)],
        })
        if args.apply:
            meta["path"].write_text(updated, encoding="utf-8")

    if args.apply:
        report["sitemap_urls"] = write_sitemap()

    out = SKILL_DIR / "wikifi_report.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("mode", "pages", "links_added")}, indent=2))
    for d in report["details"][:20]:
        print(d["page"], "->", [(x["url"], x["score"]) for x in d["links"]])
    print(f"report: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

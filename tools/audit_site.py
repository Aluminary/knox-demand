#!/usr/bin/env python3
"""Audit the Knox Demand static site: SEO, structure, links, media, schema."""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse, unquote

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
PAGES = sorted(p for p in CONTENT.glob("*.html") if p.name != "404.html")

EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:", "//")


def norm(href: str) -> str | None:
    if not href or href.startswith(EXTERNAL_PREFIXES):
        return None
    href = href.split("#")[0].split("?")[0]
    if href.startswith("/"):
        href = href.lstrip("/")
    if not href:
        return "index.html"
    if href.endswith("/"):
        href += "index.html"
    href = unquote(href)
    if not (CONTENT / href).exists() and (CONTENT / (href + ".html")).exists():
        href += ".html"
    return href


def main() -> int:
    rows = []
    texts = {}
    for p in PAGES:
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        title = soup.title.get_text(strip=True) if soup.title else ""
        desc_tag = soup.find("meta", attrs={"name": "description"})
        desc = desc_tag.get("content", "") if desc_tag else ""
        h1s = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
        heads = [(h.name.lower(), h.get_text(" ", strip=True)) for h in soup.find_all(["h2", "h3", "h4", "h5", "h6"])]
        levels = [int(n[1]) for n, _ in heads]
        jumps = []
        prev = 1
        for lv in levels:
            if lv > prev + 1:
                jumps.append((prev, lv))
            prev = max(prev, lv)
        canon = soup.find("link", attrs={"rel": "canonical"})
        canon = canon["href"] if canon and canon.get("href") else ""
        og_url = ""
        og = soup.find("meta", attrs={"property": "og:url"})
        if og:
            og_url = og.get("content", "")
        schema_types = []
        schema_bad = 0
        for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
            raw = s.string or s.get_text() or ""
            try:
                data = json.loads(raw)
                if isinstance(data, dict) and isinstance(data.get("@graph"), list):
                    entries = data["@graph"]
                elif isinstance(data, dict):
                    entries = [data]
                else:
                    entries = data
                for entry in entries if isinstance(entries, list) else []:
                    if isinstance(entry, dict):
                        schema_types.append(entry.get("@type", "Unknown"))
            except Exception:
                schema_bad += 1
        imgs = soup.find_all("img")
        imgs_no_alt = sum(1 for i in imgs if not i.get("alt"))
        imgs_no_dims = sum(1 for i in imgs if not i.get("width") or not i.get("height"))
        imgs_lazy = sum(1 for i in imgs if i.get("loading") == "lazy")
        imgs_first = imgs[0] if imgs else None
        links = []
        for a in soup.find_all("a", href=True):
            n = norm(a["href"])
            if n:
                links.append(n)
        internal = {l for l in links if (CONTENT / l).exists()}
        broken = sorted({l for l in links if not (CONTENT / l).exists() and not l.startswith("http")})
        # local refs that are actually files with different extension
        missing_local = sorted(
            {
                l
                for l in links
                if not (CONTENT / l).exists()
                and not l.startswith("http")
                and l.endswith((".html", ".htm", "/"))
            }
        )
        text = soup.get_text(" ", strip=True)
        words = len(text.split())
        rows.append(
            {
                "file": p.name,
                "title": title,
                "desc": desc,
                "h1": " | ".join(h1s),
                "h1_count": len(h1s),
                "h2": len(soup.find_all("h2")),
                "h3": len(soup.find_all("h3")),
                "heading_jumps": len(jumps),
                "words": words,
                "title_len": len(title),
                "desc_len": len(desc),
                "desc_truncated": bool(desc and desc[-1] not in ".!?)\"'”’"),
                "canonical": canon,
                "canonical_missing": not canon,
                "canonical_old_host": "3cae537a" in canon or "a2d8cfc8" in canon or "5cd66aa1" in canon,
                "og_url_missing": not og_url,
                "schema_types": ",".join(schema_types),
                "schema_bad": schema_bad,
                "imgs": len(imgs),
                "imgs_no_alt": imgs_no_alt,
                "imgs_no_dims": imgs_no_dims,
                "imgs_lazy": imgs_lazy,
                "internal_links": len(internal),
                "internal_list": sorted(internal),
                "broken_links": len(missing_local),
                "broken_link_list": ";".join(missing_local[:5]),
                "cta": bool(soup.find(class_="cta")),
                "faq": bool(soup.find(class_="faq") or soup.select(".faq-q") or re.search(r"frequently asked questions|common questions", text, re.I)),
                "related": bool(soup.find(class_="related")),
                "knoxville": bool(re.search(r"knoxville|tennessee", text, re.I)),
                "viewport": bool(soup.find("meta", attrs={"name": "viewport"})),
                "css_bytes": len(soup.find_all("style")),
                "updated_2026": bool(re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2},\s*)?2026", text)),
            }
        )
        texts[p.name] = text

    out = ROOT / "tools" / "site_audit.json"
    out.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")

    csv_path = ROOT / "tools" / "site_audit.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    def pct(x):
        return f"{100*x/n:.1f}%"

    print(f"pages: {n}")
    print(f"missing title: {sum(1 for r in rows if not r['title'])} ({pct(sum(1 for r in rows if not r['title']))})")
    print(f"missing desc: {sum(1 for r in rows if not r['desc'])}")
    print(f"missing H1: {sum(1 for r in rows if r['h1_count'] == 0)}")
    print(f"multi H1: {sum(1 for r in rows if r['h1_count'] > 1)}")
    print(f"heading jumps: {sum(1 for r in rows if r['heading_jumps'])}")
    print(f"missing canonical: {sum(1 for r in rows if r['canonical_missing'])} ({pct(sum(1 for r in rows if r['canonical_missing']))})")
    print(f"old/other host canonical: {sum(1 for r in rows if r['canonical_old_host'])}")
    print(f"og:url missing: {sum(1 for r in rows if r['og_url_missing'])}")
    print(f"bad JSON-LD blocks: {sum(r['schema_bad'] for r in rows)}")
    print(f"title outside 50-60: {sum(1 for r in rows if not 50 <= r['title_len'] <= 60)}")
    print(f"title <50: {sum(1 for r in rows if r['title_len'] < 50)}; >60: {sum(1 for r in rows if r['title_len'] > 60)}")
    print(f"desc <150: {sum(1 for r in rows if r['desc_len'] < 150)}; >160: {sum(1 for r in rows if r['desc_len'] > 160)}")
    print(f"truncated desc: {sum(1 for r in rows if r['desc_truncated'])}")
    print(f"images: {sum(r['imgs'] for r in rows)}; no alt: {sum(r['imgs_no_alt'] for r in rows)}; no dims: {sum(r['imgs_no_dims'] for r in rows)}; lazy: {sum(r['imgs_lazy'] for r in rows)}")
    print(f"broken local links: {sum(r['broken_links'] for r in rows)} across {sum(1 for r in rows if r['broken_links'])} pages")
    print(f"no CTA: {sum(1 for r in rows if not r['cta'])}; no FAQ: {sum(1 for r in rows if not r['faq'])}; no related: {sum(1 for r in rows if not r['related'])}")
    print(f"no Knoxville/TN mention: {sum(1 for r in rows if not r['knoxville'])}")
    print(f"no 2026 date: {sum(1 for r in rows if not r['updated_2026'])}")
    print(f"avg words: {sum(r['words'] for r in rows)/n:.0f}; median: {sorted(r['words'] for r in rows)[n//2]}")
    print(f"schema types: {Counter(t for r in rows for t in (r['schema_types'].split(',') if r['schema_types'] else [])).most_common(10)}")

    # orphans: pages not linked from any other page (excluding index/browse/glossary hubs)
    linked = Counter()
    for r in rows:
        for l in r["internal_list"]:
            linked[l] += 1
    orphans = [r["file"] for r in rows if linked[r["file"]] == 0 and r["file"] not in ("index.html", "browse.html", "glossary.html")]
    print(f"orphan pages (no inbound internal link): {len(orphans)}")
    print("orphans sample:", ", ".join(orphans[:15]))

    # duplicate titles / descriptions
    tcount = Counter(r["title"].lower() for r in rows)
    dcount = Counter(r["desc"].lower() for r in rows if r["desc"])
    print(f"duplicate titles: {sum(1 for k, v in tcount.items() if v > 1)} ({sum(v-1 for v in tcount.values() if v > 1)} extras)")
    print(f"duplicate descriptions: {sum(1 for k, v in dcount.items() if v > 1)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
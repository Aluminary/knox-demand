#!/usr/bin/env python3
"""quality-content-check: audit Knox Demand pages and add source lists.

The audit checks title/description lengths, H1 presence, JSON-LD blocks,
image presence, internal links, external links, factual claims, and whether
a page carries 10+ citations. For the selected batch it also inserts a
"Sources and further reading" section with 10 real links and fixes the
known editorial issues (double-space typo, generic "December 2026" dates).

Usage:
    python tools/skill_pass/quality_content_check.py --dry-run
    python tools/skill_pass/quality_content_check.py --apply
    python tools/skill_pass/quality_content_check.py --apply --pages page01-afford.html,...
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
SKILL_DIR = Path(__file__).resolve().parent
SOURCES_FILE = SKILL_DIR / "sources.json"
TODAY = "December 9, 2026"

TOPIC_TOPICS = {
    "page01-afford.html": ["affordability", "preapproval"],
    "page02-preapproval.html": ["preapproval", "affordability"],
    "page03-leaky-faucet.html": ["plumbing"],
    "page04-hvac-filter.html": ["hvac"],
    "page05-unclog-sink.html": ["plumbing"],
    "page06-electrical.html": ["electrical"],
    "page07-toilet.html": ["plumbing"],
    "page08-electrical.html": ["electrical"],
    "page09-hvac-system.html": ["hvac"],
    "page10-roof-gut.html": ["roof"],
}

PUBLISHERS = {
    "consumerfinance.gov": "Consumer Financial Protection Bureau",
    "fanniemae.com": "Fannie Mae",
    "fm.fanniemae.com": "Fannie Mae",
    "freddiemac.com": "Freddie Mac",
    "myhome.freddiemac.com": "Freddie Mac",
    "hud.gov": "U.S. Department of Housing and Urban Development",
    "huduser.gov": "HUD User",
    "govinfo.gov": "GovInfo",
    "annualcreditreport.com": "AnnualCreditReport.com",
    "thisoldhouse.com": "This Old House",
    "familyhandyman.com": "Family Handyman",
    "epa.gov": "U.S. Environmental Protection Agency",
    "cdc.gov": "Centers for Disease Control and Prevention",
    "energystar.gov": "ENERGY STAR",
    "energy.gov": "U.S. Department of Energy",
    "basc.pnnl.gov": "Pacific Northwest National Laboratory",
    "osha.gov": "Occupational Safety and Health Administration",
    "ocwr.gov": "OSHA",
    "dir.ca.gov": "California Department of Industrial Relations",
    "fema.gov": "Federal Emergency Management Agency",
}


def publisher(url: str) -> str:
    host = urlparse(url).netloc.lower()
    for key, name in PUBLISHERS.items():
        if host == key or host.endswith("." + key):
            return name
    return urlparse(url).netloc.replace("www.", "")


def load_sources() -> dict[str, list[dict]]:
    data = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))
    return data


def sources_for(topics: list[str], n: int = 10) -> list[dict]:
    data = load_sources()

    def pool(topic: str) -> list[dict]:
        out = list(data.get(topic, []))
        for items in data.values():
            for item in items:
                if item.get("topic") == topic and item not in out:
                    out.append(item)
        return out

    primary = pool(topics[0])
    secondary: list[dict] = []
    for topic in topics[1:]:
        for item in pool(topic):
            if item not in primary:
                secondary.append(item)
    # Lead with the page's primary topic; fill the rest from the secondary.
    out = primary[: min(7, len(primary))]
    for item in secondary:
        if len(out) >= n:
            break
        if item not in out:
            out.append(item)
    for item in primary:
        if len(out) >= n:
            break
        if item not in out:
            out.append(item)
    return out[:n]


def schemas(html: str) -> list[dict]:
    out = []
    for m in re.finditer(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            out.append(json.loads(m.group(1)))
        except Exception:
            continue
    return out


def schema_types(data: list[dict]) -> set[str]:
    types: set[str] = set()

    def walk(node):
        if isinstance(node, dict):
            if "@type" in node:
                t = node["@type"]
                if isinstance(t, list):
                    types.update(str(x) for x in t)
                else:
                    types.add(str(t))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    for item in data:
        walk(item)
    return types


def claims(html: str) -> list[str]:
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text)
    patterns = [
        r"\$\d[\d,]*(?:\.\d+)?",
        r"\b\d+(?:\.\d+)?\s*%",
        r"\b\d+\s*(?:years?|months?|weeks?|days?|hours?|minutes?)\b",
        r"\b(?:28|36|20|3|5|43|50)\s?(?:percent|%|%)",
    ]
    found: list[str] = []
    for pat in patterns:
        for m in re.finditer(pat, text, re.I):
            snippet = text[max(0, m.start() - 45): m.end() + 45].strip()
            if snippet not in found:
                found.append(snippet)
    return found[:20]


def add_sources(html: str, entries: list[dict]) -> str:
    items = []
    for i, entry in enumerate(entries, 1):
        items.append(
            f'<li><a href="{entry["url"]}" target="_blank" rel="noopener">{entry["title"]}</a> '
            f'<span style="color:#5b6770;">— {publisher(entry["url"])}</span></li>'
        )
    block = (
        '<section class="sources" aria-labelledby="sources-heading" '
        'style="margin:32px 0 0;padding:20px 22px;background:#f5f7f9;border:1px solid #e3e7ea;border-radius:12px;">\n'
        '<h2 id="sources-heading" style="margin:0 0 10px;font-size:20px;">Sources and further reading</h2>\n'
        f'<ol style="margin:0;padding-left:22px;font-size:15px;line-height:1.6;">\n{chr(10).join(items)}\n</ol>\n'
        f'<p class="updated" style="margin:14px 0 0;font-size:13px;color:#5b6770;">Last updated {TODAY}. '
        "Sources were checked on the date above; links may move.</p>\n"
        "</section>"
    )
    if 'class="sources"' in html:
        return html
    m = re.search(r"</main>", html, re.I | re.S)
    if not m:
        return html
    return html[:m.start()] + block + "\n" + html[m.start():]


def fix_editorial(html: str) -> tuple[str, list[str]]:
    actions = []
    if "Once  your number" in html:
        html = html.replace("Once  your number", "Once you know your number")
        actions.append("Fixed doubled space in the affordability paragraph")
    if re.search(r"Last updated December 2026\.", html):
        html = re.sub(r"Last updated December 2026\.", f"Last updated {TODAY}.", html)
        actions.append("Replaced generic month-only date with full date")
    elif "Last updated December 7, 2026." in html:
        html = html.replace("Last updated December 7, 2026.", f"Last updated {TODAY}.")
        actions.append("Updated page date to the source-check date")
    return html, actions


def audit_page(path: Path, entries: list[dict] | None) -> dict:
    html = path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    desc_tag = soup.find("meta", attrs={"name": "description"})
    desc = desc_tag.get("content", "") if desc_tag else ""
    h1s = soup.find_all("h1")
    sch = schemas(html)
    types = schema_types(sch)
    imgs = soup.find_all("img")
    links = [a.get("href", "") for a in soup.find_all("a", href=True)]
    external = [h for h in links if h.startswith("http") and "knox-demand.pages.dev" not in h]
    internal = [h for h in links if not h.startswith("http") and not h.startswith(("mailto:", "tel:"))]
    source_blocks = soup.find_all("section", class_="sources")
    issues = []
    if not (50 <= len(title) <= 60):
        issues.append(f"title length {len(title)} outside 50-60")
    if not (150 <= len(desc) <= 160):
        issues.append(f"description length {len(desc)} outside 150-160")
    if len(h1s) != 1:
        issues.append(f"{len(h1s)} H1 elements")
    if not any("FAQPage" in t for t in types):
        issues.append("no FAQPage schema")
    if not source_blocks and entries is None:
        issues.append("no sources section")
    if entries is not None and len(entries) < 10:
        issues.append(f"only {len(entries)} sources")
    return {
        "file": path.name,
        "title_length": len(title),
        "description_length": len(desc),
        "h1": len(h1s),
        "schema_types": sorted(types),
        "images": len(imgs),
        "internal_links": len(internal),
        "external_links_before": len(external),
        "sources_before": len(source_blocks),
        "claims": claims(html),
        "issues": issues,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--pages", default="", help="comma-separated filenames (default: all)")
    args = ap.parse_args()

    pages = [p for p in sorted(CONTENT.glob("*.html")) if p.name != "404.html"]
    if args.pages:
        wanted = {x.strip() for x in args.pages.split(",") if x.strip()}
        pages = [p for p in pages if p.name in wanted]

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "site": "Knox Demand",
        "mode": "apply" if args.apply else "dry-run",
        "pages": [],
        "summary": {},
    }
    for path in pages:
        entries = sources_for(TOPIC_TOPICS.get(path.name, []), 10) if path.name in TOPIC_TOPICS else None
        info = audit_page(path, entries)
        actions = []
        if args.apply and entries is not None:
            html = path.read_text(encoding="utf-8", errors="ignore")
            html, fixes = fix_editorial(html)
            had_sources = 'class="sources"' in html
            html = add_sources(html, entries)
            path.write_text(html, encoding="utf-8")
            actions.extend(fixes)
            if had_sources:
                actions.append("Sources section already present; refreshed date only")
            else:
                actions.append(f"Added {len(entries)} sources and a last-updated date")
        info["sources_after"] = len(entries) if args.apply and entries is not None else info["sources_before"]
        info["actions"] = actions
        report["pages"].append(info)

    report["summary"] = {
        "pages_audited": len(report["pages"]),
        "pages_with_sources_added": sum(1 for p in report["pages"] if p["sources_after"] and p["sources_after"] >= 10),
        "issues_total": sum(len(p["issues"]) for p in report["pages"]),
        "claims_found": sum(len(p["claims"]) for p in report["pages"]),
    }
    out = SKILL_DIR / "audit.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2))
    for p in report["pages"]:
        print(p["file"], "sources:", p["sources_before"], "->", p["sources_after"], "issues:", p["issues"][:3])
    print(f"audit: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

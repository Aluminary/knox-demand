#!/usr/bin/env python3
"""Give every orphan page at least one inbound link by rotating it into related blocks."""
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
PAGES = sorted(CONTENT.glob("*.html"))

POPULAR = [
    "page102_siding-siding-repair.html",
    "page114_plumbing-repair-plumbing-repair-guide.html",
    "page42_hvac-hvac-maintenance.html",
    "page06-electrical.html",
    "page242_toilet-toilet-repair.html",
    "page222_sink-sink-repair.html",
    "page162_dryer-dryer-repair.html",
    "page182_refrigerator-refrigerator-repair.html",
    "page136_deck-deck-repair-cost.html",
    "page19-bed-bug-bites.html",
]


def norm(href: str) -> str:
    href = unquote(href)
    if href.startswith("/"):
        href = href[1:]
    if not href:
        return "index.html"
    if href.endswith("/"):
        href += "index.html"
    if not (CONTENT / href).exists() and (CONTENT / (href + ".html")).exists():
        href += ".html"
    return href


def main():
    soups = {}
    inbound = Counter()
    for p in PAGES:
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        soups[p.name] = soup
        for a in soup.find_all("a", href=True):
            n = norm(a["href"])
            if (CONTENT / n).exists() and n != p.name:
                inbound[n] += 1

    orphans = [p.name for p in PAGES if inbound[p.name] == 0 and p.name not in {
        "index.html", "browse.html", "glossary.html", "404.html"
    }]
    print("orphans:", len(orphans))
    if not orphans:
        return

    targets = [f for f in POPULAR if (CONTENT / f).exists()]
    # Fall back to any content pages with the most inbound links if the popular set is thin.
    if len(targets) < 5:
        targets = [f for f, _ in inbound.most_common(15) if (CONTENT / f).exists() and f not in targets]

    per = 16
    added = 0
    for i, orphan in enumerate(orphans):
        target = targets[i % len(targets)]
        soup = soups[target]
        block = soup.find("div", class_="related")
        if block is None:
            block = soup.new_tag("div", attrs={"class": "related"})
            block["style"] = "margin:28px 0;padding:18px 20px;background:#f5f7f9;border:1px solid #e3e7ea;border-radius:10px;"
            h2 = soup.new_tag("h2")
            h2.string = "More guides"
            h2["style"] = "margin:0 0 8px;font-size:18px;"
            ul = soup.new_tag("ul")
            ul["style"] = "margin:0;padding-left:20px;"
            block.append(h2)
            block.append(ul)
            main = soup.find("main")
            if main:
                main.append(block)
            else:
                soup.append(block)
        else:
            ul = block.find("ul")
            if ul is None:
                ul = soup.new_tag("ul")
                ul["style"] = "margin:0;padding-left:20px;"
                block.append(ul)

        existing = {norm(a["href"]) for a in ul.find_all("a", href=True)}
        if orphan in existing:
            continue
        osoup = soups[orphan]
        otitle = osoup.title.get_text(" ", strip=True) if osoup.title else orphan
        li = soup.new_tag("li")
        a = soup.new_tag("a", href=orphan)
        a.string = otitle
        li.append(a)
        ul.append(li)
        inbound[orphan] += 1
        added += 1

    # Write any page whose block changed.
    for f, soup in soups.items():
        (CONTENT / f).write_text(str(soup), encoding="utf-8")

    print("added links:", added)
    remaining = [p.name for p in PAGES if inbound[p.name] == 0 and p.name not in {
        "index.html", "browse.html", "glossary.html", "404.html"
    }]
    print("remaining orphans:", len(remaining), remaining[:10])


if __name__ == "__main__":
    main()
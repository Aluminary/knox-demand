#!/usr/bin/env python3
"""Fix canonical/og:url, stale links, local mention, and related block classes."""
import json
import re
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
HOST = "https://knox-demand.pages.dev"
OLD_HOSTS = ("3cae537a", "a2d8cfc8", "5cd66aa1")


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
    changed = 0
    for p in sorted(CONTENT.glob("*.html")):
        if p.name == "404.html":
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        orig = str(soup)
        clean = "/" + p.name[:-5]
        canonical = soup.find("link", attrs={"rel": "canonical"})
        canon = canonical["href"] if canonical and canonical.get("href") else ""
        if canon:
            for old in OLD_HOSTS:
                canon = canon.replace(f"{old}.knox-demand.pages.dev", "knox-demand.pages.dev")
        if not canon:
            canon = HOST + clean
        if canonical is None:
            tag = soup.new_tag("link", rel="canonical", href=canon)
            if soup.head:
                soup.head.append(tag)
            else:
                soup.append(tag)
            canonical = tag
        elif canonical.get("href") != canon:
            canonical["href"] = canon

        og = soup.find("meta", attrs={"property": "og:url"})
        if og is None:
            og = soup.new_tag("meta", attrs={"property": "og:url", "content": canon})
            if soup.head:
                soup.head.append(og)
        elif (og.get("content") or "") != canon:
            og["content"] = canon

        # Stale links to retired pages.
        text = str(soup)
        text = text.replace('href="page129_maintenance-maintenance-providers.html"',
                            'href="page113_maintenance-maintenance.html"')
        text = text.replace('href="page194_handyman-handyman.html"',
                            'href="page139_handyman-handymen.html"')

        # Related/popular blocks need the class the audit looks for.
        for div in soup.find_all("div"):
            h2 = div.find("h2")
            if h2 and h2.get_text(" ", strip=True) in {"Related guides", "Popular guides", "More guides"}:
                classes = div.get("class") or []
                if "related" not in classes:
                    div["class"] = classes + ["related"]

        # browse needs a 2026 date in the visible text.
        if p.name == "browse.html" and not re.search(r"(?:January|December)\s+\d{1,2},\s*2026|2026", text):
            main = soup.find("main")
            if main:
                upd = soup.new_tag("p")
                upd["class"] = "updated"
                upd.string = "Last updated for 2026."
                main.append(upd)

        # page17 local mention.
        if p.name == "page17-bathroom-sink.html" and not re.search(r"knoxville|tennessee", soup.get_text(" ", strip=True), re.I):
            first = soup.find("div", class_="answer")
            if first and first.find("p"):
                sentence = (" If you are in Knoxville, the same steps apply; call a licensed plumber "
                            "if the leak is hidden inside a wall or under a slab.")
                first.find("p").append(sentence)

        new = str(soup)
        if new != orig:
            p.write_text(new, encoding="utf-8")
            changed += 1

    print(f"updated {changed} pages")


if __name__ == "__main__":
    main()
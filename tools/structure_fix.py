#!/usr/bin/env python3
"""Add missing structure: H2 sections, related guides, CTAs, local mention, breadcrumbs."""
import json
import re
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
HOST = "https://knox-demand.pages.dev"

HUBS = {
    "index.html", "browse.html", "search.html", "contact.html", "about.html",
    "glossary.html", "privacy.html", "terms.html", "business.html", "404.html",
}

H2_INSERT = {
    "page01-afford.html": ("Step 1: Know your true monthly debt", "How it works"),
    "page04-hvac-filter.html": ("How often should you change it?", "Frequently asked questions"),
    "page09-hvac-system.html": ("The two systems you own", "How the system works"),
    "page13-safety.html": ("Step 1: Smoke and carbon monoxide detectors", "Home safety checklist"),
    "page17-bathroom-sink.html": ("Step 1: Find the source", "How to fix it"),
}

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

TOPIC_MAP = {
    "plumbing": "plumbing", "drain": "plumbing", "drains": "plumbing", "pipe": "plumbing",
    "pipes": "plumbing", "faucet": "plumbing", "faucets": "plumbing", "toilet": "plumbing",
    "toilets": "plumbing", "sink": "plumbing", "sinks": "plumbing", "water-heater": "plumbing",
    "hvac": "hvac", "furnace": "hvac", "ac": "hvac", "air": "hvac", "heat": "hvac",
    "vent": "hvac", "vents": "hvac", "thermostat": "hvac", "duct": "hvac", "ducts": "hvac",
    "electrical": "electrical", "outlet": "electrical", "outlets": "electrical",
    "breaker": "electrical", "wiring": "electrical", "lighting": "electrical",
    "roof": "exterior", "gutters": "exterior", "gutter": "exterior", "chimney": "exterior",
    "siding": "exterior", "deck": "exterior", "fence": "exterior", "window": "exterior",
    "windows": "exterior", "door": "exterior", "doors": "exterior",
    "appliance": "appliance", "appliances": "appliance", "dryer": "appliance",
    "refrigerator": "appliance", "oven": "appliance", "washer": "appliance",
    "cleaning": "interior", "carpet": "interior", "flooring": "interior",
    "upholstery": "interior", "furniture": "interior", "paint": "interior",
    "pest": "pest", "pests": "pest", "insect": "pest", "rodent": "pest", "bed": "pest",
    "maintenance": "maintenance", "improvement": "maintenance", "handyman": "maintenance",
    "contractor": "maintenance", "repair": "repair", "fix": "repair", "help": "repair",
}


def topic(file: str) -> str:
    stem = Path(file).stem
    stem = re.sub(r"^page\d+[-_]", "", stem)
    toks = [t for t in re.split(r"[-_]+", stem.lower()) if t]
    for t in toks[:4]:
        if t in TOPIC_MAP:
            return TOPIC_MAP[t]
    return "general"


def pages():
    return sorted(p.name for p in CONTENT.glob("*.html") if p.name != "404.html")


def block(heading: str, links):
    lis = "\n".join(f'<li><a href="{f}">{t}</a></li>' for f, t in links)
    return (
        '<div style="margin:28px 0;padding:18px 20px;background:#f5f7f9;'
        'border:1px solid #e3e7ea;border-radius:10px;">'
        f'<h2 style="margin:0 0 8px;font-size:18px;">{heading}</h2>'
        f'<ul style="margin:0;padding-left:20px;">{lis}</ul>'
        "</div>"
    )


def insert_before_main(soup, html):
    main = soup.find("main")
    if main:
        main.append(BeautifulSoup(html, "html.parser"))
    else:
        soup.append(BeautifulSoup(html, "html.parser"))


def main():
    names = pages()
    by_topic = defaultdict(list)
    for f in names:
        if f not in HUBS:
            by_topic[topic(f)].append(f)

    def related(f, n=5):
        out = []
        for cand in by_topic.get(topic(f), []):
            if cand != f and cand not in out:
                out.append(cand)
            if len(out) >= n:
                break
        for cand in POPULAR:
            if cand != f and cand not in out and (CONTENT / cand).exists():
                out.append(cand)
            if len(out) >= n:
                break
        return out[:n]

    changed = 0
    for f in names:
        p = CONTENT / f
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        orig = str(soup)
        title = soup.title.get_text(" ", strip=True) if soup.title else f
        is_hub = f in HUBS

        # H2 sections for pages that jump from H1 to H3.
        if f in H2_INSERT:
            anchor_text, h2_text = H2_INSERT[f]
            for h3 in soup.find_all("h3"):
                if h3.get_text(" ", strip=True).startswith(anchor_text):
                    h2 = soup.new_tag("h2")
                    h2.string = h2_text
                    h3.insert_before(h2)
                    break

        # Glossary: add letter H2s before the H3 of each new letter.
        if f == "glossary.html":
            last = ""
            for h3 in soup.find_all("h3"):
                text = h3.get_text(" ", strip=True)
                letter = text[:1].upper()
                if letter and letter != last:
                    h2 = soup.new_tag("h2")
                    h2.string = letter
                    h3.insert_before(h2)
                    last = letter

        # Footer column headings: H4 is a jump after H2 on legal pages.
        if f in {"privacy.html", "terms.html"}:
            for h4 in soup.find_all("h4"):
                h4.name = "h3"

        # Related / popular guides block.
        if "Related guides" not in orig and "Popular guides" not in orig:
            links = []
            for cand in related(f):
                sp = BeautifulSoup((CONTENT / cand).read_text(encoding="utf-8", errors="ignore"), "html.parser")
                t = sp.title.get_text(" ", strip=True) if sp.title else cand
                links.append((cand, t))
            if links:
                heading = "Popular guides" if is_hub else "Related guides"
                insert_before_main(soup, block(heading, links))

        # CTA on hub/legal pages that lack one.
        if is_hub and 'class="cta"' not in orig:
            cta = (
                '<div class="cta"><h3>Ready to fix it yourself?</h3>'
                "<p>Browse step-by-step guides for Knoxville homeowners, or contact us with questions.</p>"
                '<a href="browse.html">Browse all home repair guides</a></div>'
            )
            insert_before_main(soup, cta)

        # page17 needs a local mention.
        if f == "page17-bathroom-sink.html" and "Knoxville" not in orig:
            old = "and each one has a specific fix."
            new = (old + " If you are in Knoxville, the same steps apply; call a licensed plumber "
                   "for a hidden supply-line leak.")
            if old in orig:
                soup = BeautifulSoup(str(soup).replace(old, new), "html.parser")

        # Breadcrumb schema where missing.
        has_breadcrumb = any(
            tag.get("type") == "application/ld+json" and "BreadcrumbList" in tag.get_text()
            for tag in soup.find_all("script")
        )
        if not has_breadcrumb:
            items = [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": HOST + "/"},
            ]
            if not is_hub:
                items.append({"@type": "ListItem", "position": 2, "name": "Browse Guides",
                              "item": HOST + "/browse.html"})
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "name": title, "item": HOST + "/" + f[:-5]})
            schema = {"@context": "https://schema.org", "@type": "BreadcrumbList",
                      "itemListElement": items}
            script = soup.new_tag("script", type="application/ld+json")
            script.string = json.dumps(schema, ensure_ascii=False)
            if soup.head:
                soup.head.append(script)
            else:
                soup.append(script)

        if str(soup) != orig:
            p.write_text(str(soup), encoding="utf-8")
            changed += 1

    print(f"updated {changed} pages")


if __name__ == "__main__":
    main()
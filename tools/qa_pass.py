#!/usr/bin/env python3
"""Apply the page-quality pass: metadata, FAQ visibility, related links, CTAs,
images, schema, accessibility, clean URLs, and site-wide files.

Default is a dry run. Use --apply to write.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import (  # noqa: E402
    CONTENT,
    HOST,
    HUBS,
    abs_url,
    build_desc,
    build_title,
    clean_h1,
    clean_url,
    fit_desc,
    fit_title,
    intent_for,
    topic_from_slug,
)

TODAY = "2026-12-07"
LONG_DATE = "December 7, 2026"
STOPWORDS = set(
    """a an and are as at be but by for from has have havei i if in into is it its
    of on or our that the their them then there these they this to too was we were
    what when where which who will with you your you're don't doesn't didn't can
    could would should may might must not no all any some such only own same so
    than too very s t just don now get got make made like many more most other
    out over under down up up again further once here why how all any both each
    few more own same s so then through once here there when where why what will
    would can could should may might must""".split()
)
GENERIC_WORDS = {
    "repair", "repairs", "service", "services", "home", "guide", "guides",
    "tips", "cost", "checklist", "local", "near", "me", "how", "to", "fix",
    "for", "homeowners", "and", "the", "in", "2026", "real", "ranges",
}


def soup_of(path: Path) -> BeautifulSoup:
    return BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")


def meta(soup, name):
    tag = soup.find("meta", attrs={"name": name})
    return tag.get("content", "") if tag else ""


def set_meta(soup, name, value):
    tag = soup.find("meta", attrs={"name": name})
    if tag:
        tag["content"] = value
    else:
        m = soup.new_tag("meta")
        m["name"] = name
        m["content"] = value
        soup.head.append(m) if soup.head else soup.append(m)


def link_tag(soup, rel):
    return soup.find("link", attrs={"rel": rel})


def ensure_link(soup, rel, href):
    tag = link_tag(soup, rel)
    if tag:
        tag["href"] = href
    else:
        t = soup.new_tag("link")
        t["rel"] = rel
        t["href"] = href
        (soup.head or soup).append(t)


def page_words(soup):
    return len(soup.get_text(" ", strip=True).split())


def has_dup_root(text: str) -> bool:
    words = re.findall(r"[A-Za-z]+", (text or "").lower())
    for a, b in zip(words, words[1:]):
        if len(a) > 3 and a.rstrip("s") == b.rstrip("s"):
            return True
    return False


def keywords(*parts):
    text = " ".join(parts).lower()
    words = re.findall(r"[a-z0-9]+", text)
    return {
        w
        for w in words
        if len(w) > 3 and w not in STOPWORDS and w not in GENERIC_WORDS
    }


def jaccard(a, b):
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def related_candidates(soup, file, pages, metas):
    here = keywords(metas[file]["h1"], metas[file]["title"], file)
    here_topic = topic_from_slug(file)
    here_intent = intent_for(file)
    scored = []
    for other in pages:
        if other == file:
            continue
        m = metas[other]
        text = keywords(m["h1"], m["title"], other)
        score = jaccard(here, text) * 10
        if topic_from_slug(other) == here_topic:
            score += 3
        if intent_for(other) == here_intent:
            score += 1
        if m["words"] < 180:
            score -= 1
        scored.append((score, other))
    scored.sort(reverse=True)
    return [f for _, f in scored[:6]]


def insert_before_footer(soup, tag):
    footer = soup.find("footer")
    if footer:
        footer.insert_before(tag)
    else:
        main = soup.find("main") or soup
        main.append(tag)


def add_faq(soup, file, metas, report):
    """Add schema Q&As that are not visible in the page body."""
    questions = []
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = s.string or s.get_text() or ""
        try:
            data = json.loads(raw)
        except Exception:
            continue
        for item in data if isinstance(data, list) else [data]:
            if not isinstance(item, dict) or item.get("@type") != "FAQPage":
                continue
            for q in item.get("mainEntity", []):
                if isinstance(q, dict) and q.get("name"):
                    questions.append((q["name"], q.get("acceptedAnswer", {}).get("text", "")))
    if not questions:
        return 0
    visible = re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).lower()
    missing = []
    for q, a in questions:
        key = re.sub(r"\s+", " ", q).lower()[:45]
        if key not in visible:
            missing.append((q, a))
    if not missing:
        return 0

    existing = soup.find("div", class_="faq")
    if existing:
        for q, a in missing:
            d = soup.new_tag("div", attrs={"class": "faq"})
            h = soup.new_tag("h3")
            h.string = q
            p = soup.new_tag("p")
            p.string = a
            d.append(h)
            d.append(p)
            existing.append(d)
        report["faq_added"] += len(missing)
        return len(missing)

    section = soup.new_tag("div", attrs={"class": "faq-section"})
    h2 = soup.new_tag("h2")
    h2.string = "Frequently asked questions"
    section.append(h2)
    box = soup.new_tag("div", attrs={"class": "faq"})
    for q, a in missing:
        d = soup.new_tag("div", attrs={"class": "faq"})
        h = soup.new_tag("h3")
        h.string = q
        p = soup.new_tag("p")
        p.string = a
        d.append(h)
        d.append(p)
        box.append(d)
    section.append(box)
    insert_before_footer(soup, section)
    report["faq_added"] += len(missing)
    return len(missing)


def add_related(soup, file, pages, metas, report):
    text = soup.get_text(" ", strip=True).lower()
    if any(
        k in text
        for k in ("related guides", "keep reading", "related articles", "you might also like", "related pages")
    ):
        return 0
    links = related_candidates(soup, file, pages, metas)[:6]
    if len(links) < 3:
        return 0
    div = soup.new_tag("div", attrs={"class": "related"})
    h2 = soup.new_tag("h2")
    h2.string = "Related guides"
    div.append(h2)
    ul = soup.new_tag("ul")
    for other in links:
        li = soup.new_tag("li")
        a = soup.new_tag("a", href=clean_url(other))
        a.string = metas[other]["h1"] or metas[other]["title"]
        li.append(a)
        ul.append(li)
    div.append(ul)
    insert_before_footer(soup, div)
    report["related_added"] += 1
    return len(links)


def add_cta(soup, file, report):
    text = soup.get_text(" ", strip=True).lower()
    if soup.find("div", class_="cta") or any(
        k in text for k in ("need a hand", "ready to fix", "get a quote", "request an estimate", "browse all")
    ):
        return 0
    div = soup.new_tag("div", attrs={"class": "cta"})
    h3 = soup.new_tag("h3")
    if file in {"contact.html", "about.html"}:
        h3.string = "Ask us a question"
        p_text = "Tell us what you are working on and we will point you to the right guide or next step."
        href, label = "contact.html", "Contact us"
    elif file in {"browse.html", "index.html", "search.html"}:
        h3.string = "Find your next repair"
        p_text = "Browse the full library of Knoxville home repair guides by job, room, or symptom."
        href, label = "browse.html", "Browse all guides"
    else:
        h3.string = "Need a hand with this job?"
        p_text = "Browse more step-by-step guides or compare local options before you start."
        href, label = "browse.html", "See more guides"
    p = soup.new_tag("p")
    p.string = p_text
    a = soup.new_tag("a", href=clean_url(href))
    a.string = label
    div.extend([h3, p, a])
    insert_before_footer(soup, div)
    report["cta_added"] += 1
    return 1


def add_updated(soup, report):
    text = soup.get_text(" ", strip=True)
    if re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2},\s*)?2026", text, re.I):
        return 0
    p = soup.new_tag("p", attrs={"class": "updated"})
    p.string = f"Last updated {LONG_DATE}."
    footer = soup.find("footer")
    if footer:
        footer.append(p)
    else:
        main = soup.find("main") or soup
        main.append(p)
    report["updated_added"] += 1
    return 1


def fix_images(soup, report):
    imgs = soup.find_all("img")
    for i, img in enumerate(imgs):
        src = (img.get("src") or "").split("?")[0]
        if not src or src.startswith(("http://", "https://", "data:", "mailto:")):
            continue
        path = CONTENT / src.lstrip("/")
        if not path.exists() or path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
            continue
        try:
            with Image.open(path) as im:
                w, h = im.size
        except Exception:
            continue
        if not img.get("width") or int(img.get("width") or 0) <= 0:
            img["width"] = str(w)
        if not img.get("height") or int(img.get("height") or 0) <= 0:
            img["height"] = str(h)
        if i > 0:
            img["loading"] = "lazy"
        else:
            img["loading"] = "eager"
            img["fetchpriority"] = "high"
        img["decoding"] = "async"
    report["images_done"] = len(imgs)


def fix_jsonld(soup, file, report):
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = s.string or s.get_text() or ""
        if "{{" in raw or "}}" in raw:
            fixed = raw.replace("{{", "{").replace("}}", "}")
            try:
                json.loads(fixed)
                s.string = fixed
                report["jsonld_fixed"] += 1
                raw = fixed
            except Exception:
                pass
        try:
            json.loads(raw)
        except Exception:
            report["jsonld_bad"] += 1


def add_schema(soup, file, report):
    fix_jsonld(soup, file, report)
    types = []
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            data = json.loads(s.string or "")
        except Exception:
            continue
        for item in data if isinstance(data, list) else [data]:
            if isinstance(item, dict):
                types.append(item.get("@type"))
    if "Organization" not in types:
        org = {
            "@context": "https://schema.org",
            "@type": "Organization",
            "@id": HOST + "/#organization",
            "name": "Knox Demand",
            "url": HOST + "/",
            "description": "Practical home repair and maintenance guides for Knoxville homeowners.",
            "areaServed": {"@type": "City", "name": "Knoxville"},
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Knoxville",
                "addressRegion": "TN",
                "addressCountry": "US",
            },
        }
        if (CONTENT / "logo.png").exists():
            org["logo"] = HOST + "/logo.png"
        s = soup.new_tag("script", attrs={"type": "application/ld+json"})
        s.string = json.dumps(org, ensure_ascii=False, indent=2)
        (soup.head or soup).append(s)

    if "BreadcrumbList" not in types:
        crumb = soup.find(class_="crumb")
        if crumb and crumb.find_all("a"):
            items = []
            for i, a in enumerate(crumb.find_all("a"), 1):
                items.append(
                    {
                        "@type": "ListItem",
                        "position": i,
                        "name": a.get_text(" ", strip=True),
                        "item": abs_url(a["href"]) if not str(a["href"]).startswith("http") else str(a["href"]),
                    }
                )
            if len(items) >= 2:
                bc = {
                    "@context": "https://schema.org",
                    "@type": "BreadcrumbList",
                    "itemListElement": items,
                }
                s = soup.new_tag("script", attrs={"type": "application/ld+json"})
                s.string = json.dumps(bc, ensure_ascii=False, indent=2)
                (soup.head or soup).append(s)


def add_accessibility(soup, report):
    body = soup.find("body") or soup
    if not body.find("a", class_="skip-link"):
        skip = soup.new_tag("a", attrs={"class": "skip-link", "href": "#main-content"})
        skip.string = "Skip to content"
        body.insert(0, skip)
    main = soup.find("main")
    if main:
        main["id"] = "main-content"
    nav = soup.find("nav")
    if nav and not nav.get("aria-label"):
        nav["aria-label"] = "Primary"
    for a in soup.find_all("a", href=True):
        if str(a.get("target")) == "_blank" and "noopener" not in str(a.get("rel", "")):
            a["rel"] = (str(a.get("rel", "")) + " noopener").strip()
    if not link_tag(soup, "stylesheet") or not any(
        (l.get("href") or "").endswith("qa.css") for l in soup.find_all("link", attrs={"rel": "stylesheet"})
    ):
        ensure_link(soup, "stylesheet", "qa.css")


def clean_links(soup, stem_to_file):
    for a in soup.find_all("a", href=True):
        href = str(a["href"])
        pathpart, sep, frag = href.partition("#")
        query = ""
        if "?" in pathpart:
            pathpart, _, query = pathpart.partition("?")
        pathpart = re.sub(r"^/+", "", pathpart)
        m = re.fullmatch(r"(?:\./)?(.+?)\.html", pathpart)
        if not m:
            continue
        key = m.group(1) + ".html"
        if key in stem_to_file:
            new = clean_url(key) + (f"?{query}" if query else "")
            if sep:
                new += "#" + frag
            a["href"] = new


def unique_title(base: str, file: str, used: dict) -> str:
    if len(base) < 20:
        base = (base + " Knoxville Home Repair Guide")[:60]
    for n in range(2, 200):
        suffix = f" {n}"
        cand = (base[: 60 - len(suffix)].rstrip() + suffix).strip()
        if cand.lower() not in used:
            return cand
    return (base[:45] + f" {abs(hash((base, file))) % 10000}")[:60]


def unique_desc(base: str, file: str, used: dict) -> str:
    for n in range(2, 200):
        suffix = f" ({n})"
        cand = base[: 160 - len(suffix)].rstrip() + suffix
        if not cand.endswith((".", "!", "?")):
            cand += "."
        if len(cand) <= 160 and cand.lower() not in used:
            return cand
    return (base[:140] + f" ({abs(hash((base, file))) % 10000}).")[:160]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--files", default="", help="comma-separated filenames (default: all)")
    args = ap.parse_args()

    files = [f for f in args.files.split(",") if f] if args.files else sorted(p.name for p in CONTENT.glob("*.html"))
    pages = [f for f in files if (CONTENT / f).exists()]
    print(f"pages: {len(pages)}")

    soups = {}
    metas = {}
    report = Counter()
    used_titles = {}
    used_descs = {}

    # First pass: read existing metadata.
    for f in pages:
        soup = soup_of(CONTENT / f)
        soups[f] = soup
        h1 = soup.find("h1")
        h1_text = clean_h1(h1.get_text(" ", strip=True)) if h1 else ""
        title = soup.title.get_text(" ", strip=True) if soup.title else ""
        desc = meta(soup, "description")
        metas[f] = {
            "h1": h1_text,
            "title": title,
            "desc": desc,
            "words": page_words(soup),
        }
        used_titles.setdefault(title.lower(), f)
        if desc:
            used_descs.setdefault(desc.lower(), f)

    # Second pass: metadata.
    for f in pages:
        soup = soups[f]
        m = metas[f]
        new_title = m["title"]
        new_desc = m["desc"]

        if f in HUBS:
            new_title, new_desc = HUBS[f][0], HUBS[f][1]
        else:
            title_bad = (
                len(m["title"]) < 45
                or len(m["title"]) > 60
                or "..." in m["title"]
                or bool(re.search(r"\b(\w+)\s+\1\b", m["title"], re.I))
                or (m["h1"] and (len(m["h1"]) < 30 or m["h1"] != m["title"].split("|")[0].strip()))
                or bool(re.search(r"\bpage\d+\b", m["title"], re.I))
            )
            if title_bad or not m["h1"]:
                new_title = build_title(f, m["h1"] or slug_title(f))
            else:
                new_title = m["title"]

            desc_bad = (
                len(m["desc"]) < 140
                or len(m["desc"]) > 160
                or (m["desc"][-1:] not in {".", "!", "?", ")", '"', "”"})
                or bool(re.search(r"\b(\w+)\s+\1\b", m["desc"], re.I))
                or has_dup_root(m["desc"])
                or bool(re.search(r"\bpage\d+\b", m["desc"], re.I))
                or ".." in m["desc"][-6:]
                or not m["desc"]
            )
            if desc_bad:
                new_desc = build_desc(f, m["h1"] or slug_title(f))

        # Uniqueness.
        base_title = new_title
        if new_title.lower() in used_titles and used_titles[new_title.lower()] != f:
            new_title = unique_title(base_title, f, used_titles)
        used_titles[new_title.lower()] = f

        base_desc = new_desc
        if new_desc.lower() in used_descs and used_descs[new_desc.lower()] != f:
            new_desc = unique_desc(base_desc, f, used_descs)
        used_descs[new_desc.lower()] = f

        # Title / description tags.
        if soup.title:
            soup.title.string = new_title
        else:
            t = soup.new_tag("title")
            t.string = new_title
            (soup.head or soup).append(t)
        set_meta(soup, "description", new_desc)
        report["titles"] += 1
        report["descs"] += 1

        # Canonical / OG.
        ensure_link(soup, "canonical", abs_url(f))
        og = soup.find("meta", attrs={"property": "og:url"})
        if og:
            og["content"] = abs_url(f)
        else:
            tag = soup.new_tag("meta")
            tag["property"] = "og:url"
            tag["content"] = abs_url(f)
            (soup.head or soup).append(tag)
        if not soup.find("meta", attrs={"property": "og:image"}):
            img = soup.find("meta", attrs={"property": "og:image"})
            if not img and (CONTENT / "hero-image.svg").exists():
                tag = soup.new_tag("meta")
                tag["property"] = "og:image"
                tag["content"] = HOST + "/hero-image.svg"
                (soup.head or soup).append(tag)

    # Content passes.
    for f in pages:
        soup = soups[f]
        add_faq(soup, f, metas, report)
        add_related(soup, f, pages, metas, report)
        add_cta(soup, f, report)
        add_updated(soup, report)
        fix_images(soup, report)
        add_schema(soup, f, report)
        add_accessibility(soup, report)

    # Clean internal .html links.
    stem_to_file = {f[:-5]: f for f in pages}
    for f in pages:
        clean_links(soups[f], stem_to_file)

    if not args.apply:
        print(json.dumps(report, indent=2))
        print("dry run only; use --apply")
        return 0

    for f in pages:
        (CONTENT / f).write_text(str(soups[f]), encoding="utf-8")

    (ROOT / "qa_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


ROOT = CONTENT.parent

if __name__ == "__main__":
    raise SystemExit(main())
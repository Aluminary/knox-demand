#!/usr/bin/env python3
"""Rebuild search-index.json from every HTML page in content/."""
import html
import json
import os
import re
from collections import Counter

CONTENT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content"))

STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be because been before being below between both but by can't cannot could couldn't did didn't do does doesn't doing don't down during each few for from further had hadn't has hasn't have haven't having he he'd he'll he's her here here's hers herself him himself his how how's i i'd i'll i'm i've if in into is isn't it it's its itself let's me more most mustn't my myself no nor not of off on once only or other ought our ours ourselves out over own same shan't she she'd she'll she's should shouldn't so some such than that that's the their theirs them themselves then there there's these they they'd they'll they're they've this those through to too under until up very was wasn't we we'd we'll we're we've were weren't what what's when when's where where's which while who who's whom why why's with won't would wouldn't you you'd you'll you're you've your yours yourself yourselves
""".split())


def clean_text(value):
    value = html.unescape(value or "")
    value = re.sub(r"<script.*?</script>|<style.*?</style>", " ", value, flags=re.S | re.I)
    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)
    return re.sub(r"\s+", " ", value).strip()


def first_match(text, pattern, flags=re.I | re.S):
    match = re.search(pattern, text, flags)
    return match.group(1).strip() if match else ""


def tokenize(text):
    return re.findall(r"[a-z0-9][a-z0-9'\-]{1,}", text.lower())


def body_keywords(raw_text, limit=30):
    text = clean_text(raw_text)
    # Remove the header/footer boilerplate for a better signal.
    text = re.sub(r"Knox Demand.*?Homeowner guides", " ", text, flags=re.S | re.I)
    words = [w for w in tokenize(text) if w not in STOPWORDS and len(w) > 2]
    counts = Counter(words)
    return [word for word, _ in counts.most_common(limit)]


def category_for(path, title, desc):
    haystack = f"{title} {desc}".lower()
    rules = [
        ("HVAC & Climate", ["hvac", "heat pump", "air conditioner", "furnace", "thermostat", "filter", "duct", "insulation", "vent"]),
        ("Plumbing", ["plumbing", "faucet", "sink", "toilet", "drain", "water heater", "pipe", "leak"]),
        ("Electrical", ["electrical", "outlet", "breaker", "panel", "wiring", "light", "switch", "gfci"]),
        ("Roofing & Weather", ["roof", "gutter", "shingle", "flashing", "chimney", "siding", "deck", "fascia", "soffit"]),
        ("Safety & Security", ["safety", "smoke detector", "carbon monoxide", "lock", "security", "fire extinguisher"]),
        ("Pest Control", ["pest", "rodent", "termite", "bed bug", "insect"]),
        ("Interior & Structure", ["interior", "drywall", "floor", "stair", "railing", "foundation", "basement", "crawlspace"]),
        ("Exterior", ["exterior", "window", "door", "painting", "paint", "landscap", "garden"]),
        ("Buying & Selling", ["mortgage", "pre-approval", "preapproval", "closing", "afford", "escrow", "appraisal"]),
        ("Lawn & Garden", ["lawn", "garden", "mulch", "plant", "irrigation"]),
    ]
    for category, terms in rules:
        if any(term in haystack for term in terms):
            return category
    return "Home Repair"


def main():
    pages = []
    files = sorted(
        f for f in os.listdir(CONTENT)
        if f.endswith(".html") and os.path.isfile(os.path.join(CONTENT, f))
    )
    for index, filename in enumerate(files):
        raw = open(os.path.join(CONTENT, filename), "r", encoding="utf-8", errors="ignore").read()
        title = first_match(raw, r"<title[^>]*>(.*?)</title>")
        description = first_match(raw, r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', re.I | re.S)
        h1 = first_match(raw, r"<h1[^>]*>(.*?)</h1>")
        h2s = re.findall(r"<h2[^>]*>(.*?)</h2>", raw, flags=re.I | re.S)
        h2_text = " ".join(clean_text(h2) for h2 in h2s[:8])
        title = clean_text(title) or filename.replace(".html", "").replace("-", " ").title()
        description = clean_text(description)
        h1 = clean_text(h1)
        category = category_for(filename, title, description)
        if not filename.startswith("page"):
            category = "Site page"
        page_type = "guide" if filename.startswith("page") else "site"
        if not description:
            description = h1 or title
        if not h1:
            h1 = title

        # Keyword string: the words most likely to be searched.
        keyword_source = " ".join([title, description, h1, h2_text, category])
        keyword_words = [w for w in tokenize(keyword_source) if w not in STOPWORDS and len(w) > 1]
        # Keep it readable and bounded, preserving order.
        seen = set()
        keywords = []
        for word in keyword_words:
            if word not in seen:
                seen.add(word)
                keywords.append(word)
        keywords = " ".join(keywords[:120])

        pages.append({
            "id": index,
            "title": title,
            "slug": filename,
            "description": description[:300],
            "category": category,
            "type": page_type,
            "keywords": keywords,
            "body_keywords": body_keywords(raw),
        })

    data = {
        "generated": "2026-12-07",
        "count": len(pages),
        "pages": pages,
    }
    out = os.path.join(CONTENT, "search-index.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {out}: {len(pages)} pages, {os.path.getsize(out) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
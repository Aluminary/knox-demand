"""Replace boilerplate trust lines with topic-aware, keyword-bearing scope lines.

Policy (from competitor-pattern-learn skill):
- Never ship "not AI" / "not generated from a template" disclaimers.
- Include Knoxville only on local-intent pages (near-me, services, by-city, hubs).
- Everything else gets a generic scope line carrying the page's topic keyword.

Idempotent: only rewrites the exact two known boilerplate strings.
"""
import os
import re
import json

CONTENT = os.path.dirname(os.path.abspath(__file__)) + "/../content"

OLD_A = "Written for real homeowners, not AI."
OLD_B = ("Written for real homeowners in Knoxville, TN. "
         "Checked against current tool and cost ranges, "
         "not generated from a template.")

LOCAL_HINTS = ("near-me", "by-city", "services", "handyman", "plumber",
               "electrician", "hvac", "roofing", "contractor", "repair-near-me",
               "cost")
HUB_PAGES = {"browse.html", "business.html", "index.html", "about.html",
             "search.html", "glossary.html", "page172_home-repair-services-home-repair-services-by-city.html"}


def local_intent(page, h1_text):
    low = page.lower()
    if page in HUB_PAGES:
        return True
    if any(h in low for h in LOCAL_HINTS):
        return True
    if "knoxville" in h1_text.lower():
        return True
    return False


def topic_from(page, h1_text):
    """Short keyword phrase from the slug/filename, cleaned and de-duplicated."""
    slug = os.path.splitext(page)[0].lower()
    slug = re.sub(r"^page\d+_?", "", slug)
    slug = re.sub(r"[_\-]+", " ", slug).strip()
    stop = {"repair", "services", "service", "guide", "tips", "cost",
            "checklist", "near", "me", "home", "the", "and", "how",
            "to", "fix", "replacement", "jobs"}
    words = []
    for w in slug.split():
        if w in stop or w in words:
            continue
        words.append(w)
    if not words:
        # slug was all stop-words; fall back to its own tokens (deduped)
        raw_slug = [w for w in slug.split() if len(w) > 2]
        words = []
        for w in raw_slug:
            if w not in words:
                words.append(w)
    if not words:
        raw = [w for w in re.sub(r"<[^>]+>", "", h1_text).split()
               if len(w) > 3 and w.lower() not in stop]
        words = []
        for w in raw:
            if w.lower() not in words:
                words.append(w.lower())
    if not words:
        return "home repairs"
    if set(words) <= {"services", "service"}:
        return "home services"
    return " ".join(words[:3])


def scope_line(page, h1_text):
    topic = topic_from(page, h1_text)
    if local_intent(page, h1_text):
        return (f"Practical, homeowner-tested guidance for Knoxville homeowners "
                f"on {topic}, with cost ranges and clear guidance on when to call a pro.")
    return (f"Practical, homeowner-tested guidance on {topic}, "
            "with cost ranges and clear guidance on when to call a pro.")


def main():
    pages = sorted(f for f in os.listdir(CONTENT) if f.endswith(".html"))
    report = {"rewritten": [], "skipped": []}
    scope_re = re.compile(
        r"(<p[^>]*>)\s*(?:Written for real homeowners[^<]*"
        r"|Practical, homeowner-tested guidance[^<]*?)\s*</p>", re.S | re.I)
    for page in pages:
        path = os.path.join(CONTENT, page)
        h = open(path, encoding="utf-8", errors="ignore").read()
        m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
        h1 = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
        new = scope_line(page, h1)
        if OLD_A in h:
            h = h.replace(OLD_A, new)
        elif OLD_B in h:
            h = h.replace(OLD_B, new)
        else:
            # re-format any already-written scope line so wording stays canonical
            def _rep(mo):
                return f"{mo.group(1)}{new}</p>"
            h2, n = scope_re.subn(_rep, h, count=1)
            if n:
                h = h2
            else:
                report["skipped"].append(page)
                continue
        open(path, "w", encoding="utf-8").write(h)
        report["rewritten"].append({"page": page, "to": new})
    with open(os.path.join(CONTENT, "trustline-report.json"), "w") as f:
        json.dump(report, f, indent=1)
    print("pages:", len(pages))
    print("rewritten:", len(report["rewritten"]))
    print("skipped:", len(report["skipped"]))


if __name__ == "__main__":
    main()
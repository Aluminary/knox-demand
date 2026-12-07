"""Shared helpers for the Knox Demand page-quality pass."""
import re
from pathlib import Path
from urllib.parse import urlparse

HOST = "https://knox-demand.pages.dev"
CONTENT = Path(__file__).resolve().parent.parent / "content"

HUBS = {
    "index.html": (
        "Knox Demand | Home Repair Guides for Knoxville Homes",
        "Practical home repair guides for Knoxville homeowners: plumbing, HVAC, electrical, roofing, and maintenance, with steps, costs, and safety notes.",
    ),
    "browse.html": (
        "Browse All Home Repair Guides for Knoxville homeowners",
        "Browse Knox Demand's guides by job and topic, from faucet and toilet repair to HVAC, roofing, and indoor air quality. Find a step-by-step plan for your home.",
    ),
    "search.html": (
        "Search Knox Demand Home Repair Guides",
        "Search Knox Demand's Knoxville home repair guides by problem, room, or job. Find step-by-step fixes, cost ranges, and tips from real homeowner scenarios.",
    ),
    "contact.html": (
        "Contact Knox Demand | Knoxville Home Repair Help",
        "Questions about a Knox Demand guide or a repair project? Contact the Knox Demand team for feedback, corrections, or homeowner questions.",
    ),
    "glossary.html": (
        "Knox Demand Home Repair Glossary: Plain-English Definitions",
        "Plain-English definitions of common home repair, HVAC, plumbing, and safety terms so you can read a quote, invoice, or manual with confidence.",
    ),
    "about.html": (
        "About Knox Demand | Knoxville Homeowner Guides",
        "Knox Demand publishes practical home repair and maintenance guides for Knoxville homeowners, written from field experience and current product guidance.",
    ),
    "privacy.html": (
        "Privacy Policy Knox Demand Home Repair Guides",
        "How Knox Demand collects, uses, and protects information on its home repair guides, including analytics, cookies, and your choices.",
    ),
    "terms.html": (
        "Terms of Use Knox Demand Home Repair Guides",
        "Terms of use for Knox Demand's home repair guides, including intended use, safety limits, disclaimers, and content permissions.",
    ),
    "business.html": (
        "Knox Demand | Customer & Demand Help in Knoxville, TN",
        "Customer and demand-generation help for Knoxville home service businesses: local landing pages, service pages, and practical marketing guidance.",
    ),
}

STOP = {
    "page", "repair", "repairs", "service", "services", "near", "me", "home",
    "guides", "guide", "tips", "cost", "checklist", "how", "to", "fix", "the",
    "for", "homeowners", "local", "companies", "providers", "and", "in", "2026",
    "real", "ranges", "near-me", "near_me", "do", "it", "your", "with",
}
GENERIC_TOPICS = {"fix", "help", "diy", "home", "services", "service", "repair"}


def clean_url(file: str) -> str:
    if file == "index.html":
        return "/"
    return "/" + file[:-5]


def abs_url(file: str) -> str:
    return HOST + clean_url(file)


def _collapse_dupes(s: str) -> str:
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+)\s+\1\b", r"\1", s, flags=re.I)
    return s


def clean_h1(h1: str) -> str:
    s = re.sub(r"\s*[|—–-]\s*Knox.*$", "", h1 or "", flags=re.I)
    s = re.sub(r"\s+", " ", s).strip(" -–—")
    s = _collapse_dupes(s)
    s = s.replace("Home Services Services", "Home Services")
    m = re.match(r"Complete Guide to (.+?) for Homeowners$", s, re.I)
    if m:
        topic = m.group(1).strip()
        if topic.lower() not in {"fix", "repair", "home help"}:
            s = f"{topic}: A Complete Guide"
    s = re.sub(r"\s*\.\.\.\s*$", "", s).strip()
    s = s.replace("How Much Does Home Repair Repair Cost", "How Much Does Home Repair Cost")
    return s


def topic_from_slug(file: str) -> str:
    stem = Path(file).stem
    stem = re.sub(r"^page\d+[-_]", "", stem)
    toks = [t for t in re.split(r"[-_]+", stem.lower()) if t]
    kept = [t for t in toks if t not in STOP and not t.isdigit()]
    if not kept:
        return "home"
    return kept[0].strip("_-") or "home"


def topic_phrase(topic: str) -> str:
    t = topic.lower()
    if t in {"appliances", "services", "repairs", "contractors"}:
        return t[:-1]
    if t == "diy":
        return "DIY"
    return t


def intent_for(file: str, h1: str = "") -> str:
    text = f"{file} {h1}".lower()
    if "near-me" in text or "near me" in text or "near you" in text:
        return "near"
    if "cost" in text:
        return "cost"
    if "checklist" in text:
        return "checklist"
    if "tips" in text:
        return "tips"
    if "services" in text or "service" in text:
        return "services"
    if "repair" in text or "fix" in text:
        return "repair"
    return "guide"


def slug_title(file: str) -> str:
    topic = topic_from_slug(file)
    intent = intent_for(file)
    t = topic_phrase(topic)
    if t == "home":
        t = "Home Repair"
    if intent == "near":
        return f"Local {t} Repair Services Near You (How to Choose)"
    if intent == "cost":
        return f"How Much Does {t} Repair Cost in 2026? (Real Ranges)"
    if intent == "checklist":
        return f"{t} Checklist: What to Inspect Before You Start"
    if intent == "tips":
        return f"{t} Tips: 10 Things Homeowners Get Wrong"
    if intent == "services":
        return f"{t} Services: What to Expect and How to Choose"
    if intent == "guide":
        return f"A Complete Guide to {t} for Knoxville Homeowners"
    if intent == "repair" and t == "Home Repair":
        return "How to Fix Common Home Repairs in 30 Minutes (No Pro Needed)"
    return f"How to Fix {t} in 30 Minutes (No Pro Needed)"


def is_weak_title(title: str, file: str) -> bool:
    t = (title or "").lower()
    if len(t) < 20:
        return True
    if "for homeowners" in t and len(t.split()) <= 7:
        return True
    if re.search(r"\b(\w+)\s+\1\b", t):
        return True
    if any(x in t for x in {"how to fix fix", "complete guide to fix", "services services", "home repair repair"}):
        return True
    return False


def fit_title(title: str, file: str) -> str:
    t = _collapse_dupes(re.sub(r"\s+", " ", title or "").strip(" –—"))
    t = re.sub(r"\s*\.\.\.\s*$", "", t).strip()
    if len(t) > 60:
        t2 = re.sub(r"\s*\(How to Choose\)", "", t)
        t = t2 if len(t2) <= 60 else t[:57].rsplit(" ", 1)[0]
    if len(t) < 40 and "complete guide" not in t.lower():
        t = t + " — A Complete Guide"
    if len(t) < 50:
        if "complete guide" in t.lower():
            cand = t + " for Homeowners"
            if len(cand) <= 60:
                t = cand
            elif len(t) < 50 and "knoxville" not in t.lower():
                t += " in Knoxville"
        elif "knoxville" not in t.lower():
            cand = t + " in Knoxville"
            t = cand if len(cand) <= 60 else t
        if len(t) < 50 and "complete guide" not in t.lower() and not t.lower().endswith("guide"):
            t = (t + " Guide")[:60]
    return t[:60].strip()


def build_title(file: str, h1: str) -> str:
    if file in HUBS:
        return HUBS[file][0]
    t = clean_h1(h1)
    if is_weak_title(t, file):
        t = slug_title(file)
    return fit_title(t, file)


def fit_desc(text: str, file: str = "") -> str:
    d = re.sub(r"\s+", " ", text or "").strip()
    d = re.sub(r"\s*\.\.\.\s*$", "", d).strip()
    if len(d) > 160:
        window = d[:160]
        cut = None
        for sep in (". ", "? ", "! "):
            idx = window.rfind(sep)
            if idx >= 110:
                cut = window[: idx + 1]
                break
        if cut is None:
            cut = window.rsplit(" ", 1)[0].rstrip(" ,;:") + "."
        d = cut
    if len(d) < 130:
        d = d.rstrip(".!") + " A practical guide for Knoxville homeowners."
    if len(d) > 160:
        d = d[:157].rsplit(" ", 1)[0].rstrip(" ,;:") + "."
    if not d.endswith((". ", "! ", "? ")):
        d = d.rstrip(".!") + "."
    return d


def build_desc(file: str, h1: str) -> str:
    if file in HUBS:
        return HUBS[file][1]
    lead = clean_h1(h1) or slug_title(file)
    if is_weak_title(lead, file):
        lead = slug_title(file)
    if not lead.endswith((".", "!", "?")):
        lead += "."
    intent = intent_for(file, lead)
    if intent == "near":
        body = "Learn what to ask, how to compare quotes, and what a fair price looks like in Knoxville."
    elif intent == "cost":
        body = "Typical costs, what drives price, and how to compare bids without choosing the cheapest number."
    elif intent == "checklist":
        body = "What to inspect before you start, the tools to bring, the red flags that mean stop, and the questions to ask before you call a pro."
    elif intent == "tips":
        body = "Avoid common mistakes, spot problems early, and save money with practical Knoxville guidance."
    elif intent == "services":
        body = "What is included, how to choose a trustworthy provider, and what a professional visit looks like."
    elif intent == "repair":
        body = "Diagnose the problem, fix what you safely can, and know when to call a licensed pro."
    else:
        body = "Clear steps, cost ranges, and safety notes for Knoxville homeowners."
    base = f"{lead} {body}"
    if len(base) < 125:
        base += " A practical guide for Knoxville homeowners."
    return fit_desc(base, file)
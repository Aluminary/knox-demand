#!/usr/bin/env python3
"""Fix remaining short/suffixed titles: unique, 50-60 chars, no page/topic noise."""
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
AUDIT = ROOT / "tools" / "site_audit.json"

# The 32 pages that still carried a " 2"/" 3" suffix after the near-duplicate merge.
SPECIAL = {
    "page114_handyman-services-handyman.html": "Handyman Services: What to Expect and How to Choose",
    "page124_services-service-home.html": "Home Services: What to Expect and How to Choose",
    "page145_handyman-handyman-guide.html": "Handyman: A Complete Guide for Knoxville Homeowners",
    "page152_home-improvement-home-improvements-near-me.html": "Local Home Improvement Services Near You in Knoxville",
    "page154_home-home-repair.html": "How to Fix Common Home Repairs in 30 Minutes (No Pro Needed)",
    "page156_home-home-repair-near-me.html": "Local Home Repair Services Near You (How to Choose)",
    "page160_pest_control-pest_control-repairs-near-me.html": "Local Pest Control Services Near You (How to Choose)",
    "page162_home-home-repair-checklist.html": "Home Repair Checklist: What to Inspect Before You Start",
    "page166_home-home-repair-guide.html": "Home Repair: A Complete Guide for Knoxville Homeowners",
    "page170_home-home-repair-services.html": "Home Repair Services: How to Choose the Right One",
    "page173_home-improvement-home-improvement.html": "A Complete Guide to Home Improvement for Knoxville Homes",
    "page174_maintenance-maintenance.html": "A Complete Guide to Home Maintenance for Knoxville Homes",
    "page178_local-home-repairs-local-home-repair-near-me.html": "Local Home Repair Services Near You (How to Choose)",
    "page186_local-home-repairs-local-home-home-repair.html": "How to Fix Local Home Repairs in 30 Minutes (No Pro Needed)",
    "page200_refrigerator-refrigerator-repairs-near-me.html": "Local Refrigerator Repair Services Near You (How to Choose)",
    "page214_DIY-diy.html": "A Complete Guide to DIY for Knoxville Homeowners",
    "page55_service-plumbing-service-near-me.html": "Local Plumbing Repair Services Near You (How to Choose)",
    "page57_hvac-vent-cleaning.html": "HVAC Vent Cleaning: A Complete Guide for Knoxville Homes",
    "page59_hvac-heat-recovery-ventilator.html": "HVAC Heat Recovery Ventilator: What Homeowners Need",
    "page66_clothing-clothing-repair-near-me.html": "Local Clothing Repair Services Near You (How to Choose)",
    "page93_repair-service-repair-service.html": "Repair Services: What to Expect and How to Choose",
    "page107_repair-service-repair-service-cost.html": "How Much Does Repair Service Cost in 2026? (Real Ranges)",
    "page109_repair-service-repair-service-providers.html": "How to Hire a Repair Service: Scope, Quotes, Red Flags",
    "page111_repair-service-repair-service-near-me.html": "Local Repair Service: How to Choose a Pro Near You",
    "page154_home-home-repair.html": "How to Fix Common Home Repairs in 30 Minutes (No Pro Needed)",
    "page158_home-home-repair-tips.html": "Home Repair Tips: 10 Mistakes Homeowners Make in Knoxville",
    "page162_home-home-repair-checklist.html": "Home Repair Checklist: What to Inspect Before You Start",
    "page166_home-home-repair-guide.html": "Home Repair: A Complete Guide for Knoxville Homeowners",
    "page170_home-home-repair-services.html": "Home Repair Services: How to Choose the Right One",
    "page173_home-improvement-home-improvement.html": "A Complete Guide to Home Improvement for Knoxville Homes",
    "page174_maintenance-maintenance.html": "A Complete Guide to Home Maintenance for Knoxville Homes",
    "page178_local-home-repairs-local-home-repair-near-me.html": "Local Home Repair Services Near You (How to Choose)",
    "page186_local-home-repairs-local-home-home-repair.html": "How to Fix Local Home Repairs in 30 Minutes (No Pro Needed)",
    "page200_refrigerator-refrigerator-repairs-near-me.html": "Local Refrigerator Repair Services Near You (How to Choose)",
    "page214_DIY-diy.html": "A Complete Guide to DIY for Knoxville Homeowners",
    "page55_service-plumbing-service-near-me.html": "Local Plumbing Repair Services Near You (How to Choose)",
    "page57_hvac-vent-cleaning.html": "HVAC Vent Cleaning: A Complete Guide for Knoxville Homes",
    "page59_hvac-heat-recovery-ventilator.html": "HVAC Heat Recovery Ventilator: What Homeowners Need",
    "page66_clothing-clothing-repair-near-me.html": "Local Clothing Repair Services Near You (How to Choose)",
    "page93_repair-service-repair-service.html": "Repair Services: What to Expect and How to Choose",
    "page107_repair-service-repair-service-cost.html": "How Much Does Repair Service Cost in 2026? (Real Ranges)",
    "page109_repair-service-repair-service-providers.html": "How to Hire a Repair Service: Scope, Quotes, Red Flags",
    "page111_repair-service-repair-service-near-me.html": "Local Repair Service: How to Choose a Pro Near You",
}

# Hub/legal pages get real value props instead of a bare label.
HUBS = {
    "about.html": "About Knox Demand | Honest Home Repair Guides for Knoxville",
    "contact.html": "Contact Knox Demand | Home Repair Help for Knoxville Homes",
    "privacy.html": "Privacy Policy | How Knox Demand Handles Your Data",
    "terms.html": "Terms of Use for Knox Demand's Home Repair Guides",
    "search.html": "Search Knox Demand's Knoxville Home Repair Guides",
    "browse.html": "Browse Every Home Repair Guide for Knoxville Homes",
    "index.html": "Knox Demand | Home Repair Guides for Knoxville Homes",
    "glossary.html": "Knox Demand Home Repair Glossary: Plain-English Terms",
    "business.html": "Knox Demand | Customer & Demand Help in Knoxville, TN",
}

SINGULAR_A = {
    "Deck", "Railing", "Dryer", "Watch", "Oven", "Sink", "Toilet", "Computer",
    "Mobile", "Phone", "Chimney", "Camera", "Pool", "Appliance",
}


def collapse(s: str) -> str:
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b(\w+)\s+\1\b", r"\1", s, flags=re.I)
    return s.strip()


def cap_topic(s: str) -> str:
    reps = {
        r"\bhvac\b": "HVAC",
        r"\bdiy\b": "DIY",
        r"\bac repair\b": "AC Repair",
        r"\bac that\b": "AC That",
        r"\bplumbing\b": "Plumbing",
        r"\bimprovement\b": "Improvement",
    }
    for pat, rep in reps.items():
        s = re.sub(pat, rep, s, flags=re.I)
    if s and s[0].islower():
        s = s[0].upper() + s[1:]
    return s


def fit(t: str) -> str:
    t = collapse(re.sub(r"\s+", " ", t or "").strip(" –—"))
    t = re.sub(r"\s*\.\.\.\s*$", "", t).strip()
    if len(t) > 60:
        t2 = re.sub(r"\s*\(How to Choose\)", "", t)
        t = t2 if len(t2) <= 60 else t[:57].rsplit(" ", 1)[0]
    return t


def short_title(file: str, title: str, h1: str) -> str:
    t = re.sub(r"\s+\d+$", "", title or "").strip()
    t = collapse(t)
    h = collapse(re.sub(r"<[^>]+>", " ", h1 or ""))
    low = t.lower()

    # Rule-based repairs for the common short patterns.
    m = re.match(r"^How to Fix (.+?) in 30 Minutes \(No Pro Needed\)$", t, re.I)
    if m:
        noun = m.group(1).strip()
        if noun in SINGULAR_A and not re.match(r"^(a|an|the)\b", noun, re.I):
            t = f"How to Fix a {noun} in 30 Minutes (No Pro Needed)"
        if len(t) < 50:
            t = t.replace(" in 30 Minutes", " at Home in 30 Minutes")

    m = re.match(r"^(.+) Tips: 10 Things Homeowners Get Wrong$", t, re.I)
    if m:
        base = f"{m.group(1).strip()} Tips"
        if len(base) + 14 <= 60:
            t = base + " in Knoxville"
        else:
            t = f"{base}: 10 Mistakes to Avoid in Knoxville"

    m = re.match(r"^(.+) Checklist: What to Inspect Before You Start$", t, re.I)
    if m:
        t = f"{m.group(1).strip()} Checklist: What to Check Before You Start in Knoxville"

    m = re.match(r"^(.+) Services: What to Expect and How to Choose$", t, re.I)
    if m:
        topic = m.group(1).strip()
        if len(topic) <= 10:
            t = f"Local {topic} Services: What to Expect and How to Choose"
        else:
            t = f"{topic} Services in Knoxville: What to Expect and How to Choose"

    m = re.match(r"^(.+): A Complete Guide for Homeowners$", t, re.I)
    if m:
        topic = m.group(1).strip()
        bare = {
            "Appliance": "Appliance Repair", "Appliances": "Appliance Repair",
            "Doors": "Door Repair", "Door": "Door Repair",
            "Stairs": "Stair Repair", "Stair": "Stair Repair",
            "Windows": "Window Repair", "Window": "Window Repair",
            "Flooring": "Flooring Repair", "Lighting": "Lighting Repair",
            "Siding": "Siding Repair", "Upholstery": "Upholstery Repair",
            "Dryer": "Dryer Repair", "Watch": "Watch Repair",
            "Optical": "Optical Repair", "Oven": "Oven Repair",
            "Jewelry": "Jewelry Repair", "Sink": "Sink Repair",
            "Computer": "Computer Repair", "Carpet": "Carpet Repair",
            "Mobile": "Mobile Repair", "Phone": "Phone Repair",
            "Chimney": "Chimney Repair", "Camera": "Camera Repair",
            "Garbage": "Garbage Repair", "Fireplace": "Fireplace Repair",
            "Plumbing": "Plumbing Repair", "Clothing": "Clothing Repair",
            "Fabric": "Fabric Repair", "Deck": "Deck Repair",
            "Railing": "Railing Repair", "Storage": "Storage Repair",
            "Footwear": "Footwear Repair", "Hearing": "Hearing Aid Repair",
        }
        topic = bare.get(topic, topic)
        t = f"{topic}: A Complete Guide for Knoxville Homeowners"

    m = re.match(r"^A Complete Guide to (.+) for Knoxville Homeowners$", t, re.I)
    if m:
        topic = cap_topic(m.group(1).strip())
        if topic.lower() == "dry":
            topic = "Dry Cleaning"
        elif topic.lower() == "improvement":
            topic = "Home Improvement"
        elif topic.lower() == "maintenance":
            topic = "Home Maintenance"
        elif topic.lower() == "contractor":
            topic = "Contractor"
        elif topic.lower() == "handyman":
            topic = "Handyman"
        t = f"A Complete Guide to {topic} for Knoxville Homeowners"
        if len(t) < 50:
            t = t.replace("for Knoxville Homeowners", "for Knoxville Homes")
        if len(t) < 50 and topic in {"HVAC", "DIY", "Contractor", "Handyman"}:
            t = f"{topic}: A Complete Guide for Knoxville Homeowners"

    # Generic "Fix X" pages from the raw generator.
    m = re.match(r"^Fix (Checklist|Services|Tips|Guide|Cost)(.*)$", t, re.I)
    if m:
        kind = m.group(1).lower()
        if kind == "checklist":
            t = "Home Repair Checklist: What to Inspect Before You Start"
        elif kind == "services":
            t = "Home Repair Services: How to Choose the Right One"
        elif kind == "tips":
            t = "Home Repair Tips: 10 Things Homeowners Get Wrong"
        elif kind == "guide":
            t = "Home Repair: A Complete Guide for Knoxville Homeowners"
        elif kind == "cost":
            t = "How Much Does Home Repair Cost in 2026? (Real Ranges)"

    # "Local Home Repairs Repair ..." / "How to Fix Local Home Repairs"
    if "local home repairs repair" in low:
        t = re.sub(r"^Local Home Repairs Repair", "Local Home Repair", t, flags=re.I)
    if low.startswith("how to fix local home repairs"):
        t = "How to Fix Local Home Repairs in 30 Minutes (No Pro Needed)"

    # Clean repeated words / lowercase starts.
    t = cap_topic(collapse(t))
    if len(t) < 50:
        if "complete guide" in t.lower():
            t = re.sub(r"for Homeowners$", "for Knoxville Homeowners", t, flags=re.I)
        if len(t) < 50 and "knoxville" not in t.lower():
            t = t + " in Knoxville"
    if len(t) < 50:
        t = t + " for Knoxville Homes"
    return fit(t)


def main():
    rows = json.loads(AUDIT.read_text(encoding="utf-8"))
    titles = {}
    for r in rows:
        f = r["file"]
        if f in HUBS:
            t = HUBS[f]
        elif f in SPECIAL:
            t = SPECIAL[f]
        else:
            t = short_title(f, r["title"], r.get("h1", ""))
        titles[f] = fit(t)

    # Resolve collisions by adding a local qualifier, then re-fit.
    used = {}
    for f in sorted(titles):
        t = titles[f]
        if t.lower() in used:
            base = used[t.lower()]
            alt = f"{base} in Knoxville"
            if len(alt) <= 60:
                t = fit(alt)
            else:
                t = fit(f"{base} | Knoxville")
            # Avoid a second collision.
            n = 2
            while t.lower() in used and n < 50:
                t = fit(f"{base} in Knoxville ({n})")
                n += 1
        used[t.lower()] = t

    for f, t in titles.items():
        p = CONTENT / f
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        if soup.title:
            soup.title.string = t
        for tag in soup.find_all("meta"):
            if tag.get("name") == "description" or tag.get("property") == "og:title":
                if tag.get("name") == "description":
                    continue
                tag["content"] = t
        p.write_text(str(soup), encoding="utf-8")

    # Report.
    bad = [(f, len(t), t) for f, t in titles.items() if not 50 <= len(t) <= 60]
    dup = {}
    for f, t in titles.items():
        dup.setdefault(t.lower(), []).append(f)
    dups = {k: v for k, v in dup.items() if len(v) > 1}
    print(f"updated {len(titles)} titles; outside 50-60: {len(bad)}; duplicates: {len(dups)}")
    for f, n, t in sorted(bad, key=lambda x: x[1])[:40]:
        print(f"  {n:3} {f} | {t}")
    for k, v in list(dups.items())[:20]:
        print("DUP", k, v)


if __name__ == "__main__":
    main()
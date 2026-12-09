#!/usr/bin/env python3
"""Apply the last handful of title overrides, then verify 50-60 and uniqueness."""
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

FIX = {
    "page118_upholstery-upholstery-repair-tips.html": "Upholstery Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page124_services-service-home.html": "Local Home Services: What to Expect and How to Choose",
    "page137_handyman-handyman-tips.html": "Handyman Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page170_home-home-repair-services.html": "Home Repair Services: How to Choose the Right Service",
    "page214_DIY-diy.html": "DIY Projects: A Complete Guide for Knoxville Homeowners",
    "page228_electronics-electronics-repair-tips.html": "Electronics Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page248_computer-computer-repair-tips.html": "Computer Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page286_flooring-flooring-repair-tips.html": "Flooring Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page38_fireplace-fireplace-repair-tips.html": "Fireplace Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page66_lighting-lighting-repair-tips.html": "Lighting Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page68_clothing-clothing-repair-tips.html": "Clothing Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "page77_contractor-contractor-tips.html": "Contractor Tips: 10 Mistakes to Avoid in Knoxville",
    "page93_repair-service-repair-service.html": "Local Repair Services: What to Expect and How to Choose",
    "page98_home-repair-home-repair-tips.html": "Home Repair Tips: 10 Mistakes to Avoid in Knoxville",
    "search.html": "Search Knox Demand's Home Repair Guides for Knoxville",
    "terms.html": "Terms of Use for Knox Demand's Home Repair Guides (2026)",
    "page65_service-plumbing-service-guide.html": "Plumbing Repair: A Complete Guide for Knoxville Homes",
    "page55_service-plumbing-service-near-me.html": "Local Plumbing Repair Services Near You in Knoxville",
    "page206_fix-fix-repair-guide.html": "How to Fix Common Home Repairs Fast (No Pro Needed)",
    "page178_local-home-repairs-local-home-repair-near-me.html": "Local Home Repair Services Near You in Knoxville",
    "page202_fix-fix-repair-checklist.html": "Home Repair Checklist: What to Check Before You Start",
}

for f, t in FIX.items():
    p = CONTENT / f
    soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    if soup.title:
        soup.title.string = t
    for tag in soup.find_all("meta"):
        if tag.get("property") == "og:title":
            tag["content"] = t
    p.write_text(str(soup), encoding="utf-8")

titles = {}
for p in CONTENT.glob("*.html"):
    if p.name == "404.html":
        continue
    soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    titles[p.name] = soup.title.get_text(" ", strip=True) if soup.title else ""

bad = {f: (len(t), t) for f, t in titles.items() if not 50 <= len(t) <= 60}
print("outside 50-60:", len(bad))
for f, (n, t) in sorted(bad.items(), key=lambda x: x[1][0])[:20]:
    print(f"  {n:3} {f} | {t}")

seen = {}
for f, t in titles.items():
    seen.setdefault(t.lower(), []).append(f)
dups = {k: v for k, v in seen.items() if len(v) > 1}
print("duplicates:", len(dups))
for k, v in dups.items():
    print(" ", k, v)
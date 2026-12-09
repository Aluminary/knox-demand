#!/usr/bin/env python3
"""Regenerate the last few descriptions that the QA pass truncated mid-sentence."""
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

FIX = {
    "page120_upholstery-upholstery-repairs.html": "How to Fix Upholstery in 30 Minutes (No Pro Needed). Learn how to spot tears, loose seams, and worn fabric, and when to call a pro. See the guide.",
    "page148_pest_control-pest_control-repairs.html": "How to Fix Pest Control in 30 Minutes (No Pro Needed). Learn how to spot common household pests, exclude them, and know when a pro is needed. See the guide.",
    "page182_refrigerator-refrigerator-repair.html": "How to Fix Refrigerator in 30 Minutes (No Pro Needed). Learn how to diagnose a fridge that is warming, icing, or quiet, and what to check first. See the guide.",
    "page230_electronics-electronics-repairs.html": "How to Fix Electronics in 30 Minutes (No Pro Needed). Learn how to diagnose a dead device, bad cable, or power issue. See the guide.",
    "page44_fireplace-fireplace-home-repair.html": "How to Fix Fireplace in 30 Minutes (No Pro Needed). Learn how to check the firebox, damper, and flue for common problems, and when to call a pro. See the guide.",
    "page51_hvac-duct-repair.html": "How to Fix Duct Repair in 30 Minutes (No Pro Needed). Learn how to spot disconnected, crushed, or leaking ducts and what to seal or reseat. See the guide.",
    "page67_hvac-energy-repair.html": "How to Fix Energy Efficiency in 30 Minutes (No Pro Needed). Learn how to spot the biggest energy drains and the cheapest fixes to try first. See the guide.",
    "terms.html": "Terms of Use for Knox Demand's home repair guides, including intended use, safety limits, disclaimers, and content permissions. Please read them before use.",
}


def regenerate(h1: str, title: str) -> str:
    lead = re.sub(r"\s+", " ", h1 or title or "").strip()
    lead = re.sub(r"\s*[|—–-]\s*Knox.*$", "", lead, flags=re.I).strip(" –—")
    if not lead.endswith((".", "!", "?")):
        lead += "."
    body = ("Learn how to spot the problem, fix what you can safely, and know when to call a pro. "
            "Includes tools and costs. See the guide.")
    d = f"{lead} {body}"
    if len(d) > 160:
        d = d[:157].rsplit(" ", 1)[0].rstrip(" ,;:") + "."
    if len(d) < 150:
        d += " See the guide."
    return d


def main():
    for f, desc in FIX.items():
        p = CONTENT / f
        if not p.exists():
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        h1 = soup.find("h1").get_text(" ", strip=True) if soup.find("h1") else ""
        title = soup.title.get_text(" ", strip=True) if soup.title else f
        if len(desc) < 150:
            desc = regenerate(h1, title)
        meta = soup.find("meta", attrs={"name": "description"})
        if meta:
            meta["content"] = desc
        for tag in soup.find_all("meta"):
            if tag.get("property") == "og:description":
                tag["content"] = desc
        p.write_text(str(soup), encoding="utf-8")
        print(f"{len(desc):3} {f}")

    # Catch anything still short.
    leftover = []
    for p in CONTENT.glob("*.html"):
        if p.name == "404.html":
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        m = soup.find("meta", attrs={"name": "description"})
        d = (m.get("content") or "") if m else ""
        if not 150 <= len(d) <= 160:
            leftover.append((p.name, len(d), d[:120]))
    print("leftover:", len(leftover))
    for x in leftover[:20]:
        print(" ", x)


if __name__ == "__main__":
    main()
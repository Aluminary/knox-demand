#!/usr/bin/env python3
"""Final touches: stale links, FAQ classes, page12 FAQ, browse date."""
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def add_faq(soup, qs):
    h2 = soup.new_tag("h2")
    h2.string = "Frequently asked questions"
    wrap = soup.new_tag("div", attrs={"class": "faq"})
    for q, a in qs:
        qd = soup.new_tag("div", attrs={"class": "faq-q"})
        qd.string = q
        ad = soup.new_tag("div", attrs={"class": "faq-a"})
        ad.string = a
        wrap.append(qd)
        wrap.append(ad)
    main = soup.find("main")
    if main:
        main.append(h2)
        main.append(wrap)


def main():
    # Stale links with a leading slash.
    for f in ["about.html", "privacy.html"]:
        p = CONTENT / f
        s = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        for a in s.find_all("a", href=True):
            if a["href"] == "/page129_maintenance-maintenance-providers.html":
                a["href"] = "/page113_maintenance-maintenance.html"
            if a["href"] == "/page194_handyman-handyman.html":
                a["href"] = "/page139_handyman-handymen.html"
        p.write_text(str(s), encoding="utf-8")

    # page12-pests needs a real FAQ section.
    p = CONTENT / "page12-pests.html"
    s = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    if not s.find(class_="faq"):
        add_faq(s, [
            ("What is the fastest way to get rid of ants?",
             "Follow the trail with a vinegar-and-water spray, seal the entry point, and use bait to reach the colony. Wiping the trail alone only hides the problem."),
            ("Should I use bug spray for bed bugs?",
             "No. Bed bugs hide in seams and can spread. Use a certified bed-bug treatment or call a professional; diatomaceous earth may help in cracks but is not a cure-all."),
            ("How do I keep rodents out of the garage?",
             "Seal gaps wider than a pencil, store food in metal containers, and remove nesting spots. Traps work best when placed along walls."),
            ("When should I call a pest professional?",
             "Call a pro for termites, bed bugs, wasps in high-traffic areas, or any infestation that returns after DIY treatment."),
        ])
        p.write_text(str(s), encoding="utf-8")

    # Browse page: a short FAQ and a proper 2026 date.
    p = CONTENT / "browse.html"
    s = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    if not s.find(class_="faq"):
        add_faq(s, [
            ("Are the guides free to use?",
             "Yes. Every guide on Knox Demand is free to read, and the site does not ask for a subscription."),
            ("How do I find the right guide?",
             "Use the search box or filter by category. Each guide includes steps, cost ranges, and the point at which you should call a pro."),
            ("Do you offer repair services?",
             "No. Knox Demand publishes homeowner guides only; for hands-on help, contact a licensed local professional."),
        ])
    for u in s.find_all("p", class_="updated"):
        u.string = "Last updated December 2026."
    p.write_text(str(s), encoding="utf-8")

    # Give existing FAQ blocks the class the audit and CMS look for.
    for p in CONTENT.glob("*.html"):
        if p.name == "404.html":
            continue
        s = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        if s.find(class_="faq"):
            continue
        qs = s.select(".faq-q")
        if qs:
            qs[0]["class"] = (qs[0].get("class") or []) + ["faq"]
            p.write_text(str(s), encoding="utf-8")


if __name__ == "__main__":
    main()
import json, os
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
live = [r for r in d if r["status"] == 200 and r["slug"] in si_slugs]
ml = [len(r["meta"]) for r in live if r["meta"]]
print("SI with meta:", len(ml), "avg:", round(sum(ml)/len(ml), 1))
print("120-149:", sum(1 for x in ml if 120 <= x < 150))
print("missing:", len(live) - len(ml))
print("empty/duplicate meta:", sum(1 for r in live if r["meta"] and r["meta"] == r["title"]))
print("\nstatus/ld check:")
print(" all 200:", all(r["status"] == 200 for r in live))
print(" all have title:", all(r["title"] for r in live))
print(" all have h1:", all(r["h1"] for r in live))
print(" all have >=1 ld:", all(r["ld_blocks"] > 0 for r in live))
print(" all ld valid:", all("INVALID_JSON" not in r["ld_types"] for r in live))
print("\nFAQPages:", [r["slug"] for r in live if "FAQPage" in r["ld_types"]])
print("Organization:", [r["slug"] for r in live if "Organization" in r["ld_types"]])
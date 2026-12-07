import requests, re, hashlib
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
pairs = [
    ["/page23_hvac-furnace-repair", "/page25_hvac-boiler-repair"],
    ["/page100_home-repair-home-repairs", "/page102_home-repair-home-repair-checklist"],
    ["/page100_appliances-appliance-repairs-near-me", "/page134_appliances-appliance-repair"],
    ["/page01-afford", "/page04-hvac-filter"],
]
for a, b in pairs:
    print("=" * 90)
    for p in (a, b):
        r = requests.get(BASE + p, timeout=30)
        s = BeautifulSoup(r.text, "html.parser")
        title = s.title.get_text(strip=True) if s.title else ""
        h1 = s.find("h1").get_text(" ", strip=True) if s.find("h1") else ""
        meta = ""
        for m in s.find_all("meta"):
            if (m.get("name") or "").lower() == "description":
                meta = m.get("content") or ""
        body = s.get_text(" ", strip=True)
        print(p, r.status_code, len(r.content))
        print("  T:", title)
        print("  H1:", h1)
        print("  M:", meta[:160])
        print("  body chars:", len(body), "text hash:", hashlib.md5(body.encode()).hexdigest()[:12])
        print("  ld blocks:", len(s.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})))
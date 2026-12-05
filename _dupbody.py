import urllib.request, hashlib, json
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["page23_hvac-furnace-repair.html", "page25_hvac-boiler-repair.html", "page27_hvac-ac-repair.html",
         "page29_hvac-hvac-maintenance.html", "page31_hvac-heat-pump-repair.html", "page33_hvac-duct-repair.html",
         "page34_fireplace-fireplace-repair.html", "page40_fireplace-fireplace-repairs.html",
         "page100_exterior-exterior-repair-cost.html", "page101_exterior-exterior-repair-services.html",
         "page150_water-water-repair-guide.html", "page160_clothing-clothing-repairs.html",
         "page173_home-improvement-home-improvement.html", "page180_maintenance-maintenance-services.html",
         "page190_optical-optical-repair-services.html", "page200_fix-fix-repairs.html",
         "page232_DIY-diys-near-me.html", "page01-afford.html", "page02-preapproval.html", "page50-fireplace-fireplace-repair-services.html"]

def body(p):
    req = urllib.request.Request(BASE + "/" + p, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read()
    except Exception as e:
        return b""

hashes = {}
for p in paths:
    b = body(p)
    hashes[p] = hashlib.md5(b).hexdigest()[:12]
    print(f"{p:55} {len(b):6} {hashes[p]} {len(re.findall(b'<title>(.*?)</title>', b, re.S)) if False else ''}")
print("\nunique bodies:", len(set(hashes.values())), "/", len(paths))
print("homepage hash:", hashlib.md5(body("/")).hexdigest()[:12])
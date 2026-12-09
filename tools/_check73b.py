import re, os

for f in ["page11-lawn.html", "page33_hvac-duct-repair.html", "page36_hvac-furnace-repair.html",
          "page08-electrical.html", "page17-bathroom-sink.html", "page60_hvac-security-system.html",
          "page146_appliances-appliance-repair-guide.html"]:
    t = open(os.path.join("content", f), encoding="utf-8").read()
    m = re.search(r'<meta[^>]*name=["\']description["\'][^>]*>', t, re.I)
    print(f"{f:55s} | {m.group(0)[:120] if m else 'NO META DESC'}")
    print()

# em dash locations on pages touched by batch73
for f in ["page11-lawn.html", "page36_hvac-furnace-repair.html", "page17-bathroom-sink.html",
          "page146_appliances-appliance-repair-guide.html"]:
    t = open(os.path.join("content", f), encoding="utf-8").read()
    idx = [m.start() for m in re.finditer("—", t)]
    print(f, "emdash count:", len(idx))
    for i in idx[:3]:
        print("   ...", t[max(0, i-90):i+40].replace("\n", " "))
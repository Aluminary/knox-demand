import os, re

def desc_of(f):
    t = open(os.path.join("content", f), encoding="utf-8").read()
    m = re.search(r'<meta content="([^"]{100,200})" name="description"', t, re.I)
    if not m:
        m = re.search(r'<meta name="description" content="([^"]*)"', t, re.I)
    return m.group(1) if m else ""

for f in ["page08-electrical.html", "page11-lawn.html", "page17-bathroom-sink.html",
          "page146_appliances-appliance-repair-guide.html", "page36_hvac-furnace-repair.html",
          "page60_hvac-security-system.html"]:
    d = desc_of(f)
    print(f"{len(d):3d}  {f}  {d[:80]}")

print("\nabout link fix:", "page113_maintenance-maintenance.html" in open("content/about.html", encoding="utf-8").read())
print("privacy link fix:", "page133_handyman-handyman.html" in open("content/privacy.html", encoding="utf-8").read())

# og:description for page60
t = open("content/page60_hvac-security-system.html", encoding="utf-8").read()
m = re.search(r'property="og:description" content="([^"]*)"', t, re.I)
print("\npage60 og desc len:", len(m.group(1)) if m else 0, "|", (m.group(1)[:90] if m else ""))
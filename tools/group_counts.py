import os, re, sys

root = "content"

def words(t):
    b = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    b = re.sub(r"<[^>]+>", " ", b)
    return len(re.findall(r"[A-Za-z0-9']+", b))

files = {f: words(open(os.path.join(root, f), encoding="utf-8", errors="ignore").read())
         for f in os.listdir(root) if f.endswith(".html")}

groups = {
    "camera": ["camera"],
    "garbage": ["garbage", "disposal"],
    "thermostat": ["thermostat"],
    "siding": ["siding"],
    "chimney": ["chimney"],
    "pool": ["pool"],
    "boiler": ["boiler"],
    "heatpump": ["heat-pump", "heat_pump"],
    "dryer": ["dryer"],
    "oven": ["oven"],
    "phone": ["phone"],
    "ac": ["ac-repair", "air-conditioner"],
    "waterheater": ["water-heater"],
    "toilet": ["toilet"],
    "sink": ["sink"],
    "story": ["story"],
}
for key, needles in groups.items():
    rows = sorted((w, f) for f, w in files.items() if any(n in f for n in needles))
    print(f"== {key} ({len(rows)})")
    for w, f in rows:
        print(f"  {w:5d}  {f}")
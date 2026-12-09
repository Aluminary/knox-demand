import os, re

ROOT = "content"

def show(f):
    t = open(os.path.join(ROOT, f), encoding="utf-8").read()
    print("=" * 70)
    print(f)
    for m in re.finditer(r"<h([23])[^>]*>(.*?)</h\1>", t, re.S | re.I):
        txt = re.sub(r"<[^>]+>", "", m.group(2))
        print("  " * (int(m.group(1)) - 2) + txt.strip()[:120])
    dm = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
    print("DESC LEN", len(dm.group(1)) if dm else 0)
    print(dm.group(1) if dm else "")

for f in ["page62_hvac-energy-repair.html", "page194_refrigerator-refrigerator-repair-guide.html"]:
    show(f)
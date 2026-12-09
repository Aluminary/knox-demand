import re, os

for f in ["content/page59_service-plumbing-services.html",
          "content/page282_flooring-flooring-repair.html",
          "content/page124_hearing-hearing-repair.html"]:
    t = open(f, encoding="utf-8").read()
    print("=" * 70)
    print(f)
    print("imgs exist:", [(i, os.path.exists("content/" + i)) for i in re.findall(r'src="([^"]+)"', t) if i.startswith("img")])
    rel = re.findall(r'<li><a href="([^"]+)">', t)
    print("related:", rel[:12])
    print("missing:", [r for r in rel if not os.path.exists("content/" + r)])
    print("tables rows:", len(re.findall(r"<tr>", t)))
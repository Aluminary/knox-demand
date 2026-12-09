import os
srcs = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
for name in ["page284_flooring-flooring-repair-near-me.html", "page288_flooring-flooring-repairs.html",
             "page292_flooring-flooring-home-repair.html", "page296_flooring-flooring-repair-cost.html",
             "page298_flooring-flooring-repair-services.html", "page130_hearing-hearing-repairs.html"]:
    print(("REDIRECTED " if name in srcs else "live       ") + name)
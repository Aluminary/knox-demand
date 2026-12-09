import os
srcs = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
print("redirects:", len(srcs))
for name in ["page294_flooring-flooring-repair-guide.html", "page286_flooring-flooring-repair-tips.html",
             "page290_flooring-flooring-repair-checklist.html", "page134_hearing-hearing-home-repair.html",
             "page128_hearing-hearing-repair-tips.html", "page132_hearing-hearing-repair-checklist.html",
             "page136_hearing-hearing-repair-guide.html", "page140_hearing-hearing-repair-services.html",
             "page162_dryer-dryer-repair.html", "page03-leaky-faucet.html", "page05-unclog-sink.html",
             "page17-bathroom-sink.html", "page222_sink-sink-repair.html", "page242_toilet-toilet-repair.html"]:
    print(("REDIRECTED " if name in srcs else "live       ") + name)
print("\nsample redirects:", sorted(srcs)[:10])
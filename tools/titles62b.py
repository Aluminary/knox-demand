import re
for f in ["page128_hearing-hearing-repair-tips.html", "page132_hearing-hearing-repair-checklist.html",
          "page136_hearing-hearing-repair-guide.html", "page140_hearing-hearing-repair-services.html",
          "page130_hearing-hearing-repairs.html"]:
    t = open("content/" + f, encoding="utf-8").read()
    print(f, "->", re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip()[:90])
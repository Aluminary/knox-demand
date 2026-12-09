import re
for f in ["content/page262_carpet-carpet-repair.html", "content/page288_flooring-flooring-repairs.html",
          "content/page100_home-repair-home-repairs.html"]:
    t = open(f, encoding="utf-8").read()
    print("=" * 60)
    print(f)
    print("title:", re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip()[:100])
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    print("h1:", re.sub(r"<[^>]+>", "", h1.group(1)).strip()[:100] if h1 else None)
    print("desc:", re.search(r'<meta name="description" content="([^"]*)"', t, re.I).group(1)[:140] if re.search(r'<meta name="description" content="([^"]*)"', t, re.I) else None)
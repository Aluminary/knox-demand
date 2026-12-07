import re, os, time

os.chdir(os.path.join(os.path.dirname(__file__), ".."))
for f in ["page97_repair-service-repair-service-tips.html",
          "page99_repair-service-repair-services.html",
          "page86_appliances-appliance-repair-tips.html"]:
    p = os.path.join("content", f)
    h = open(p, encoding="utf-8", errors="ignore").read()
    b = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else h
    words = len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", b)))
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    print(f, os.path.getmtime(p), words, "words |", (m.group(1) if m else "?")[:90])
    print("   h1:", re.findall(r"<h1>(.*?)</h1>", h, re.S)[:1])
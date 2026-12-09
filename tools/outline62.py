import re, glob, html as H

for f in ["content/page59_service-plumbing-services.html",
          "content/page282_flooring-flooring-repair.html",
          "content/page124_hearing-hearing-repair.html"]:
    t = open(f, encoding="utf-8").read()
    print("=" * 78)
    print(f, len(t))
    for m in re.finditer(r"<h([1-4])[^>]*>(.*?)</h\1>", t, re.S | re.I):
        txt = re.sub(r"<[^>]+>", "", m.group(2))
        print(f"  h{m.group(1)}: {H.unescape(txt).strip()[:100]}")
    faqs = re.findall(r"<div class=\"faq\"><h3>(.*?)</h3>", t, re.S)
    print("  faqs:", len(faqs))
    for q in faqs:
        print("   -", H.unescape(re.sub(r"<[^>]+>", "", q))[:90])
    imgs = re.findall(r'<img[^>]+src="([^"]+)"', t)
    print("  imgs:", imgs)
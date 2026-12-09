import os, re

for f in ["page284_phone-phone-repair.html", "page290_phone-phone-repairs.html", "page12-pests.html"]:
    p = "content/" + f
    if not os.path.exists(p):
        print("MISSING", f)
        continue
    h = open(p, encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta content="([^"]*)" name="description"', h)
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else ""
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    w = len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", body)))
    print(f, "| title:", t[:90])
    print("   desc:", (d.group(1)[:120] if d else "NONE"))
    print("   words:", w, "| h2s:", len(re.findall(r"<h2", h, re.I)), "| faq:", bool(re.search(r"faq|questions", h, re.I)), "| cta:", 'class="cta"' in h, "| related:", 'class="related"' in h)
    print()

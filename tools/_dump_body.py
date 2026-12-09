import re

for f in ["terms.html", "search.html"]:
    t = open("content/" + f, encoding="utf-8").read()
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else "(no main)"
    print("=" * 25, f, "main chars:", len(body))
    # strip tags for a quick read
    txt = re.sub(r"<script.*?</script>", " [SCRIPT] ", body, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " [STYLE] ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", "\n", txt)
    lines = [re.sub(r"\s+", " ", x).strip() for x in txt.splitlines()]
    lines = [x for x in lines if x]
    print("\n".join(lines)[:6000])
    print()
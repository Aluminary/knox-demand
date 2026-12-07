import os, re, sys

files = sys.argv[1:] or [f for f in sorted(os.listdir("content")) if f.endswith(".html")]
for f in files:
    h = open(os.path.join("content", f), encoding="utf-8", errors="ignore").read()
    text = re.sub(r"<script.*?</script>", " ", h, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    words = len(re.sub(r"<[^>]+>", " ", text).split())
    print(f"\n=== {f}  ({words} words)")
    for m in re.finditer(r"<h([12])[^>]*>(.*?)</h\1>", text, re.S | re.I):
        title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(2))).strip()
        print(f"  h{m.group(1)}: {title[:120]}")
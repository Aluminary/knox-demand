import glob, re, json

files = glob.glob("content/*.html")
bad = 0
total = 0
examples = []
for f in sorted(files):
    html = open(f, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        blk = m.group(1)
        total += 1
        n = blk.count("knox-demand.pages.dev")
        # correct block has 1 host occurrence (possibly 2 if same URL twice, e.g. url+id)
        if n >= 3 or "/.knox" in blk or "dev.dev" in blk:
            bad += 1
            if len(examples) < 5:
                examples.append((f, n, blk[:300]))

print(f"local ld blocks: {total}")
print(f"blocks with corrupted host (>=3 host tokens / /.knox / dev.dev): {bad}")
for e in examples:
    print("\n---", e[0], "host tokens:", e[1])
    print(e[2][:280])
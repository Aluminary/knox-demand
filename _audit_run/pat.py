import glob, re, json, collections

files = glob.glob("content/*.html")
pat_a = re.compile(r"https://https://")
pat_b = re.compile(r"pages\.dev\.pages\.dev")
pat_c = re.compile(r"\.dev\.(?:knox-demand\.)?pages\.dev")

total = 0
a = b = c = 0
per_file_a = []
for f in sorted(files):
    html = open(f, encoding="utf-8", errors="replace").read()
    blocks = re.findall(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I)
    for blk in blocks:
        total += 1
        if pat_a.search(blk):
            a += 1; per_file_a.append((f, "A"))
        elif pat_b.search(blk) or pat_c.search(blk):
            b += 1
            if len(per_file_a) < 3: pass
        else:
            c += 1

print(f"local ld blocks: {total}")
print(f"  A https://https://        : {a}")
print(f"  B pages.dev.pages.dev     : {b}")
print(f"  clean                    : {c}")
print(f"  files with pattern A: {len(set(x[0] for x in per_file_a))}")
print("\nsample A files:", [x[0] for x in per_file_a[:10]])

# canonical host in local
canon = re.findall(r'rel="canonical" href="(https://[^"]+)"', open("content/page01-afford.html", encoding="utf-8").read())
print("\nlocal canonical:", canon[:1])
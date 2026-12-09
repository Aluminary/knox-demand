import os

missing = []
count = 0
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    parts = line.split()
    src = parts[0].lstrip("/")
    dst = parts[1].lstrip("/") if len(parts) > 1 else ""
    count += 1
    if dst and not os.path.exists(os.path.join("content", dst.split("?")[0])) and not os.path.exists(os.path.join("content", dst.split("?")[0] + ".html")):
        missing.append((src, dst))
print("redirects", count, "missing targets", len(missing))
for s, d in missing[:20]:
    print(s, "->", d)
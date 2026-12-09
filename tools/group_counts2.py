import os, re

root = "content"

def words(t):
    b = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    b = re.sub(r"<[^>]+>", " ", b)
    return len(re.findall(r"[A-Za-z0-9']+", b))

files = {f: words(open(os.path.join(root, f), encoding="utf-8", errors="ignore").read())
         for f in os.listdir(root) if f.endswith(".html")}
for key, needles in {
    "doors": ["door"],
    "storage": ["storage"],
    "computer": ["computer"],
}.items():
    print("==", key)
    for f, w in sorted(files.items()):
        if any(n in f for n in needles):
            print(f"  {w:5d}  {f}")
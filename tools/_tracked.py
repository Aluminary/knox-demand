import subprocess, os

out = subprocess.run(
    ["git", "ls-files", "content", "*.html"],
    capture_output=True, text=True, cwd="."
)
files = [f for f in out.stdout.splitlines() if f.endswith(".html")]
print("tracked html:", len(files))
print("untracked html:", len([f for f in os.listdir("content") if f.endswith(".html")]) - len(files))

import re
tracked = set(files)
untracked = [f for f in os.listdir("content") if f.endswith(".html") and ("content/" + f) not in tracked and f not in tracked]
print("untracked sample:", len(untracked))
print(untracked[:10])

# which untracked pages are thin?
def body_words(t):
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

thin = []
for f in untracked:
    p = os.path.join("content", f)
    if not os.path.exists(p):
        continue
    try:
        t = open(p, encoding="utf-8").read()
    except Exception:
        continue
    thin.append((body_words(t), f))
thin.sort()
print("\nuntracked html count:", len(thin))
print("untracked thin (<550):", len([1 for w, _ in thin if w < 550]))
print(thin[:10])
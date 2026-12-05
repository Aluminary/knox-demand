import os, re

content = r"C:\Users\Nathans first comput\knox\content"
files = sorted(f for f in os.listdir(content) if f.lower().endswith(".html"))
real = [f for f in files if not (f.startswith("_") or f.startswith("live_") or f == "dummy_check.html")]
pages = [f for f in real if re.match(r"^page\d+", f, re.I)]
other = [f for f in real if f not in pages]
print("real:", len(real), "page:", len(pages), "other:", len(other))
print("other files:", other)
print("non-page non-other:", [f for f in real if f not in pages and f not in other])
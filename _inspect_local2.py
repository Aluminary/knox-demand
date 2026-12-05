import os
base = "/c/Users/Nathans first comput/knox"
print("exists base:", os.path.exists(base))
print("listdir base:", os.listdir(base)[:40])
print("listdir content:", os.listdir(os.path.join(base, "content"))[:10] if os.path.exists(os.path.join(base, "content")) else "NO CONTENT DIR")
for p in ["content/search-index.json", "search-index.json", "knoxdemand/search-index.json"]:
    fp = os.path.join(base, p)
    print(p, os.path.exists(fp), os.path.getsize(fp) if os.path.exists(fp) else None)
print("cwd:", os.getcwd())
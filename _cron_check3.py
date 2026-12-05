import os
root = "/c/Users/Nathans first comput/knox"
entries = os.listdir(root)
print("root entries:", len(entries))
print([e for e in entries if e.endswith(".html")][:20])
print("index entry:", os.path.exists(os.path.join(root, "index.html")))
print(os.stat(root).st_mode)
for e in entries[:10]:
    print(e, os.path.isfile(os.path.join(root, e)))
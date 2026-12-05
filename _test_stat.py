import os
p = "/c/Users/Nathans first comput/knox/content/search-index.json"
print("stat exists:", os.path.exists(p))
print("listdir content:", os.listdir("/c/Users/Nathans first comput/knox/content"))
print("knox entries:", sorted(os.listdir("/c/Users/Nathans first comput/knox"))[:20])
print("len knox:", len(os.listdir("/c/Users/Nathans first comput/knox")))
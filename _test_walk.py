import os
p = "/c/Users/Nathans first comput/knox/content"
print("listdir:", len(os.listdir(p)))
print("exists:", os.path.exists(p))
print("isdir:", os.path.isdir(p))
print("islink:", os.path.islink(p))
print("sample:", os.listdir(p)[:10])
print("walk:", sum(len(f) for _, _, f in os.walk(p)))
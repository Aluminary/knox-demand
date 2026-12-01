import os
BASE = "C:/Users/Nathans first comput/knox"
p = os.path.join(BASE, "knoxdemand", "search-index.json")
print("exists:", os.path.exists(p))
print("abspath:", os.path.abspath(p))
print("listdir:", os.listdir(os.path.join(BASE, "knoxdemand")))

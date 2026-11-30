import os
path = "/c/Users/Nathans first comput/knox/tools/search-index.json"
print("Path exists:", os.path.exists(path))
print("Is file:", os.path.isfile(path))
print("Absolute path:", os.path.abspath(path))
print("CWD:", os.getcwd())
